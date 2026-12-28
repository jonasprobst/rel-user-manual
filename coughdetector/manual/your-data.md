# Your data

Each recording goes into its own folder on the SD card. This chapter explains the names and files. The [Data & Log Reference](../data-reference.md) explains how to read them.

## Your device ID

Every CoughDetector has a device ID, for example `C_001`. It is shown in the window on the front, and every file and folder name on the card starts with it.

The device ID stays the same when you set the clock or change the card. A device without an ID uses `C_` followed by a long factory number. Contact the maintainer if you see one.

## Recording folders

A folder name has five parts, for example `C_001_20261218_213045_20261028_00`:

| Part | Example | Meaning |
|---|---|---|
| Device ID | `C_001` | The device that made the recording |
| Date | `20261218` | Start date in UTC: 18 December 2026 |
| Time | `213045` | Start time in UTC: 21:30:45 |
| Code | `20261028` | A fixed code, the same in every folder |
| Number | `00` | Counts up if a name already exists |

If the clock was not set, the date and time are replaced by `NO_RTC`.

## Files in a recording folder

| Files | What they hold |
|---|---|
| `M0000000.WAV`, `M0000001.WAV`, … | Sound from the two microphones |
| `I0000000.WAV`, `I0000001.WAV`, … | Movement: rotation and acceleration |
| `G0000000.BIN`, `G0000001.BIN`, … | Magnetic field. [Convert it to CSV](../../devicetool/manual/convert-magnetic-data.md) to open it. |
| `GMETA00.JSN` | Settings of the magnetic sensor |
| `SESSION.LOG` | What happened during the recording. See [Logs](../../shared/logs.md). |

A new file starts every hour. The first file has the number `0000000`.

## Files in the top folder of the card

| File | What it holds |
|---|---|
| `C_001_README.TXT` | A short guide to the device |
| `C_001_EVENTS.LOG` | Everything the device has done. See [Logs](../../shared/logs.md). |
| `C_001_RECOVERY.BIN` | Information about the last recording, for support |
| `C_001_FAULTS` | A folder with fault information, only if a fault happened |

Leave these files on the card.

## Older recordings

Recordings made with older firmware may have lowercase file names. The converter reads both. Don't rename files.
