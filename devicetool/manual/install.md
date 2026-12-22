# Install

DeviceTool needs no installation. You download a ZIP file and extract it.

## Download and extract DeviceTool

1. Download [DeviceTool version 0.4.0](https://github.com/janusnaefus/CoughDetectorClockTools/releases/download/tools-v0.4.0/detector-tools-20261219.zip).
2. Extract the whole ZIP file into a folder on your computer, for example `Documents\DeviceTool`.
3. Open the folder.

**Result:** You see the folders `clock`, `magnetic-csv`, `firmware` and `manuals`.

> **Note:** Always run the programs from the folder on your computer, never from the device or straight from the ZIP file.

## Windows: allow the program to run

The programs are not signed yet, so Windows may warn you the first time you open one.

1. When **Windows protected your PC** appears, click **More info**.
2. Check that the program name is the one you opened, for example `detector-clock.exe`.
3. Click **Run anyway**.

**Result:** The program opens. Windows doesn't ask again for this program.

## Linux: run the programs from a terminal

1. Open a terminal in the program's folder, for example `clock`.
2. Run the program with `sh`, for example `sh ./detector-clock.sh`.

If the program can't access the device, ask your administrator to give your user access to USB serial devices. The programs never need `sudo`.

## macOS

DeviceTool doesn't run on macOS yet. Use a Windows or Linux computer.
