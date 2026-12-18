# Precognitive IoT – Forest-Fire Sentinel

An IoT-based environmental monitoring prototype for detecting potentially dangerous temperature, humidity, and smoke/gas conditions using wireless sensor nodes and a Raspberry Pi Zero 2W gateway.

> **Project status:** This repository is a configurable reference implementation. Confirm the actual wireless transport, node count, board pinout, sensor calibration, and alert delivery method against the hardware you built. The included firmware uses MQTT over Wi-Fi as an example architecture; it is not proof that MQTT was the transport used in your prototype.

## System features

- Arduino MKR WiFi 1010 sensor-node firmware.
- DHT11 temperature and relative-humidity sampling.
- MQ-2 analog smoke/gas sensor sampling.
- Configurable threshold-based risk classification.
- MQTT telemetry publishing over Wi-Fi.
- Raspberry Pi Zero 2W MQTT gateway and JSONL data logger.
- Sensor-node ID and timestamped readings.
- Basic unit tests for risk classification and payload validation.

## Hardware

| Component | Purpose |
|---|---|
| Arduino MKR WiFi 1010 | Wireless sensor node |
| DHT11 | Temperature and humidity |
| MQ-2 | Smoke / combustible-gas indicator |
| Raspberry Pi Zero 2W | Gateway, broker client and data logging |
| Wi-Fi access point | Wireless communication |
| Suitable regulated supply | Stable power for each board and sensor |

## Repository structure

```text
precognitive-iot-forest-fire-sentinel/
├── README.md
├── LICENSE
├── .gitignore
├── requirements.txt
├── config/
│   └── sentinel.yaml
├── firmware/
│   └── forest_fire_node/
│       └── forest_fire_node.ino
├── gateway/
│   ├── __init__.py
│   ├── risk.py
│   ├── gateway.py
│   └── logger.py
├── hardware/
│   ├── COMPONENTS.md
│   ├── PIN_CONNECTIONS.md
│   └── CALIBRATION.md
├── docs/
│   ├── SYSTEM_OVERVIEW.md
│   ├── MQTT_SETUP.md
│   └── diagrams/
│       └── architecture.mmd
├── tests/
│   ├── test_risk.py
│   └── test_payload.py
└── scripts/
    └── check_environment.py
```

## Thresholds

Initial example thresholds from the project concept:

- Temperature above 45 °C.
- Relative humidity below 30%.
- MQ-2 reading above 600 ADC counts.

These are prototype alert thresholds, **not validated fire-detection limits**. MQ-2 is a broad gas/smoke-sensitive sensor and its raw ADC value is not a calibrated ppm measurement. Sensor warm-up, baseline calibration, environmental conditions, placement, and false-alarm testing are essential.

The example risk engine reports:
- `NORMAL`: no configured threshold crossed.
- `WARNING`: one threshold crossed.
- `HIGH`: two or more thresholds crossed.

This logic is a demonstration and must not be used as a certified fire alarm or life-safety system.

## 1. Configure the gateway

Install Raspberry Pi OS and Python 3.9+.

```bash
sudo apt update
sudo apt install -y python3-venv python3-pip mosquitto mosquitto-clients
git clone https://github.com/YOUR_USERNAME/precognitive-iot-forest-fire-sentinel.git
cd precognitive-iot-forest-fire-sentinel
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

For a local development setup, start the MQTT broker:

```bash
sudo systemctl enable --now mosquitto
```

Edit `config/sentinel.yaml` and set the Raspberry Pi gateway's reachable IP address in the firmware. For a production or shared network, configure MQTT authentication and TLS; do not expose an unauthenticated broker to the public internet.

## 2. Configure and upload firmware

1. Install Arduino IDE.
2. Install the Arduino SAMD board package and select Arduino MKR WiFi 1010.
3. Install libraries: WiFiNINA, PubSubClient, and DHT sensor library.
4. Open `firmware/forest_fire_node/forest_fire_node.ino`.
5. Enter Wi-Fi credentials, MQTT broker IP, and node ID.
6. Verify DHT data pin and MQ-2 analog pin against your wiring.
7. Upload the firmware.

The firmware publishes JSON telemetry to `forest-sentinel/nodes/<node-id>/telemetry`.

## 3. Run the gateway

```bash
python -m gateway.gateway --config config/sentinel.yaml
```

Telemetry is printed to the terminal and appended to `data/telemetry.jsonl`.

## 4. Run tests

```bash
pytest -q
python scripts/check_environment.py
```

## 5. Hardware and safety notes

- Do not connect a 5V sensor output directly to a 3.3V-only MKR WiFi 1010 analog input. Check the MQ-2 module output voltage and use a suitable divider or level shifter.
- Confirm the DHT11 module's supply and logic-level requirements.
- MQ-2 modules require a substantial heater warm-up and stable supply. Follow the specific module datasheet.
- Calibrate sensor baselines and test false positives before interpreting alerts.
- This prototype is not a replacement for certified smoke detectors, fire alarms, or emergency response systems.

## Resume-ready project description

**Precognitive IoT – Forest-Fire Sentinel | Arduino MKR WiFi 1010, Raspberry Pi Zero 2W, IoT**

- Designed an IoT-based environmental monitoring architecture using wireless sensor nodes and a Raspberry Pi gateway.
- Integrated DHT11 and MQ-2 sensors to monitor temperature, humidity, and smoke/gas indicators.
- Implemented configurable threshold-based risk classification and wireless telemetry using MQTT.
- Developed a gateway-side data logging pipeline for monitoring sensor readings and identifying abnormal environmental conditions.

Use only the statements that accurately describe the hardware and software you actually implemented and demonstrated.

## Suggested GitHub repository description

`IoT forest-fire risk monitoring prototype using Arduino MKR WiFi 1010, DHT11, MQ-2 and Raspberry Pi Zero 2W gateway.`

Suggested topics: `iot`, `forest-fire-detection`, `arduino`, `mkr-wifi-1010`, `raspberry-pi`, `dht11`, `mq2`, `mqtt`, `embedded-systems`, `wireless-sensor-network`.

## License

MIT License. See `LICENSE`.
