# Specifications

## Device

| | |
|---|---|
| Dimensions | To be measured |
| Weight | To be measured |
| Water | Water-resistant. Do not put CoughDetector into water. |

## Battery and charge

| | |
|---|---|
| Battery | Two Molicel INR18650-M35A lithium-ion cells in parallel. Each cell has a fuse and a temperature sensor. 3500 mAh for each cell. Total: 7000 mAh, 3.6 V, approximately 25 Wh. |
| Recording time with a full charge | To be measured. Design value: a maximum of approximately 72 hours. |
| Power supply | USB-C, 5 V, maximum 3 A |
| Charge time | To be measured |
| Minimum charge to start a recording | 15% |
| Charge at which a recording stops | 10% or less |

## Sensors

| Sensor | Function | Rate |
|---|---|---|
| Two microphones | Record the sound at the trachea and around the horse | 16,000 samples each second, 16-bit |
| Motion sensor | Records rotation (maximum ±2000 °/s) and acceleration (maximum ±8 g) | 3,200 samples each second |
| Magnetometer | Records the magnetic field | 20 samples each second |

## Data storage

| | |
|---|---|
| SD card | microSD, supplied with CoughDetector. CoughDetector operates only with this card. |
| Data quantity | Approximately 370 MB each hour, and approximately 27 GB for 72 hours. Calculated from the sample rates. |
| Recording files | A new file each hour |

## Clock

| | |
|---|---|
| Time | UTC |
| Error | Some seconds each day, from the specification of the clock crystal. Not measured on these devices. |
