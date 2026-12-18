def classify_risk(temperature_c, humidity_percent, mq2_adc, thresholds):
    """Return NORMAL/WARNING/HIGH using the configured demonstration thresholds."""
    flags = {
        "high_temperature": temperature_c is not None and
            temperature_c > thresholds["temperature_c"],
        "low_humidity": humidity_percent is not None and
            humidity_percent < thresholds["humidity_percent"],
        "high_mq2": mq2_adc is not None and mq2_adc > thresholds["mq2_adc"],
    }
    count = sum(flags.values())
    level = "NORMAL" if count == 0 else ("WARNING" if count == 1 else "HIGH")
    return {"level": level, "flags": flags, "trigger_count": count}
