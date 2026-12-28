# DustMonitor Data & Log Reference

This reference is for data analysts. It explains what DustMonitor records, how to open the files and how to convert the values. Firmware internals are in the firmware repository.

## What is in a recording folder

| Files | Content | Format |
|---|---|---|
| `P0000000.CSV`, … | Dust, from the dust sensor (Plantower PMS7003) | CSV, 21 columns, about one row per second |
| `S0000000.CSV`, … | Temperature and humidity, from the Sensirion SHT40 | CSV, 16 columns, one row per second |
| `SESSION.LOG` | Settings, timing, counts, hourly beeps and why the recording stopped | Text. See [Logs](manual/your-data.md#logs). |

Both kinds of file start a new file every hour; the last one can be shorter. Row numbers continue from one file to the next. Copy all files in the folder.

### Folder name

`<device ID>_<YYYYMMDD>_<HHMMSS>_20261207_<nn>`, for example `D_001_20261218_213045_20261207_00`.

- Date and time are the UTC time the recording was set up.
- `<nn>` counts up from `00` if the name already exists.
- Without a set clock, the name is `<device ID>_NO_RTC_20261207_<nn>`.

Older firmware may have written lowercase names, `#` comment lines in the CSV files and a `recover.bin` file. Keep them as they are.

## Open the CSV files

DustMonitor's files are already CSV files. No converter is needed.

1. In Excel or LibreOffice Calc, open the file as a text file.
2. Choose **Comma** as the delimiter and a point as the decimal separator.
3. Use the first row as column names.
4. Set long counter and time columns to **Text**, so the spreadsheet doesn't round them.

**Result:** One header row, then one row per reading. There are no comments or summary rows.

An empty cell means there was no value. Never fill it with an earlier value.

For older files with `#` comment lines, skip those lines when you import.

## Dust columns (`P*.CSV`)

| Columns | Meaning |
|---|---|
| `sequence` | Reading number, continuing across files |
| `rx_checkpoint_us`, `checkpoint_kind`, `gap_us` | When the reading arrived, in microseconds. Not the moment the sensor measured. [Correct the time](#correct-the-dust-reading-times) before you use it. |
| `warmup_lt30s` | `1` during the first 30 seconds after the sensor started. Leave out more than these rows: see the note below. |
| `version`, `error_code` | Sensor status |
| `pm1_cf1_ug_m3`, `pm2_5_cf1_ug_m3`, `pm10_cf1_ug_m3` | PM1, PM2.5 and PM10 in µg/m³, CF=1 values |
| `pm1_atmos_ug_m3`, `pm2_5_atmos_ug_m3`, `pm10_atmos_ug_m3` | PM1, PM2.5 and PM10 in µg/m³, atmospheric values |
| `count_gt0_3um_per_0_1L` to `count_gt10um_per_0_1L` | Number of particles larger than the named size, per 0.1 litre of air |
| `checksum`, `dma_end_offset` | Data checks. Keep them. |

The sensor sends a reading about once a second, not on an exact schedule. Use `rx_checkpoint_us` and `gap_us` to see the real spacing.

> **Note:** Leave out the dust readings from the first 60 seconds of each recording: the sensor needs this time to warm up. These are the rows in the first file where `rx_checkpoint_us` is below `60000000`. The `warmup_lt30s` column marks only the first 30 seconds.

## Temperature and humidity columns (`S*.CSV`)

| Columns | Meaning |
|---|---|
| `attempt` | Reading number, continuing across files |
| `status` | `1` valid, `0` failed, `2` cancelled |
| `error`, `crc_error` | Why a reading failed |
| `temperature_mC` | Temperature in thousandths of a degree. Divide by 1000 for °C. |
| `humidity_milli_pct` | Relative humidity in thousandths of a percent. Divide by 1000 for %. |
| `temperature_ticks`, `humidity_ticks`, `rh_clip` | Raw sensor values, and a flag when humidity was cut off at 0 or 100% |
| `rtc_before_ms`, `pm_elapsed_us`, `rtc_after_ms`, `generation` | Times that link this reading to the dust readings |
| `command_done_rtc_us`, `read_start_rtc_us`, `read_done_rtc_us` | When the reading was requested and read, in microseconds |

A failed or cancelled reading keeps its row, with the measurement cells empty. Use only rows with `status` = `1`.

## Timing

Dust readings and temperature readings have their own timing. A row number or file number doesn't tell you which readings happened at the same time. Use the time columns.

### Correct the dust reading times

The dust readings and beeps are timed by a counter that is not crystal-accurate. In a December 2026 test it ran 13.7 seconds per hour fast. The error differs between devices and with temperature, so correct each recording on its own. The temperature rows record the counter and the device clock side by side:

1. In the `S*.CSV` files, use the rows with `status` = `1`.
2. For each row, take the middle of `rtc_before_ms` and `rtc_after_ms`. This is the device-clock time in milliseconds.
3. Fit a straight line of that time against `pm_elapsed_us`, for example with `SLOPE` and `INTERCEPT` in a spreadsheet.
4. Apply the line to `rx_checkpoint_us` of each dust reading and to the `_us` times of each `beep` entry.
5. For UTC, find `acquisition_anchor` in `SESSION.LOG`. Add the time since its `rtc_monotonic_ms` to its `utc_stamp` and `utc_subsecond_ticks` (in 1/1024 s).

**Result:** Each dust reading and beep has a time on the device clock. In the December test, the line fitted to within 0.3 seconds over 15 hours.

### Match with other equipment

The device beeps (4 kHz) at the start of a recording and once an hour. Each beep has a `beep` entry in `SESSION.LOG` with its timing. Correct its times first. Then you can use it to match DustMonitor with a camera or a sound recording, within the time range in the log.

Read [Times and the device clock](manual/your-data.md#times-and-the-device-clock) before you align recordings with other equipment.

## Events in the logs

[Logs](manual/your-data.md#logs) explains the log format and the most common events. DustMonitor adds these fields:

| Event | Fields |
|---|---|
| `session_start` | `rtc_valid` (clock set), `chunk_seconds` (file length), `path` (recording folder) |
| `file_layout` | The names of the dust and temperature files |
| `acquisition_anchor` | Links the device clock to UTC at the start of the recording: `rtc_monotonic_ms`, `utc_stamp`, `utc_subsecond_ticks` |
| `record_stop`, `session_stop` | `pm_frames` and `sht_rows` (number of rows), `complete_recording` |
| `session_stop` | Why the recording ended: `button`, `shutdown`, `capacity` (card full), `bench` or `acquisition_fault` |
| `battery` | `voltage_mV`, `soc_percent` (charge in %), `remaining_mAh`, `full_mAh`. Use them only when `valid=1`. |
| `chunk` | A new hourly file started: `index` |
| `beep` | Timing of a beep: `scheduled_us`, `frequency_hz`, `cycles`, and whether it was `skipped` or `aborted` |
| `prior_marker` | The previous recording was interrupted. Its folder is kept, and its last minutes may be missing. |
| `fault` | Something went wrong. Keep the whole log and the recording folder. |

`complete_recording=1` means the recording was closed cleanly. If it is missing or `0`, the files may end early. Failed temperature rows stay failed either way.
