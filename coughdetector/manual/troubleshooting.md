# Troubleshooting

Find your problem in the first column. If you cannot find a solution here, [contact the maintainer](#contact-the-maintainer).

## Device problems

| Problem | Possible cause | Solution |
|---|---|---|
| You push the main button, but the lights stay off. | CoughDetector is off, or the battery is empty. | Push and hold the main button for 5–6 seconds. If the lights stay off, [charge CoughDetector](before-a-recording.md#charge-coughdetector). If CoughDetector does not start after the charge, it is a [suspect device](care-and-maintenance.md#isolate-a-suspect-device). |
| CoughDetector does not operate. | The operation of CoughDetector is blocked. | Push and hold the main button for approximately 20 seconds, until CoughDetector starts again. |
| The status light flashes red after you start CoughDetector. | The clock is not set. | [Set the clock](../../devicetool/manual/set-the-clock.md). If you do not set the clock, CoughDetector can record, but the times are incorrect. |
| The status light is red while you hold the main button. | A USB cable is connected. When a cable is connected, you cannot use the main button. | Disconnect the USB cable. |
| The status light stays red. | CoughDetector has a malfunction. | Do not delete files. [Contact the maintainer](#contact-the-maintainer). |
| CoughDetector does not start after you push the update button. | CoughDetector waits for a firmware update. | Do the procedure in [The update button](overview.md#the-update-button). |

## Recording problems

| Problem | Possible cause | Solution |
|---|---|---|
| A recording does not start. | The battery charge is less than 15%, or the SD card is full. | [Charge CoughDetector](before-a-recording.md#charge-coughdetector), or [delete previous recordings from the card](after-a-recording.md#delete-the-recordings-from-the-card). |
| A recording stopped before you stopped it. | The battery charge was low, the card was full, or you disconnected a USB cable. | Look at the battery lights. To find the cause, look at the `session_stop` entry in `SESSION.LOG`. |
| After CoughDetector starts again, there is a new recording folder. | The previous recording stopped before it was completed. CoughDetector does not continue it. | Keep the two folders. If necessary, start a new recording. |

## Charge and computer problems

| Problem | Possible cause | Solution |
|---|---|---|
| CoughDetector does not charge. | The cable is defective, or the battery is too warm or too cold. | Try a different USB-C cable, at 10–30 °C. If CoughDetector does not charge, it is a [suspect device](care-and-maintenance.md#isolate-a-suspect-device). |
| The computer does not show CoughDetector. | A recording is in progress, or the cable has no data connection. | Stop the recording. Try a different cable. |
| All five battery lights are yellow. | CoughDetector does not know the battery level. | Charge CoughDetector fully. |

For problems with the DeviceTool programs, refer to [DeviceTool troubleshooting](../../devicetool/manual/troubleshooting.md).

## Contact the maintainer

Contact the maintainer on GitHub: [janusnaefus](https://github.com/janusnaefus).

> **Caution:** Do not send sound files or movement files. Keep these files, and send them only with a method that has the approval of your study.

Send this information:

- The device ID, for example `C_001`
- The firmware version, from the `boot` entry in `C_001_EVENTS.LOG`
- A description of the problem, and the time when it occurred
- The `C_001_EVENTS.LOG` file from the top folder of the card
- The `SESSION.LOG` file of the related recording.
