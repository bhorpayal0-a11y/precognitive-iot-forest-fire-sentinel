import argparse
import json
import logging
import yaml
from .risk import classify_risk
from .logger import append_record

def validate_payload(payload):
    required = ("node_id", "temperature_c", "humidity_percent", "mq2_adc")
    if not isinstance(payload, dict):
        raise ValueError("Telemetry must be a JSON object")
    missing = [key for key in required if key not in payload]
    if missing:
        raise ValueError(f"Missing telemetry fields: {missing}")
    if not isinstance(payload["node_id"], str) or not payload["node_id"]:
        raise ValueError("node_id must be a non-empty string")
    for key in required[1:]:
        if payload[key] is not None and not isinstance(payload[key], (int, float)):
            raise ValueError(f"{key} must be numeric or null")
    return payload

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="config/sentinel.yaml")
    args = parser.parse_args()
    with open(args.config, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    logging.basicConfig(level=getattr(logging, cfg["gateway"].get("log_level", "INFO")))
    log = logging.getLogger("sentinel-gateway")

    import paho.mqtt.client as mqtt
    def on_connect(client, userdata, flags, reason_code, properties=None):
        log.info("MQTT connected: %s", reason_code)
        client.subscribe(cfg["mqtt"]["topic"])

    def on_message(client, userdata, msg):
        try:
            payload = validate_payload(json.loads(msg.payload.decode("utf-8")))
            risk = classify_risk(
                payload["temperature_c"], payload["humidity_percent"],
                payload["mq2_adc"], cfg["thresholds"]
            )
            record = append_record(cfg["gateway"]["data_file"], payload, risk)
            log.info("node=%s risk=%s data=%s",
                     payload["node_id"], risk["level"], record)
        except Exception as exc:
            log.warning("Rejected telemetry on %s: %s", msg.topic, exc)

    client = mqtt.Client(
        mqtt.CallbackAPIVersion.VERSION2,
        client_id=cfg["mqtt"]["client_id"]
    )
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect(cfg["mqtt"]["host"], int(cfg["mqtt"]["port"]),
                   int(cfg["mqtt"]["keepalive"]))
    client.loop_forever()

if __name__ == "__main__":
    main()
