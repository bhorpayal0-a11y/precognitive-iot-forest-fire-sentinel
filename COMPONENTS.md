# Components and purpose

| Component | Function | Notes |
|---|---|---|
| Arduino MKR WiFi 1010 | Wireless sensor node | 3.3V logic board |
| DHT11 | Temperature and humidity | Slow, low-cost sensor; observe timing limits |
| MQ-2 module | Smoke / combustible gas response | Requires heater warm-up and calibration |
| Raspberry Pi Zero 2W | MQTT gateway and data logger | Runs Python gateway and MQTT broker/client |
| Wi-Fi access point | Wireless telemetry | Use authenticated network for deployment |
| Regulated power supplies | Stable operation | Size supplies for board and MQ-2 heater current |

Exact module versions and quantities should match the hardware actually assembled.
