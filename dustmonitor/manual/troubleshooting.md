# Troubleshooting

Find what you see in the left column. If nothing here helps, see [Getting help](maintenance.md#getting-help).

## The device

| What you see | Likely cause | What to do |
|---|---|---|
| The lights stay off when you press the button. | The device is off, or the battery is empty. | Hold the button for 5–6 seconds. If nothing happens, [charge the device](../../shared/charging.md). |
| The device doesn't respond. | The device is stuck. | Hold the button for about 20 seconds, until the device restarts. |
| The status light flashes red briefly after you turn the device on. | The clock is not set. | [Set the clock](../../devicetool/manual/set-the-clock.md). The device can still record, but its times are wrong. |
| The status light is red while you hold the button. | A USB cable is connected. The button doesn't work with USB. | Unplug the USB cable. |
| The status light stays red. | A fault. | Don't delete anything. Contact the maintainer, as described in [Getting help](maintenance.md#getting-help). |
| The device doesn't start after you pressed the update button by accident. | It is waiting for a firmware update. | Follow the steps in [Buttons and lights](../../shared/buttons-and-lights.md). |

## Recording

| What you see | Likely cause | What to do |
|---|---|---|
| A recording doesn't start. | The battery is below 15%, or the SD card is full. | [Charge the device](../../shared/charging.md), or ask the maintainer to clear the card. |
| A recording stopped early. | The battery ran low, the card was full, or a USB cable was unplugged. | Check the battery lights. `session_stop` in `SESSION.LOG` shows why it stopped. |
| After a restart, a new recording folder appears. | The previous recording was interrupted. The device never continues it. | Keep both folders. Start a new recording if needed. |
| You can't delete files on the card. | DustMonitor doesn't allow deleting over USB yet. | Ask the maintainer to clear the card. |

## Charging and computer

| What you see | Likely cause | What to do |
|---|---|---|
| The device doesn't charge. | The cable or power adapter doesn't work, or the battery is too warm or too cold. | Try another cable or power adapter, at room temperature. |
| The device doesn't charge or appear on the computer when connected to a docking station's charging port. | Some docking station ports don't work with DustMonitor. | Use a normal USB port on the computer, or the power adapter. |
| The computer doesn't show the device. | The device is recording, or the cable only charges. | Stop the recording. Try another cable. |
| All five battery lights are yellow. | The device doesn't know the charge level. | Charge the device fully. |
