# Logs

The device writes down what it does in two kinds of log files. You need them when something goes wrong, and data analysts use them to check the recordings.

| Log file | Where | What it records |
|---|---|---|
| `<device ID>_EVENTS.LOG`, for example `C_001_EVENTS.LOG` | The top folder of the card | Everything the device does: starting, charging, recordings, faults |
| `SESSION.LOG` | Each recording folder | What happened during that one recording |

> **Caution:** Don't delete or edit the log files. Copy them with the recording folders, and keep the originals.

## Read a log entry

Each line is one entry. It starts with the time, the time since the device started, and the event name. More details follow as `name=value` pairs. For example:

```text
utc=2026-11-26T11:56:48.614Z elapsed_ms=5120 event=session_start ...
```

Times are in UTC. See [Timing and synchronisation](timing-and-sync.md).

## Common events

| Event | Meaning |
|---|---|
| `boot` | The device started. Shows the device ID, firmware version and clock state. |
| `session_start`, `session_stop` | A recording folder was opened or closed. `session_stop` shows why the recording ended. |
| `record_start`, `record_stop` | Sampling started or stopped. |
| `battery` | Battery level, also once an hour during a recording. |
| `charging` | The charging state changed. |
| `shutdown` | The device was asked to turn off. |
| `recovery` | The device found a recording that was interrupted. |
| `fault` | Something went wrong. Keep the whole log file and the recording folder for support. |

The Data & Log Reference of your device explains every field.

## Open a log in a spreadsheet

1. Copy the log file to your computer. Work on the copy.
2. In Excel or LibreOffice Calc, open the copy as a text file.
3. Choose **Delimited**, with **Space** as the delimiter. Turn on **Treat consecutive delimiters as one** (Excel) or **Merge delimiters** (LibreOffice).
4. Set the text qualifier to none and every column to **Text**.

**Result:** Each `name=value` pair is in its own cell. The third column holds the event name, so you can filter by event.

Setting the columns to Text keeps the times and long numbers exactly as they are.
