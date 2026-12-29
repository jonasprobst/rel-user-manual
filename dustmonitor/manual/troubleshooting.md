# Troubleshooting

Find what you see in the left column. If nothing here helps, [get help](#get-help).

## Device problems

| What you see | Likely cause | What to do |
|---|---|---|
| The lights stay off when you press the main button. | DustMonitor is off, or the battery is empty. | Hold the main button for 5–6 seconds. If nothing happens, [charge it](before-a-recording.md#charge-dustmonitor). If it still won't turn on, it is a [suspect device](care-and-maintenance.md#put-a-suspect-device-aside). |
| DustMonitor doesn't respond. | It is stuck. | Hold the main button for about 20 seconds, until it restarts. |
| The status light flashes red briefly after you turn DustMonitor on. | The clock is not set. | [Set the clock](../../devicetool/manual/set-the-clock.md). DustMonitor can still record, but its times are wrong. |
| The status light is red while you hold the main button. | A USB cable is connected. The main button doesn't work with USB. | Unplug the USB cable. |
| The status light stays red. | A fault. | Don't delete anything, and [get help](#get-help). |
| DustMonitor doesn't start after you pressed the update button by accident. | It is waiting for a firmware update. | Follow the steps in [The update button](overview.md#the-update-button). |

## Recording problems

| What you see | Likely cause | What to do |
|---|---|---|
| A recording doesn't start. | The battery is below 15%, or the SD card is full. | [Charge DustMonitor](before-a-recording.md#charge-dustmonitor), or ask the maintainer to clear the card. |
| A recording stopped early. | The battery ran low, the card was full, or a USB cable was unplugged. | Check the battery lights. `session_stop` in `SESSION.LOG` shows why it stopped. |
| After a restart, a new recording folder appears. | The previous recording was interrupted. DustMonitor never continues it. | Keep both folders. Start a new recording if needed. |
| You can't delete files on the card. | DustMonitor doesn't allow deleting over USB yet. | Ask the maintainer to clear the card. |

## Charging and computer problems

| What you see | Likely cause | What to do |
|---|---|---|
| DustMonitor doesn't charge. | The cable doesn't work, or the battery is too warm or too cold. | Try another USB-C cable, at 10–30 °C. If it still doesn't charge, it is a [suspect device](care-and-maintenance.md#put-a-suspect-device-aside). |
| DustMonitor doesn't appear on the computer when connected to a docking station's port. | Some docking station ports don't work with DustMonitor. | Connect it to a USB port on the computer itself. To charge it, use the power adapter from the kit. |
| The computer doesn't show DustMonitor. | It is recording, or the cable only charges. | Stop the recording. Try another cable. |
| All five battery lights are yellow. | DustMonitor doesn't know the charge level. | Charge it fully. |

For problems with the DeviceTool programs, see [DeviceTool troubleshooting](../../devicetool/manual/troubleshooting.md).

## Get help

Contact the maintainer: [janusnaefus on GitHub](https://github.com/janusnaefus). Send:

- the device ID, for example `D_001`;
- the firmware version, from the `boot` entry in `D_001_EVENTS.LOG`;
- what happened and when;
- the `D_001_EVENTS.LOG` file from the top folder of the card;
- the `SESSION.LOG` file of the affected recording.

Keep the recording folders, and share them only in a way your study approves.
