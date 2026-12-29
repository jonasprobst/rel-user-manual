# Overview

CoughDetector records sound and movement to detect coughing in horses. A collar holds it on the neck of the horse, on the trachea. Study staff put CoughDetector on the horse, start and stop the recordings, and copy the data. With a fully charged battery, the design value for the recording time is a maximum of approximately 72 hours.

## Contents of the box

- CoughDetector, with an SD card in it
- Collar (elastic strap)
- USB-C cable
- USB power adapter

## The device

![CoughDetector, seen from the top and from the front](../images/CoughDetector-UI.png){width=100%}

| Part | Location | Function |
|---|---|---|
| Main button | Top | Starts and stops CoughDetector. Starts and stops recordings. |
| Status light | Top, on one side of the main button | Shows the status of CoughDetector |
| Battery lights | Top, on the opposite side of the main button | Show the battery level |
| Microphone opening | Middle of the top | Lets the microphone record the sound around the horse. Make sure that it is not blocked. |
| Device ID | Front | Identifies the device, for example `C_001`. The names of the recording folders and of the files in the top folder of the card start with it. |
| USB-C cover | Front | Closes the opening for the USB-C port and the update button |
| SD card | Front | Contains the recordings. Only the maintainer removes it. |

Open the USB-C cover to charge CoughDetector, to set its clock, and to copy data. Only the maintainer removes the SD card.

## The main button

Use the main button to operate CoughDetector:

| Task | Procedure |
|---|---|
| Start CoughDetector | Push and hold the main button for 5–6 seconds. Then, release it. |
| See the status and the battery level | Push the main button one time. The lights stay on for 5 seconds. |
| Start or stop a recording | Push the main button one time. In less than 5 seconds, push it again. If the lights are on before you start, push the main button only one time. |
| Stop CoughDetector | Push and hold the main button for 5–6 seconds. Then, release it. If a recording is in progress, CoughDetector closes it first. |
| Start CoughDetector again when it does not operate | Push and hold the main button for approximately 20 seconds, until CoughDetector starts again. Then, release it. |

With battery power, the lights go off after 5 seconds to decrease the power consumption. CoughDetector continues its task.

When a USB cable is connected, the lights stay on, but you cannot use the main button. The status light becomes red while you hold the main button. Before you use the main button, disconnect the cable.

## The status light

| Status light | Condition |
|---|---|
| Green | CoughDetector is on, with battery power. You can start a recording. |
| Blue | CoughDetector is on, and a USB cable is connected. |
| Yellow | A task is in progress. CoughDetector starts, prepares or closes a recording, or opens the files to a computer. Wait until the color changes. |
| Pink | A recording is in progress. |
| Red flash after you start CoughDetector | The device clock is not set. CoughDetector can record, but the dates and times will be incorrect. Before you start a recording, [set the clock](../../devicetool/manual/set-the-clock.md). |
| Red while you hold the main button | A USB cable is connected. You cannot use the main button. |
| Red, stays on | CoughDetector has a malfunction. Keep the recording folder and the `C_001_EVENTS.LOG` file. Then, [contact the maintainer](troubleshooting.md#contact-the-maintainer). |
| Off | The lights went off after 5 seconds. Push the main button one time. |

## The battery lights

To see the battery level, push the main button one time. There are five battery lights, and the first light is the light nearest to the main button. Each light shows approximately 20% of a full charge. If all five lights are green, the battery is fully charged.

If all five lights are yellow, CoughDetector does not know the battery level. To correct this, charge CoughDetector fully.

While CoughDetector charges, the battery lights show a different indication. Refer to [Charge CoughDetector](before-a-recording.md#charge-coughdetector).

## The update button

The update button is in the small hole adjacent to the USB-C port, behind the USB-C cover. Use this button only to [update the firmware](../../devicetool/manual/update-firmware.md). To push it, use a pin.

If you push the update button and do not want an update, CoughDetector waits for a firmware update and does not operate. To start CoughDetector again:

1. Disconnect the USB cable.
2. Make sure that the pin is not in the hole.
3. Push and hold the main button for approximately 20 seconds, until CoughDetector starts again. Then, release it.
4. Before you connect a USB cable again, wait until the status light is green.

**Result:** CoughDetector operates correctly again. If it does not operate, [contact the maintainer](troubleshooting.md#contact-the-maintainer).
