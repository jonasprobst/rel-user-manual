# CoughDetector Quick Start

This guide takes you through one recording, from charging to copying the data. The [User Manual](README.md) has the details.

![The parts of CoughDetector, seen from the top and from the front](images/CoughDetector-UI.png){width=100%}

[The device](manual/overview.md#the-device) says what each part is for.

You need: CoughDetector, the collar, the USB-C cable, the power adapter, and a Windows or Linux computer with [DeviceTool](../devicetool/quick-start.md).

Open only the USB-C cover. Only the maintainer takes out the SD card.

> **Warning:** CoughDetector runs on lithium-ion cells. If it gets hot, smells, hisses, swells or smokes, follow the emergency card. [Battery safety](manual/care-and-maintenance.md#battery-safety) has the rules for handling it.

## 1. Charge the device

1. At the charging point, open the USB-C cover and connect the device to the power adapter from the kit.
2. Stay with it until all five battery lights are green.
3. Unplug the cable, close the USB-C cover, and write the charge on the charging sheet.

**Result:** The device is fully charged.

## 2. Set the clock

Set the device clock with DeviceTool's clock program, as described in [Set the clock](../devicetool/manual/set-the-clock.md). Then unplug the cable and close the USB-C cover.

**Result:** The program shows **PASS**, and the device clock is set to UTC.

## 3. Fit the collar

1. Check that the device is undamaged and doesn't smell.
2. Attach CoughDetector to the collar.
3. Put the collar around the horse's neck, with the device over the trachea.
4. Check that the microphone opening on top is not covered.
5. Tighten the collar so the device can't move, without pressing.

**Result:** The device sits firmly over the trachea and doesn't rub.

## 4. Start a recording

1. Hold the main button for 5–6 seconds to turn the device on.
2. Press the main button once, release it, then press again within 5 seconds.

**Result:** The status light turns yellow, then pink. The device is recording. After 5 seconds the lights turn off; the recording continues.

> **Note:** To check later that it still records, press the main button once. A pink status light means it is recording. One press only shows the status.

## 5. Stop the recording

1. Press the main button once, release it, then press again within 5 seconds.

**Result:** The status light turns yellow, then green. The recording is closed.

## 6. Copy the data

1. Open the USB-C cover, connect the device to your computer, and wait until the status light is blue.
2. Check the clock without setting it, as described in [Set the clock](../devicetool/manual/set-the-clock.md#check-the-clock-without-setting-it). Write down the **Clock difference**.
3. Copy the whole recording folder, for example `C_001_20261218_213045_20261028_00`, to your computer, as described in [Copy the recordings](manual/after-a-recording.md#copy-the-recordings).
4. Eject the device, unplug the cable and close the USB-C cover.

**Result:** The recording is on your computer. To delete it from the card, see [Delete the recordings from the card](manual/after-a-recording.md#delete-the-recordings-from-the-card).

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

The battery lights count up from the main button: each is about 20% of a full charge. [Overview](manual/overview.md#the-main-button) has the full list.

## Common problems

| What you see | What to do |
|---|---|
| Nothing happens when you press the main button. | Hold it for 5–6 seconds. If nothing happens, charge the device. |
| A recording doesn't start. | The battery is below 15%, or the card is full. Charge the device, or delete old recordings from the card. |
| The status light is red while you hold the main button. | A USB cable is connected. Unplug it. |
| The computer doesn't show the device. | Stop the recording. Try another cable. |
| The device doesn't respond. | Hold the main button for about 20 seconds, until it restarts. |

> **Caution:** Don't connect a USB cable during a recording. When you unplug it, the recording stops.

More problems and solutions: [Troubleshooting](manual/troubleshooting.md).

## Version and help

This guide matches DeviceTool 0.4.0 and the CoughDetector firmware in it (December 2026).

For help, contact the maintainer: [janusnaefus on GitHub](https://github.com/janusnaefus). Send the device ID, what happened, and the log files listed in [Get help](manual/troubleshooting.md#get-help).
