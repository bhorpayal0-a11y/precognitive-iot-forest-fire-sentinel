from gateway.risk import classify_risk

THRESHOLDS = {"temperature_c": 45, "humidity_percent": 30, "mq2_adc": 600}

def test_normal_conditions():
    result = classify_risk(25, 55, 250, THRESHOLDS)
    assert result["level"] == "NORMAL"

def test_one_trigger_is_warning():
    result = classify_risk(50, 55, 250, THRESHOLDS)
    assert result["level"] == "WARNING"

def test_multiple_triggers_are_high():
    result = classify_risk(50, 20, 700, THRESHOLDS)
    assert result["level"] == "HIGH"
