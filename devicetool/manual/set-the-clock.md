# Set the clock

Set the device clock before every recording. Check it after every recording. The same program works for CoughDetector and DustMonitor.

Connecting the device to a computer doesn't set its clock. You need DeviceTool's clock program.

## Set the clock

**Before you start:**

- Check that your computer's date and time are correct.
- Stop any recording, and close the device's window in your file browser.

1. Open the device's USB-C cover, and connect it to your computer.
2. Wait until the status light is blue.
3. Open the `clock` folder and start the program:
   - Windows: open `detector-clock.exe`.
   - Linux: run `sh ./detector-clock.sh`.
4. If two devices are connected, choose one from the list. Check its name on the **Selected** line.
5. Type `SET` and press Enter.
6. Wait for **PASS** and the clock difference.
7. Press any key to close the program.

**Result:** The device clock is set to UTC. The device shows its files on the computer again.

## Check the clock without setting it

Do this after a recording, before you set the clock again. The clock difference tells analysts how far the clock drifted.

1. Open the device's USB-C cover, and connect it to your computer.
2. Wait until the status light is blue.
3. Open a command window in the `clock` folder:
   - Windows: click the folder's address bar, type `cmd` and press Enter.
   - Linux: open a terminal in the folder.
4. Type the command and press Enter:
   - Windows: `detector-clock.exe --status`
   - Linux: `sh ./detector-clock.sh --status`
5. Write down the line **Clock difference**, with the device ID and the date.

**Result:** The program shows the clock difference in seconds. **PASS** means the difference is 3 seconds or less. **FAIL** means it is larger, or the clock is not set.

The clock difference is the difference at the moment of the check, not the drift per day.

If something goes wrong, see [Troubleshooting](troubleshooting.md).
