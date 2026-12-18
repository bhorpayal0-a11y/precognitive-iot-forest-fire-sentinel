import pytest
from gateway.gateway import validate_payload

def test_valid_payload():
    data = {"node_id":"node-1", "temperature_c": 32.5,
            "humidity_percent": 40, "mq2_adc": 400}
    assert validate_payload(data) == data

def test_missing_field_rejected():
    with pytest.raises(ValueError):
        validate_payload({"node_id":"node-1"})

def test_non_numeric_sensor_rejected():
    data = {"node_id":"node-1", "temperature_c":"hot",
            "humidity_percent":40, "mq2_adc":400}
    with pytest.raises(ValueError):
        validate_payload(data)
