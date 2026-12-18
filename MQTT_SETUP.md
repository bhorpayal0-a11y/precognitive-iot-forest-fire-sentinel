# MQTT setup

For a local bench network, Mosquitto can run on the Raspberry Pi Zero 2W.

```bash
sudo apt install mosquitto mosquitto-clients
sudo systemctl enable --now mosquitto
```

Edit `config/sentinel.yaml` so `mqtt.host` is the broker IP address reachable
from the gateway. Set the same IP in `MQTT_HOST` in the Arduino sketch.

Test broker locally:

```bash
mosquitto_sub -h 127.0.0.1 -t 'forest-sentinel/#' -v
```

For anything beyond an isolated lab network, configure broker credentials,
ACLs, firewall restrictions, and TLS. Do not expose anonymous MQTT access to
the public internet.
