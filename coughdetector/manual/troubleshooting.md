# Troubleshooting

Find what you see in the left column. If nothing here helps, [get help](#get-help).

## Device problems

| What you see | Likely cause | What to do |
|---|---|---|
| The lights stay off when you press the main button. | CoughDetector is off, or the battery is empty. | Hold the main button for 5–6 seconds. If nothing happens, [charge it](before-a-recording.md#charge-coughdetector). If it still won't turn on, it is a [suspect device](care-and-maintenance.md#put-a-suspect-device-aside). |
| CoughDetector doesn't respond. | It is stuck. | Hold the main button for about 20 seconds, until it restarts. |
| The status light flashes red briefly after you turn CoughDetector on. | The clock is not set. | [Set the clock](../../devicetool/manual/set-the-clock.md). CoughDetector can still record, but its times are wrong. |
| The status light is red while you hold the main button. | A USB cable is connected. The main button doesn't work with USB. | Unplug the USB cable. |
| The status light stays red. | A fault. | Don't delete anything, and [get help](#get-help). |
| CoughDetector doesn't start after you pressed the update button by accident. | It is waiting for a firmware update. | Follow the steps in [The update button](overview.md#the-update-button). |

## Recording problems

| What you see | Likely cause | What to do |
|---|---|---|
| A recording doesn't start. | The battery is below 15%, or the SD card is full. | [Charge CoughDetector](before-a-recording.md#charge-coughdetector), or [delete old recordings from the card](after-a-recording.md#delete-the-recordings-from-the-card). |
| A recording stopped early. | The battery ran low, the card was full, or a USB cable was unplugged. | Check the battery lights. `session_stop` in `SESSION.LOG` shows why it stopped. |
| After a restart, a new recording folder appears. | The previous recording was interrupted. CoughDetector never continues it. | Keep both folders. Start a new recording if needed. |

## Charging and computer problems

| What you see | Likely cause | What to do |
|---|---|---|
| CoughDetector doesn't charge. | The cable doesn't work, or the battery is too warm or too cold. | Try another USB-C cable, at 10–30 °C. If it still doesn't charge, it is a [suspect device](care-and-maintenance.md#put-a-suspect-device-aside). |
| The computer doesn't show CoughDetector. | It is recording, or the cable only charges. | Stop the recording. Try another cable. |
| All five battery lights are yellow. | CoughDetector doesn't know the charge level. | Charge it fully. |

For problems with the DeviceTool programs, see [DeviceTool troubleshooting](../../devicetool/manual/troubleshooting.md).

## Get help

Contact the maintainer: [janusnaefus on GitHub](https://github.com/janusnaefus). Send:

- the device ID, for example `C_001`;
- the firmware version, from the `boot` entry in `C_001_EVENTS.LOG`;
- what happened and when;
- the `C_001_EVENTS.LOG` file from the top folder of the card;
- the `SESSION.LOG` file of the affected recording.

> **Caution:** Don't send sound or movement files. Keep them, and share them only in a way your study approves.
