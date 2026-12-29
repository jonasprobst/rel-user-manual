# Recording

Your study decides how long a recording runs. DustMonitor records until you stop it, or until the battery runs low or the SD card is full. The battery is designed to last up to about 72 hours on a full charge. This is not measured yet.

Before you put on the halter, charge DustMonitor and set its clock, as described in [Before a recording](before-a-recording.md).

## Put the halter on the horse

DustMonitor is fixed to the left side of the halter. Its air inlet, the round opening on the short end, takes in the air the horse breathes.

**Before you start:** Check that DustMonitor is undamaged, cold and doesn't smell, as described in [Check DustMonitor before and after wear](care-and-maintenance.md#check-dustmonitor-before-and-after-wear).

1. Put the halter on the horse.
2. Check that the air inlet faces the horse's nostril.
3. Check that the air inlet and the air outlet on the long side are free.

**Result:** DustMonitor sits on the left side of the halter, with its inlet towards the nostril. It needs no further checks during the recording.

## Start a recording

If DustMonitor is off, hold the main button for 5–6 seconds, then release it. It is off after charging. The status light turns green.

If the status light flashes red briefly first, the device clock is not set. DustMonitor would still record, but with wrong dates and times. [Set the clock](../../devicetool/manual/set-the-clock.md) before you go on.

To start the recording:

1. Press the main button once. The lights turn on.
2. Press it again within 5 seconds.

**Result:** The status light turns yellow while DustMonitor prepares the recording, then pink, and DustMonitor beeps once. Pink means it is recording.

After 5 seconds, the lights go out to save battery. The recording carries on.

## During the recording

To see whether DustMonitor is still recording, press the main button once. A pink status light means it is. A single press only shows the status, and never stops a recording.

DustMonitor beeps once an hour while it records. Stable staff and horse owners may want to know.

> **Caution:** Don't connect a USB cable during a recording. DustMonitor doesn't charge while it records. When you unplug the cable, the recording stops and DustMonitor turns off.

## Stop a recording

Stop the recording the same way you started it: press the main button once, then again within 5 seconds. If the lights are still on from an earlier press, one press is enough.

The status light turns yellow while DustMonitor closes the recording, then green. The recording is now complete.

When you take the halter off the horse, check DustMonitor, as described in [Check DustMonitor before and after wear](care-and-maintenance.md#check-dustmonitor-before-and-after-wear). [After a recording](after-a-recording.md) explains how to copy the recording to your computer.

## When a recording stops by itself

| Why it stops | What DustMonitor does |
|---|---|
| The battery is at 10% or less. | Closes the recording and turns off. |
| The SD card is full. | Closes the recording. |
| A USB cable was unplugged. | Closes the recording and turns off. |

DustMonitor never restarts a recording by itself. To record again, charge it if needed and start a new recording, which goes into a new recording folder. A recording doesn't start when the battery is below 15%.

The `session_stop` entry in the recording's `SESSION.LOG` shows why a recording stopped. See [Logs](your-data.md#logs).
