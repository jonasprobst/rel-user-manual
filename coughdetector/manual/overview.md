# Overview

CoughDetector records sound and movement to detect coughing in horses. It sits on a collar around the horse's neck, over the trachea. Study staff fit it, start and stop the recordings, and copy the data. A typical recording runs for 72 hours.

CoughDetector works on its own. In the current study, it is used together with a DustMonitor on the same horse.

## What's in the box

- CoughDetector, with an SD card inside
- Collar (elastic strap)
- USB-C cable
- USB power adapter

## The device

![The parts of CoughDetector, seen from the top and from the front](../images/CoughDetector-UI.png){width=100%}

| Part | Where | What it is for |
|---|---|---|
| Main button | Top | Turns CoughDetector on and off, and starts and stops recordings |
| Status light | Top, on one side of the main button | Shows what CoughDetector is doing |
| Battery lights | Top, on the other side of the main button | Show the battery level |
| Microphone opening | Middle of the top | Records the sound around the horse. Keep it free. |
| Device ID | Front | Names the device, for example `C_001`. Every file name on the card starts with it. |
| USB-C cover | Front | Covers the USB-C port and the update button |
| SD card | Front | Holds the recordings. Only the maintainer takes it out. |

You open the USB-C cover to charge CoughDetector, set its clock and copy data. Only the maintainer takes out the SD card.

## The main button

The main button does everything:

| To | Do this |
|---|---|
| Turn CoughDetector on | Hold the main button for 5–6 seconds, then release it. |
| See the status and battery level | Press the main button once. The lights stay on for 5 seconds. |
| Start or stop a recording | Press once, then again within 5 seconds. If the lights are already on, one press is enough. |
| Turn CoughDetector off | Hold the main button for at least 1 second, then release it. A running recording is closed first. |
| Restart it when it doesn't respond | Hold the main button for about 20 seconds, until it restarts. Then release it. |

On battery, the lights go out after 5 seconds to save power. Whatever CoughDetector is doing carries on.

With a USB cable connected, the lights stay on, but the main button doesn't work. The status light turns red while you hold it. Unplug the cable first.

## The status light

| Status light | Meaning |
|---|---|
| Green | Ready, on battery. |
| Blue | Ready, with a USB cable connected. |
| Yellow | Busy: starting, preparing or closing a recording, or opening the files to a computer. Wait until it changes. |
| Pink | Recording. |
| Short red flash after you turn it on | The device clock is not set. CoughDetector still records, but with wrong dates and times. [Set the clock](../../devicetool/manual/set-the-clock.md) before you start a recording. |
| Red while you hold the main button | A USB cable is connected, so the main button does nothing. |
| Red, staying on | A fault. Keep the recording folder and the `C_001_EVENTS.LOG` file, and [get help](troubleshooting.md#get-help). |
| Off | The lights are asleep. Press the main button once. |

## The battery lights

Press the main button once to see the battery level. The five battery lights count up from the main button, and each stands for about 20% of a full charge. All five green means fully charged.

All five yellow means CoughDetector doesn't know its charge level. Charge it fully to fix this.

While CoughDetector charges, the battery lights show the progress instead. [Charge CoughDetector](before-a-recording.md#charge-coughdetector) explains what you see.

## The update button

The update button (BOOT on screen) is in the small hole next to the USB-C port, under the USB-C cover. You press it with a pin, and only to [update the firmware](../../devicetool/manual/update-firmware.md).

If you press it by accident, CoughDetector waits for a firmware update and doesn't respond. To get it back:

1. Unplug the USB cable, and make sure the pin is out of the hole.
2. Hold the main button for about 20 seconds, until CoughDetector restarts. Then release it.
3. Wait until the status light is green before you connect a USB cable again.

**Result:** CoughDetector works normally again. If it still doesn't respond, [get help](troubleshooting.md#get-help).
