# Troubleshooting

Find what you see in the left column. If nothing here helps, contact the maintainer: [jonasprobst on GitHub](https://github.com/jonasprobst).

## All programs

| What you see | Likely cause | What to do |
|---|---|---|
| **Windows protected your PC** | The program is not signed yet. | Click **More info**, then **Run anyway**. See [Install](install.md). |
| "Copy the complete package to a local directory first" | The program runs from the device or from the ZIP file. | Extract the whole ZIP file to a folder on your computer and run it from there. See [Install](install.md). |
| The program can't access the device (Linux). | Your user has no access to USB serial devices. | Ask your administrator for access. Don't use `sudo`. |
| The program doesn't start on a Mac. | DeviceTool doesn't support macOS yet. | Use a Windows or Linux computer. |

## Clock

| What you see | Likely cause | What to do |
|---|---|---|
| "Device selection failed" | More than one device is connected. | Connect only one device, or choose it from the list. |
| **FAIL** after `--status` | The clock is more than 3 seconds off, or not set. | Write down the clock difference, then [set the clock](set-the-clock.md). |
| **FAIL** after `SET` | The clock was not confirmed. | Read the message, then try again once. If it fails again, contact the maintainer. |

## Magnetic converter

| What you see | Likely cause | What to do |
|---|---|---|
| The converter doesn't start a new export. | A `magnetic_csv` folder already exists. | Rename or move the old `magnetic_csv` folder, then convert again. |
| The converter reports missing files. | `GMETA00.JSN` or `G*.BIN` files were not copied. | Copy the whole recording folder again. |

## Firmware updater

| What you see | Likely cause | What to do |
|---|---|---|
| The updater refuses the device. | The package is for a different device. | Use the folder with your device's ID. |
| The updater doesn't find the device. | The update button was not pressed, or Windows needs a USB driver. | Press the update button once, then start again. For the driver, see [Update the firmware](update-firmware.md). |
| The update stopped before **PASS**. | The update was interrupted. | Keep the cable connected and follow [If an update was interrupted](update-firmware.md#if-an-update-was-interrupted). |
