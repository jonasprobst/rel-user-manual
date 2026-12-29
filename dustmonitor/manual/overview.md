# Overview

DustMonitor measures the air the horse breathes: airborne dust, temperature and humidity. It is fixed to the left side of the halter. Study staff put on the halter, start and stop the recordings, and copy the data. A typical recording runs for 72 hours.

DustMonitor works on its own. In the current study, it is used together with a CoughDetector on the same horse.

## What's in the box

- DustMonitor, fixed to a halter, with an SD card inside
- USB-C cable
- USB power adapter

## The device

![The parts of DustMonitor, seen from the top and from the front](../images/DustMonitor-UI.png){width=100%}

| Part | Where | What it is for |
|---|---|---|
| Main button | Top | Turns DustMonitor on and off, and starts and stops recordings |
| Status light | Top, on one side of the main button | Shows what DustMonitor is doing |
| Battery lights | Top, on the other side of the main button | Show the battery level |
| Air inlet | Round opening on the short end | Takes in air. It faces the horse's nostril. Keep it free. |
| Air outlet | Round opening on the long side | Lets the air out. Keep it free. |
| Device ID | Front | Names the device, for example `D_001`. Every file name on the card starts with it. |
| USB-C cover | Front | Covers the USB-C port and the update button |
| SD card | Front | Holds the recordings. Only the maintainer takes it out. |

You open the USB-C cover to charge DustMonitor, set its clock and copy data. Only the maintainer takes out the SD card.

## The main button

The main button does everything:

| To | Do this |
|---|---|
| Turn DustMonitor on | Hold the main button for 5–6 seconds, then release it. |
| See the status and battery level | Press the main button once. The lights stay on for 5 seconds. |
| Start or stop a recording | Press once, then again within 5 seconds. If the lights are already on, one press is enough. |
| Turn DustMonitor off | Hold the main button for at least 1 second, then release it. A running recording is closed first. |
| Restart it when it doesn't respond | Hold the main button for about 20 seconds, until it restarts. Then release it. |

On battery, the lights go out after 5 seconds to save power. Whatever DustMonitor is doing carries on.

With a USB cable connected, the lights stay on, but the main button doesn't work. The status light turns red while you hold it. Unplug the cable first.

## The status light

| Status light | Meaning |
|---|---|
| Green | Ready, on battery. |
| Blue | Ready, with a USB cable connected. |
| Yellow | Busy: starting, preparing or closing a recording, or opening the files to a computer. Wait until it changes. |
| Pink | Recording. |
| Short red flash after you turn it on | The device clock is not set. DustMonitor still records, but with wrong dates and times. [Set the clock](../../devicetool/manual/set-the-clock.md) before you start a recording. |
| Red while you hold the main button | A USB cable is connected, so the main button does nothing. |
| Red, staying on | A fault. Keep the recording folder and the `D_001_EVENTS.LOG` file, and [get help](troubleshooting.md#get-help). |
| Off | The lights are asleep. Press the main button once. |

## The battery lights

Press the main button once to see the battery level. The five battery lights count up from the main button, and each stands for about 20% of a full charge. All five green means fully charged.

All five yellow means DustMonitor doesn't know its charge level. Charge it fully to fix this.

While DustMonitor charges, the battery lights show the progress instead. [Charge DustMonitor](before-a-recording.md#charge-dustmonitor) explains what you see.

## The update button

The update button (BOOT on screen) is in the small hole next to the USB-C port, under the USB-C cover. You press it with a pin, and only to [update the firmware](../../devicetool/manual/update-firmware.md).

If you press it by accident, DustMonitor waits for a firmware update and doesn't respond. To get it back:

1. Unplug the USB cable, and make sure the pin is out of the hole.
2. Hold the main button for about 20 seconds, until DustMonitor restarts. Then release it.
3. Wait until the status light is green before you connect a USB cable again.

**Result:** DustMonitor works normally again. If it still doesn't respond, [get help](troubleshooting.md#get-help).
