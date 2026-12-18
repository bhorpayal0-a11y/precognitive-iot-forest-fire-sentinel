# Sensor calibration and validation

## DHT11
- Compare readings against a trusted reference instrument.
- Mount away from the MQ-2 heater, direct sunlight, and water ingress.
- Respect the sensor's sampling interval and operating range.

## MQ-2
- Follow the exact module datasheet for initial burn-in / preheat.
- Record stable clean-air baseline readings in the intended environment.
- Test response using safe, controlled procedures only; do not create fires or
  expose people to hazardous gases.
- The raw ADC count is not ppm. Do not label raw readings as ppm without a
  validated calibration curve and reference gas measurements.
- Recheck baseline over time and across temperature/humidity changes.

## Thresholds
The configured values (45 °C, 30% RH, 600 ADC counts) are project prototype
thresholds. Tune them using documented tests; they are not universal fire limits.
Use multiple readings, filtering, sensor fault detection, and alert confirmation.
