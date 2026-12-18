/*
 * Forest-Fire Sentinel wireless sensor node
 * Board: Arduino MKR WiFi 1010
 *
 * Libraries: WiFiNINA, PubSubClient, DHT sensor library
 * IMPORTANT: Confirm all analog voltage levels and pin assignments.
 */
#include <WiFiNINA.h>
#include <PubSubClient.h>
#include <DHT.h>

const char WIFI_SSID[] = "YOUR_WIFI_SSID";
const char WIFI_PASSWORD[] = "YOUR_WIFI_PASSWORD";
const char MQTT_HOST[] = "192.168.1.100"; // Set Raspberry Pi gateway IP
const int MQTT_PORT = 1883;

const char NODE_ID[] = "forest-node-01";
const int DHT_PIN = 2;       // Example only: verify board wiring
#define DHT_TYPE DHT11
const int MQ2_PIN = A0;      // Example only: verify board wiring
const unsigned long PUBLISH_INTERVAL_MS = 5000;

WiFiClient wifiClient;
PubSubClient mqtt(wifiClient);
DHT dht(DHT_PIN, DHT_TYPE);
unsigned long lastPublish = 0;

void connectWiFi() {
  while (WiFi.status() != WL_CONNECTED) {
    Serial.print("Connecting to WiFi...");
    WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
    delay(5000);
  }
  Serial.println("WiFi connected");
}

void connectMQTT() {
  while (!mqtt.connected()) {
    String clientId = String("sentinel-") + NODE_ID;
    if (mqtt.connect(clientId.c_str())) {
      Serial.println("MQTT connected");
    } else {
      Serial.print("MQTT connection failed, state=");
      Serial.println(mqtt.state());
      delay(3000);
    }
  }
}

void setup() {
  Serial.begin(115200);
  while (!Serial && millis() < 4000) {}
  dht.begin();
  mqtt.setServer(MQTT_HOST, MQTT_PORT);
  connectWiFi();
}

void loop() {
  if (WiFi.status() != WL_CONNECTED) connectWiFi();
  if (!mqtt.connected()) connectMQTT();
  mqtt.loop();

  unsigned long now = millis();
  if (now - lastPublish >= PUBLISH_INTERVAL_MS) {
    lastPublish = now;
    float temperature = dht.readTemperature();
    float humidity = dht.readHumidity();
    int mq2 = analogRead(MQ2_PIN);

    if (isnan(temperature) || isnan(humidity)) {
      Serial.println("DHT11 read failed; telemetry not published");
      return;
    }

    char payload[220];
    snprintf(payload, sizeof(payload),
      "{\"node_id\":\"%s\",\"temperature_c\":%.2f,"
      "\"humidity_percent\":%.2f,\"mq2_adc\":%d}",
      NODE_ID, temperature, humidity, mq2);

    String topic = String("forest-sentinel/nodes/") + NODE_ID + "/telemetry";
    bool sent = mqtt.publish(topic.c_str(), payload);
    Serial.println(sent ? payload : "MQTT publish failed");
  }
}
