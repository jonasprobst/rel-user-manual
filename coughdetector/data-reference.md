# CoughDetector Data & Log Reference

This reference is for data analysts. It explains what CoughDetector records, how to open the files and how to convert the values. Byte layouts and firmware internals are in the firmware repository.

## What is in a recording folder

| Files | Content | Format |
|---|---|---|
| `M0000000.WAV`, … | Sound from two microphones | WAV, 16,000 samples per second, 2 channels, 16-bit signed |
| `I0000000.WAV`, … | Motion: rotation and acceleration | WAV, 3,200 samples per second, 6 channels, 16-bit signed |
| `G0000000.BIN`, … | Magnetic field, about 20 samples per second | Compact binary. [Convert it to CSV](../devicetool/manual/convert-magnetic-data.md). |
| `GMETA00.JSN` | Magnetic sensor settings and timing | JSON |
| `SESSION.LOG` | Settings, timing, counts and why the recording stopped | Text. See [Logs](manual/your-data.md#logs). |

Sound and motion files hold one hour each; the last one can be shorter. Magnetic files hold 72,000 samples each, also about one hour. Magnetic and sound files don't start at the same moment. Match them by their saved times, not by file number.

### Folder name

`<device ID>_<YYYYMMDD>_<HHMMSS>_<code>_<nn>`, for example `C_001_20261218_213045_ABCDEF01_00`.

- Date and time are the UTC time the recording was set up.
- `<code>` is a random 8-character code. `<nn>` counts up from `00` if the name already exists.
- Without a set clock, the name is `<device ID>_NO_RTC_<code>_<nn>`.

Older firmware wrote lowercase file names. Don't rename them.

## Sound

The two channels are two microphones, in the order left, right. One sits at the trachea. The other sits behind the opening on the top of the case and records the sound around the horse. Which channel is which microphone: to be confirmed.

## Motion

The six channels are, in this order: `gx`, `gy`, `gz` (rotation) and `ax`, `ay`, `az` (acceleration). There are exactly 5 sound samples for every motion sample.

The values are raw counts. With the current firmware's ranges, ±2000 °/s and ±8 g:

| Channels | Multiply the counts by | Unit |
|---|---|---|
| `gx`, `gy`, `gz` | 0.070 | °/s |
| `ax`, `ay`, `az` | 0.000244 | g |

Older recordings may use other ranges. Always take the range and scale from the recording's `SESSION.LOG`. The axis directions relative to the case: to be confirmed.

## Magnetic field

After conversion, the `magnetic_csv` folder holds one CSV file per magnetic file. It also holds a copy of the settings, `gmeta00.json`, and a short field guide.

- `x_raw`, `y_raw`, `z_raw` are signed raw counts. The nominal scale is 0.15 µT per count. Check the sensor name and scale in `gmeta00.json`.
- An empty field means there was no reading. A zero is a real zero.
- The converter doesn't calibrate, smooth or fill gaps.

## Timing

Each recording has one start time in UTC. Sound sample number *n* is nominally *n* / 16,000 seconds after the first sample. Read [Times and the device clock](manual/your-data.md#times-and-the-device-clock) before you align recordings with other equipment.

Sound, motion and magnetic samples are not taken at exactly the same moment. The magnetic sensor has its own clock.

To get a more accurate sample rate, use the clock times of the first and last sample:

1. In `SESSION.LOG`, find the `acquisition_anchor` entries.
2. Take the first-sample time (`first_lower` to `first_upper`) and the last-sample time (`last_lower` to `last_upper`). Widen each range by `interval_expand_ms`.
3. Count the sound samples in all `M*.WAV` files.
4. Divide the number of samples minus one by the time between the first and last sample.

**Result:** The actual sound sample rate of this recording. The motion rate is one fifth of it.

The clock times are accurate to a few tens of milliseconds. The device clock itself can drift; see [Times and the device clock](manual/your-data.md#times-and-the-device-clock).

## Events in the logs

[Logs](manual/your-data.md#logs) explains the log format and the most common events. CoughDetector events use the fields `reason`, `d0`, `d1` and `d2`. Their meaning depends on the event:

| Event | Meaning of the fields |
|---|---|
| `record_start reason=3` | Continuous recording. `d1`: length of one sound file in seconds. `d2`: samples per magnetic file. |
| `record_stop reason=4` | Summary. `d0`: number of data blocks. `d1`: number of magnetic samples. |
| `session_stop` | `reason` says why the recording ended: `normal`, `button`, `shutdown`, `capacity` (card full), `low_battery` or `bench`. |
| `battery reason=1` or `2` | First or hourly battery entry. The battery voltage in mV is `d0` modulo 65,536. |
| `shutdown reason=2` or `3` | The device closed a recording and turned off, or turned off while idle. |
| `recovery reason=3` | The device found an interrupted recording. Keep its files together. |

The other packed values in `battery` and `charging` entries are raw sensor words. The firmware repository explains them.

## Open the files

### Python

```python
import soundfile as sf

sound, rate = sf.read("M0000000.WAV", dtype="int16")   # shape: (samples, 2)
motion, rate = sf.read("I0000000.WAV", dtype="int16")  # shape: (samples, 6)
rotation_dps = motion[:, 0:3] * 0.070       # current range, ±2000 °/s
acceleration_g = motion[:, 3:6] * 0.000244  # current range, ±8 g
```

### R

```r
library(tuneR)
sound  <- readWave("M0000000.WAV")
motion <- readWave("I0000000.WAV", toWaveMC = TRUE)
```

### MATLAB

```matlab
[sound, rate] = audioread("M0000000.WAV", "native");
[motion, rate] = audioread("I0000000.WAV", "native");
rotation_dps = double(motion(:, 1:3)) * 0.070;
```

In a spreadsheet, open magnetic CSV files and logs with every column set to Text. [Convert magnetic data](../devicetool/manual/convert-magnetic-data.md) and [Open a log in a spreadsheet](manual/your-data.md#open-a-log-in-a-spreadsheet) show how.
