# Update the firmware

The maintainer tells you when a device needs new firmware. Your recordings and the clock setting stay on the device during an update.

Each firmware package is made for one device. The `firmware` folder of DeviceTool has one folder per device, named after its device ID, for example `C_001` or `D_001`.

## Update a device

**Before you start:**

- Stop any recording, and close the device's window in your file browser.
- Find the folder with your device's ID in DeviceTool's `firmware` folder.
- Have a pin ready for the update button (BOOT on screen).

1. Connect the device to your computer with the USB-C cable.
2. Open the USB-C cover. Press the update button once with the pin, then release it.
3. In your device's firmware folder, start the updater:
   - Windows: open `detector-update.exe`.
   - Linux: run `sh ./detector-update.sh`.
4. Check that the device shown is yours, then press Enter.
5. Wait for **PASS**. Keep the USB cable connected until then.

**Result:** The device restarts with the new firmware.

> **Caution:** Don't unplug the USB cable during an update.

## If an update was interrupted

1. Keep the USB cable connected.
2. Press the update button once with the pin.
3. Start the same updater again.

**Result:** The update finishes with **PASS**.

The updater keeps a record of each update in the folder `update-evidence`, next to the program. Keep this folder if you need help.

## First update on Windows

Windows may need a USB driver the first time you update a device. The updater tells you when. Ask the maintainer or your administrator to install it once.
