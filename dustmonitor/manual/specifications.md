# Specifications

## Device

| | |
|---|---|
| Size | To be measured |
| Weight | To be measured, with and without the halter |
| Water | Water-resistant. Not for use under water. |

## Battery and charging

| | |
|---|---|
| Battery | Two Molicel INR18650-M35A lithium-ion cells in parallel, each with its own fuse and temperature sensor. 3500 mAh per cell; 7000 mAh, 3.6 V, about 25 Wh in total. |
| Runtime on a full charge | To be measured. Designed for up to about 72 hours. |
| Charging | USB-C, 5 V, up to 3 A |
| Charge time | To be measured |
| Recording starts | Only above 15% charge |
| Recording stops | At 10% charge or less |

## Sensors

| Sensor | What it records | Rate |
|---|---|---|
| Dust sensor (Plantower PMS7003) | Dust mass (PM1, PM2.5, PM10) and particle counts | About one reading per second |
| Temperature and humidity sensor (Sensirion SHT40) | Air temperature and relative humidity | One reading per second |
| Beeper | A short beep at the start of a recording and once an hour | — |

The dust sensor needs to warm up after a recording starts. Its datasheet asks for at least 30 seconds. The manual uses 60 seconds to be safe. Warm-up has not been measured on DustMonitor.

## Storage

| | |
|---|---|
| SD card | microSD, fitted at delivery. DustMonitor works only with this card. |
| Card use | To be measured. The files are small text files. |
| Recording files | A new file every hour |

## Clock

| | |
|---|---|
| Time | UTC |
| Drift | A few seconds a day, from the clock crystal's specification. Not measured on these devices. |
