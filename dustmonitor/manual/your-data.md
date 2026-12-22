# Your data

Each recording goes into its own folder on the SD card. This chapter explains the names and files. The [Data & Log Reference](../data-reference.md) explains how to read them.

## Your device ID

Every DustMonitor has a device ID, for example `D_001`. It is shown in the window on the front, and every file and folder name on the card starts with it.

The device ID stays the same when you set the clock or change the card. A device without an ID uses `D_` followed by a long factory number. Contact the maintainer if you see one.

## Recording folders

A folder name has five parts, for example `D_001_20261218_213045_20261207_00`:

| Part | Example | Meaning |
|---|---|---|
| Device ID | `D_001` | The device that made the recording |
| Date | `20261218` | Start date in UTC: 18 December 2026 |
| Time | `213045` | Start time in UTC: 21:30:45 |
| Code | `20261207` | A fixed code, the same in every folder |
| Number | `00` | Counts up if a name already exists |

If the clock was not set, the date and time are replaced by `NO_RTC`.

## Files in a recording folder

| Files | What they hold |
|---|---|
| `P0000000.CSV`, `P0000001.CSV`, … | Dust measurements, about one per second |
| `S0000000.CSV`, `S0000001.CSV`, … | Temperature and humidity, about one per second |
| `SESSION.LOG` | What happened during the recording, including the hourly beeps. See [Logs](../../shared/logs.md). |

A new file starts every hour. The first file has the number `0000000`. You can open the CSV files in a spreadsheet.

The dust sensor needs 30 seconds after the start of a recording to settle. Those first rows are marked, so analysts can leave them out.

## Files in the top folder of the card

| File | What it holds |
|---|---|
| `D_001_README.TXT` | A short guide to the device |
| `D_001_EVENTS.LOG` | Everything the device has done. See [Logs](../../shared/logs.md). |
| `D_001_RECORD.STA` | Information about the last recording, for support |

Leave these files on the card.

## Older recordings

Recordings made with older firmware may have lowercase file names. Don't rename files.
