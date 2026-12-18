# System overview

1. MKR WiFi 1010 reads DHT11 temperature/humidity and MQ-2 analog output.
2. Node builds a JSON telemetry message with node ID and sensor readings.
3. Node publishes telemetry to an MQTT topic over Wi-Fi.
4. Raspberry Pi Zero 2W subscribes to the telemetry topic.
5. Gateway validates payload, applies configured threshold logic, and appends
   readings and risk state to a JSON Lines log file.

This implementation demonstrates a sensor-to-gateway data path. It does not
provide certified fire detection, cloud notification, mesh networking, or
redundant alarm delivery unless those features are separately added and tested.
