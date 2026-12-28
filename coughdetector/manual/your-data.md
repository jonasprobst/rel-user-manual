# Your data

Each recording goes into its own folder on the SD card. This chapter explains the names, the files and the logs, and how CoughDetector keeps time. The [Data & Log Reference](../data-reference.md) explains how to read the files in detail.

## The device ID

Every CoughDetector has a device ID, for example `C_001`. It is shown in the window on the front, and every file and folder name on the card starts with it.

The device ID stays the same when you set the clock or change the card. A CoughDetector without an ID uses `C_` followed by a long factory number. Contact the maintainer if you see one.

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
| `SESSION.LOG` | What happened during the recording. See [Logs](#logs). |

A new file starts every hour. The first file has the number `0000000`.

Recordings made with older firmware may have lowercase file names. The converter reads both. Don't rename files.

## Files in the top folder of the card

| File | What it holds |
|---|---|
| `C_001_README.TXT` | A short guide to CoughDetector |
| `C_001_EVENTS.LOG` | Everything CoughDetector has done. See [Logs](#logs). |
| `C_001_RECOVERY.BIN` | Information about the last recording, for support |
| `C_001_FAULTS` | A folder with fault information, only if a fault happened |

Leave these files on the card.

## Logs

CoughDetector writes down what it does in two kinds of log file. You need them when something goes wrong, and analysts use them to check the recordings.

| Log file | Where | What it records |
|---|---|---|
| `C_001_EVENTS.LOG` | The top folder of the card | Everything CoughDetector does: starting, charging, recordings, faults |
| `SESSION.LOG` | Each recording folder | What happened during that one recording |

> **Caution:** Don't delete or edit the log files. Copy them with the recording folders, and keep the originals.

Each line is one entry. It starts with the time, the time since CoughDetector started, and the event name. More details follow as `name=value` pairs:

```text
utc=2026-11-26T11:56:48.614Z elapsed_ms=5120 event=session_start ...
```

These events are the ones you are most likely to look for:

| Event | Meaning |
|---|---|
| `boot` | CoughDetector started. Shows the device ID, firmware version and clock state. |
| `session_start`, `session_stop` | A recording folder was opened or closed. `session_stop` shows why the recording ended. |
| `record_start`, `record_stop` | Sampling started or stopped. |
| `battery` | Battery level, also once an hour during a recording. |
| `charging` | The charging state changed. |
| `shutdown` | CoughDetector was asked to turn off. |
| `recovery` | CoughDetector found a recording that was interrupted. |
| `fault` | Something went wrong. Keep the whole log file and the recording folder for support. |

The [Data & Log Reference](../data-reference.md#events-in-the-logs) explains the fields of these events.

### Open a log in a spreadsheet

1. Copy the log file to your computer, and work on the copy.
2. In Excel or LibreOffice Calc, open the copy as a text file.
3. Choose **Delimited**, with **Space** as the delimiter. Turn on **Treat consecutive delimiters as one** (Excel) or **Merge delimiters** (LibreOffice).
4. Set the text qualifier to none and every column to **Text**.

**Result:** Each `name=value` pair is in its own cell. The third column holds the event name, so you can filter by event. Because the columns are Text, the times and long numbers stay exactly as they are.

## Times and the device clock

The device clock names the recording folders and stamps every log entry. It runs on UTC, not local time, and doesn't change for summer time. In the logs, a time looks like `2026-11-26T11:56:48.614Z`: the `T` separates date and time, and the `Z` means UTC.

To get Swiss time, add 1 hour in winter and 2 hours in summer. For example, `2026-11-26T11:56:48.614Z` is 12:56:48 in Bern.

The device clock can drift by a few seconds a day, more when it is much warmer or colder than room temperature. This figure comes from the clock crystal's specification and has not been measured on CoughDetector. That is why you set the clock before every study, and check it after.

If the clock is not set, CoughDetector still records, but its dates and times are wrong. Folder names then show `NO_RTC`, and logs show `utc=invalid_rtc` instead of a time.

Times inside a recording are calculated by counting samples. Over a long recording, this can differ from clock time: one test in December 2026 found differences of several seconds per hour. If you need to align recordings with each other or with a camera, contact the maintainer before analysis.
