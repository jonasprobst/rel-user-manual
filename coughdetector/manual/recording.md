# Recording

Your study decides how long a recording runs. CoughDetector records until you stop it, or until the battery runs low or the SD card is full. The battery is designed to last up to about 72 hours on a full charge. This is not measured yet.

Before you fit CoughDetector, charge it and set its clock, as described in [Before a recording](before-a-recording.md).

## Fit the device on the horse

CoughDetector sits on its collar around the horse's neck, over the trachea. The collar comes with the device.

**Before you start:** Check that CoughDetector is undamaged, cold and doesn't smell, as described in [Check CoughDetector before and after wear](care-and-maintenance.md#check-coughdetector-before-and-after-wear).

1. Attach CoughDetector to the collar.
2. Put the collar around the horse's neck, with the device over the trachea.
3. Tighten the collar so the device can't slip, but doesn't press.
4. Check that nothing rubs on the horse's skin, and that the microphone opening on top is not covered.

**Result:** CoughDetector sits firmly over the trachea. It needs no further checks during the recording.

## Start a recording

If CoughDetector is off, hold the main button for 5–6 seconds, then release it. It is off after charging. The status light turns green.

If the status light flashes red briefly first, the device clock is not set. CoughDetector would still record, but with wrong dates and times. [Set the clock](../../devicetool/manual/set-the-clock.md) before you go on.

To start the recording:

1. Press the main button once. The lights turn on.
2. Press it again within 5 seconds.

**Result:** The status light turns yellow while CoughDetector prepares the recording, then pink. Pink means it is recording.

After 5 seconds, the lights go out to save battery. The recording carries on.

## During the recording

To see whether CoughDetector is still recording, press the main button once. A pink status light means it is. A single press only shows the status, and never stops a recording.

> **Caution:** Don't connect a USB cable during a recording. CoughDetector doesn't charge while it records. When you unplug the cable, the recording stops and CoughDetector turns off.

## Stop a recording

Stop the recording the same way you started it: press the main button once, then again within 5 seconds. If the lights are still on from an earlier press, one press is enough.

The status light turns yellow while CoughDetector closes the recording, then green. The recording is now complete.

When you take CoughDetector off the horse, check it, as described in [Check CoughDetector before and after wear](care-and-maintenance.md#check-coughdetector-before-and-after-wear). [After a recording](after-a-recording.md) explains how to copy the recording to your computer.

## When a recording stops by itself

| Why it stops | What CoughDetector does |
|---|---|
| The battery is at 10% or less. | Closes the recording and turns off. |
| The SD card is full. | Closes the recording. |
| A USB cable was unplugged. | Closes the recording and turns off. |

CoughDetector never restarts a recording by itself. To record again, charge it if needed and start a new recording, which goes into a new recording folder. A recording doesn't start when the battery is below 15%.

The `session_stop` entry in the recording's `SESSION.LOG` shows why a recording stopped. See [Logs](your-data.md#logs).
