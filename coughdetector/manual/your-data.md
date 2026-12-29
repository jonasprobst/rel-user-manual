# Your data

CoughDetector puts each recording into a different folder on the SD card. This chapter gives information about the names, the files, the logs, and the device clock. For instructions about how to read the files, refer to the [Data & Log Reference](../data-reference.md).

## The device ID

Each CoughDetector has a device ID, for example `C_001`. You can find it on the front of CoughDetector. The names of the recording folders and of the files in the top folder of the card start with the device ID.

The device ID does not change when you set the clock or when the maintainer replaces the card. If a CoughDetector has no ID, it uses `C_` and a long factory number. If you see such a number, contact the maintainer.

## Recording folders

The name of a folder has five parts, for example `C_001_20261218_213045_20261028_00`:

| Part | Example | Description |
|---|---|---|
| Device ID | `C_001` | The device that made the recording |
| Date | `20261218` | Start date in UTC: 18 December 2026 |
| Time | `213045` | Start time in UTC: 21:30:45 |
| Code | `20261028` | A constant code that is the same in each folder |
| Number | `00` | Increases if there is a folder with the same name |

If the clock was not set, the name contains `NO_RTC` and does not contain the date and the time.

## Files in a recording folder

| Files | Contents |
|---|---|
| `M0000000.WAV`, `M0000001.WAV`, … | Sound from the two microphones |
| `I0000000.WAV`, `I0000001.WAV`, … | Movement: rotation and acceleration |
| `G0000000.BIN`, `G0000001.BIN`, … | Magnetic field. Before you open this file, [convert it to CSV](../../devicetool/manual/convert-magnetic-data.md). |
| `GMETA00.JSN` | Configuration of the magnetic sensor |
| `SESSION.LOG` | Log of the recording. Refer to [Logs](#logs). |

CoughDetector starts a new file each hour. The number of the first file is `0000000`.

Recordings from previous firmware versions can have file names in lowercase letters. The converter can read the two types of names. Do not change the names of files.

## Files in the top folder of the card

| File | Contents |
|---|---|
| `C_001_README.TXT` | A short guide to CoughDetector |
| `C_001_EVENTS.LOG` | Log of all operations of CoughDetector. Refer to [Logs](#logs). |
| `C_001_RECOVERY.BIN` | Information about the last recording, for support |
| `C_001_FAULTS` | A folder with information about malfunctions. It is there only if a malfunction occurred. |

Do not remove these files from the card.

## Logs

CoughDetector records its operations in two types of log file. If a problem occurs, the maintainer uses the log files to find the cause. Analysts use the log files to examine the recordings.

| Log file | Location | Contents |
|---|---|---|
| `C_001_EVENTS.LOG` | The top folder of the card | All operations of CoughDetector: starts, charges, recordings, and malfunctions |
| `SESSION.LOG` | Each recording folder | The operations during that recording |

> **Caution:** Do not delete or change the log files. If you do, analysts cannot examine the recordings correctly. Copy the log files with the recording folders, and keep the initial files.

Each line in a log file is one entry. The line starts with the time, the time after the start of CoughDetector, and the event name. After the event name, there are more data in `name=value` pairs:

```text
utc=2026-11-26T11:56:48.614Z elapsed_ms=5120 event=session_start ...
```

You will look for these events most frequently:

| Event | Description |
|---|---|
| `boot` | CoughDetector started. The entry shows the device ID, the firmware version, and the clock status. |
| `session_start`, `session_stop` | CoughDetector opened or closed a recording folder. `session_stop` shows the cause. |
| `record_start`, `record_stop` | CoughDetector started or stopped the data collection from the sensors. |
| `battery` | The battery level. During a recording, CoughDetector also writes this entry each hour. |
| `charging` | The charging status changed. |
| `shutdown` | CoughDetector received a command to stop. |
| `recovery` | CoughDetector found a recording that stopped before it was completed. |
| `fault` | A malfunction occurred. Keep the full log file and the recording folder for support. |

For the fields of these events, refer to the [Data & Log Reference](../data-reference.md#events-in-the-logs).

### Open a log in a spreadsheet

1. Copy the log file to your computer. Use only the copy.
2. In Excel or LibreOffice Calc, open the copy as a text file.
3. Select **Delimited**, and select **Space** as the delimiter.
4. Select **Treat consecutive delimiters as one** (Excel) or **Merge delimiters** (LibreOffice).
5. Set the text qualifier to none.
6. Set all columns to **Text**.

**Result:** Each `name=value` pair is in a different cell. The third column contains the event name. Use this column to find all entries for one event. Because the columns are set to **Text**, the times and the long numbers do not change.

## Times and the device clock

CoughDetector uses the time of the device clock in the names of the recording folders and in each log entry. The device clock uses UTC, not local time. It does not change to summer time.

In the logs, a time has this format: `2026-11-26T11:56:48.614Z`. The `T` is between the date and the time. The `Z` shows that the time is in UTC.

To calculate Swiss time, add 1 hour in winter and 2 hours in summer. For example, `2026-11-26T11:56:48.614Z` is 12:56:48 in Bern.

The device clock can become some seconds fast or slow each day. This error increases when CoughDetector is much warmer or colder than room temperature. This value is from the specification of the clock crystal. We did not measure it on CoughDetector. Because of this error, set the clock before each recording, and do a check of the clock after each recording.

If the clock is not set, CoughDetector can record, but the dates and times are incorrect. Then, the folder names show `NO_RTC`, and the logs show `utc=invalid_rtc`.

To calculate the times in a recording, count the sound samples. A crystal controls the sample rate, and a different crystal controls the device clock. In a test in December 2026, the difference between the two was approximately 0.02 seconds each hour. We did not do a test of the alignment with a camera.
