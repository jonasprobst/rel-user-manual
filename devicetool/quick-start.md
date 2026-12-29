# DeviceTool Quick Start

DeviceTool is a set of computer programs for CoughDetector and DustMonitor. This guide gets it running on your computer. The [User Manual](README.md) has the details.

You need: a Windows (64-bit) or Linux (x86-64) computer. DeviceTool doesn't run on macOS yet.

## 1. Download and extract DeviceTool

1. Download [DeviceTool version 0.4.0](https://github.com/janusnaefus/CoughDetectorClockTools/releases/download/tools-v0.4.0/detector-tools-20261219.zip).
2. Extract the whole ZIP file into a folder on your computer, for example `Documents\DeviceTool`.

**Result:** The folder holds `clock`, `magnetic-csv`, `firmware` and `manuals`.

Always run the programs from this folder, never from the ZIP file or the device.

## 2. Start a program for the first time

1. Open the program's folder, for example `clock`.
2. Start the program:
   - Windows: open `detector-clock.exe`.
   - Linux: run `sh ./detector-clock.sh` in a terminal.
3. Windows only: if **Windows protected your PC** appears, click **More info**, check the program name, then click **Run anyway**.

**Result:** The program opens. Windows doesn't warn you again for this program.

On Linux, if the program can't access the device, ask your administrator for access to USB serial devices. Never use `sudo`.

## What each program does

| Folder | Use it to | See |
|---|---|---|
| `clock` | Set the device clock before a recording, and check it after | [Set the clock](manual/set-the-clock.md) |
| `magnetic-csv` | Convert CoughDetector magnetic data to CSV | [Convert magnetic data](manual/convert-magnetic-data.md) |
| `firmware` | Install new firmware, when the maintainer asks you to | [Update the firmware](manual/update-firmware.md) |

## Version and help

This guide matches DeviceTool 0.4.0 (19 December 2026).

For help, see [Troubleshooting](manual/troubleshooting.md), or contact the maintainer: [janusnaefus on GitHub](https://github.com/janusnaefus).
