# Recording

Your study gives the necessary recording time. CoughDetector records until one of these conditions occurs:

- You stop the recording
- The battery charge is low
- The SD card is full.

With a fully charged battery, the design value for the recording time is a maximum of approximately 72 hours. There is no measured value at this time.

Before you put CoughDetector on the horse, charge it and set its clock. Refer to [Before a recording](before-a-recording.md).

## Put CoughDetector on the horse

The collar holds CoughDetector on the neck of the horse, on the trachea. The collar is supplied with CoughDetector.

**Before you start:** Make sure that CoughDetector is cold and has no damage, and that you do not smell something unusual. Refer to [Examine CoughDetector before and after a recording](care-and-maintenance.md#examine-coughdetector-before-and-after-a-recording).

1. Attach CoughDetector to the collar.
2. Put the collar around the neck of the horse, with CoughDetector on the trachea.
3. Tighten the collar until CoughDetector cannot move. The collar must not push against the neck.
4. Make sure that no part rubs on the skin of the horse.
5. Make sure that the microphone opening on the top is not blocked.

**Result:** CoughDetector stays in position on the trachea. More checks during the recording are not necessary.

## Start a recording

After a charge, CoughDetector is off. If CoughDetector is off, push and hold the main button for 5–6 seconds. Then, release it. The status light becomes green.

If the status light flashes red first, the device clock is not set. CoughDetector can record, but the dates and times will be incorrect. Before you continue, [set the clock](../../devicetool/manual/set-the-clock.md).

To start the recording:

1. Push the main button one time and release it. The lights come on.
2. In less than 5 seconds, push the main button again.

**Result:** The status light is yellow while CoughDetector prepares the recording. Then, it becomes pink. The pink light shows that the recording is in progress.

After 5 seconds, the lights go off to decrease the power consumption. The recording continues.

## During the recording

> **Caution:** Do not connect a USB cable during a recording. CoughDetector does not charge during a recording. When you disconnect the cable, the recording and CoughDetector stop.

To see if the recording is in progress, push the main button one time. If the status light is pink, the recording is in progress. When you push the main button only one time, the recording does not stop.

## Stop a recording

Before you start, look at the lights. If they are on, do only step 2.

1. Push the main button one time and release it. The lights come on.
2. In less than 5 seconds, push the main button again.

**Result:** The status light is yellow while CoughDetector closes the recording. Then, it becomes green. The recording is completed.

After you remove CoughDetector from the horse, examine it. Refer to [Examine CoughDetector before and after a recording](care-and-maintenance.md#examine-coughdetector-before-and-after-a-recording). To copy the recording to your computer, refer to [After a recording](after-a-recording.md).

## When a recording stops automatically

| Cause | Result |
|---|---|
| The battery charge is 10% or less. | CoughDetector closes the recording and stops. |
| The SD card is full. | CoughDetector closes the recording. |
| You disconnected a USB cable. | CoughDetector closes the recording and stops. |

CoughDetector does not start a recording again automatically. To record again, start a new recording. If the battery charge is less than 15%, a recording does not start, and you must charge CoughDetector first. CoughDetector makes a new recording folder for the new recording.

The `session_stop` entry in the `SESSION.LOG` file of the recording shows the cause. Refer to [Logs](your-data.md#logs).
