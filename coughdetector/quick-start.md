# CoughDetector Quick Start

This guide takes you through one recording, from charging to copying the data. The [User Manual](README.md) has the details.

> **Note:** A labelled picture will be added when the case design is final. Until then, see the parts table in [Overview](manual/overview.md).

You need: CoughDetector, the collar, the USB-C cable, the power adapter, and a Windows or Linux computer with [DeviceTool](../devicetool/quick-start.md).

Open only the USB-C cover. Only the maintainer opens the SD card cover.

> **Warning:** CoughDetector runs on lithium-ion cells. If it gets hot, smells, hisses, swells or smokes, follow the emergency card. [Battery safety](manual/care-and-maintenance.md#battery-safety) has the rules for handling it.

## 1. Charge the device

1. At the charging point, open the USB-C cover and connect the device to the power adapter from the kit.
2. Stay with it until all five battery lights are green.
3. Unplug the cable, close the USB-C cover, and write the charge on the charging sheet.

**Result:** The device is fully charged and turns off.

## 2. Set the clock

**Before you start:** Check that your computer's date and time are correct.

1. Connect the device to your computer with the USB-C cable.
2. In DeviceTool, open the `clock` folder and start the program:
   - Windows: open `detector-clock.exe`.
   - Linux: run `sh ./detector-clock.sh`.
3. Type `SET` and press Enter.
4. Wait for **PASS**, then press any key to close the program.
5. Unplug the cable and close the USB-C cover.

**Result:** The device clock is set to UTC.

## 3. Fit the collar

1. Check that the device is undamaged, cold and doesn't smell.
2. Attach CoughDetector to the collar.
3. Put the collar around the horse's neck, with the device over the trachea.
4. Check that the microphone opening on top is not covered.
5. Tighten the collar so the device can't move, without pressing.

**Result:** The device sits firmly over the trachea and doesn't rub.

## 4. Start a recording

1. Hold the button for 5–6 seconds to turn the device on.
2. Press the button once, release it, then press again within 5 seconds.

**Result:** The status light turns yellow, then pink. The device is recording. After 5 seconds the lights turn off; the recording continues.

## 5. Check that it records

1. Press the button once.

**Result:** The status light is pink. One press only shows the status.

## 6. Stop the recording

After the study, usually 72 hours:

1. Press the button once, release it, then press again within 5 seconds.

**Result:** The status light turns yellow, then green. The recording is closed.

## 7. Copy the data

1. Check the clock first: in the `clock` folder, run `detector-clock.exe --status` (Windows) or `sh ./detector-clock.sh --status` (Linux). Write down the **Clock difference**.
2. Connect the device to your computer and wait until the status light is blue.
3. Copy the whole recording folder, for example `C_001_20261218_213045_20261028_00`, to your computer.
4. Eject the device, unplug the cable and close the USB-C cover.
5. Charge the device for the next study.

**Result:** The recording is on your computer. To free the SD card, see [After a study](manual/after-a-study.md).

## What the lights mean

| Status light | Meaning |
|---|---|
| Green | Ready, on battery |
| Blue | Ready, USB cable connected |
| Yellow | Busy. Wait. |
| Pink | Recording |
| Short red flash after turning on | The clock is not set |
| Red, staying on | A fault. Contact the maintainer. |
| Off | The lights are asleep. Press once. |

The battery lights count up from the button: each is about 20% of a full charge. [Overview](manual/overview.md#the-button) has the full list.

## Common problems

| What you see | What to do |
|---|---|
| Nothing happens when you press the button. | Hold it for 5–6 seconds. If nothing happens, charge the device. |
| A recording doesn't start. | The battery is below 15%, or the card is full. Charge the device, or free the card. |
| The status light is red while you hold the button. | A USB cable is connected. Unplug it. |
| The computer doesn't show the device. | Stop the recording. Try another cable. |
| The device doesn't respond. | Hold the button for about 20 seconds, until it restarts. |

> **Caution:** Don't connect a USB cable during a recording. When you unplug it, the recording stops.

More problems and solutions: [Troubleshooting](manual/troubleshooting.md).

## Version and help

This guide matches DeviceTool 0.4.0 and the CoughDetector firmware in it (December 2026).

For help, contact the maintainer: [jonasprobst on GitHub](https://github.com/jonasprobst). Send the device ID, what happened, and the log files listed in [Get help](manual/troubleshooting.md#get-help).
