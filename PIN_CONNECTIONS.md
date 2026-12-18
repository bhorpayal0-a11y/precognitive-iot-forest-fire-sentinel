# Example pin connections

These are starting examples only. Verify the pin labels and voltage limits for
your exact MKR WiFi 1010 board and sensor breakout modules.

| Sensor/module | Module pin | MKR WiFi 1010 |
|---|---|---|
| DHT11 | DATA | D2 (example) |
| DHT11 | VCC | Supply allowed by module datasheet |
| DHT11 | GND | GND |
| MQ-2 analog module | AO | A0 only after confirming output <= 3.3V |
| MQ-2 module | GND | GND |
| MQ-2 module | VCC | Supply per module specification |

**Critical:** Many MQ-2 breakout boards are powered at 5V and can output analog
voltages above 3.3V. The MKR WiFi 1010 analog input is not 5V tolerant. Measure
the AO voltage over its full expected range and use a properly designed divider
or level-conditioning circuit. Ensure common ground.

MQ-2 modules have a heater and may draw considerably more current than a GPIO
pin can provide. Never power the heater from a GPIO pin.
