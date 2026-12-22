# Convert magnetic data

CoughDetector saves its magnetic data in a compact format. The magnetic converter turns it into CSV files you can open in a spreadsheet. It never changes the original files.

## Convert a recording

**Before you start:** Copy the whole recording folder from the device to your computer. The converter needs the `G*.BIN` files and `GMETA00.JSN`.

1. Open the `magnetic-csv` folder of DeviceTool.
2. Start the converter:
   - Windows: open `detector-magnetic-csv.exe`, then select `GMETA00.JSN` in the copied recording folder. You can also drag the recording folder onto the program.
   - Linux: in a terminal, run `./detector-magnetic-csv-linux-x86_64 '<path to the recording folder>'`.
3. Wait for the message that shows where the CSV files are.

**Result:** The recording folder has a new folder, `magnetic_csv`, with one CSV file per hour of recording.

The converter never overwrites an existing `magnetic_csv` folder. To convert again, rename or move it first.

## Open the CSV files in a spreadsheet

1. In Excel or LibreOffice Calc, open the CSV file as a text file.
2. Choose **Comma** as the delimiter.
3. Set every column to **Text**.

**Result:** Each value is in its own cell, exactly as recorded.

Setting the columns to Text keeps the long numbers exact. Convert only the columns you need to numbers. The [CoughDetector Data & Log Reference](../../coughdetector/data-reference.md) explains each column.
