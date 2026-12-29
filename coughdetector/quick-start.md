# CoughDetector Quick Start

This guide gives the steps for one recording, from the battery charge to the copy of the data. For more information, refer to the [User Manual](README.md).

![The parts of CoughDetector, seen from the top and from the front](images/CoughDetector-UI.png){width=100%}

For the function of each part, refer to [The device](manual/overview.md#the-device).

You must have CoughDetector, the collar, the USB-C cable, and the power adapter. You must also have a Windows or Linux computer with [DeviceTool](../devicetool/quick-start.md).

Open only the USB-C cover. Only the maintainer removes the SD card.

> **Warning:** Obey the instructions on the emergency card immediately if CoughDetector becomes hot, expands, or releases smoke. Also obey them if you hear a hiss or smell something unusual. The lithium-ion cells can cause a fire and poisonous smoke. Before you use CoughDetector, read [Battery safety](manual/care-and-maintenance.md#battery-safety).

## 1. Charge CoughDetector

1. At the charging point, open the USB-C cover.
2. Connect CoughDetector to the power adapter from the kit.
3. Stay with CoughDetector until all five battery lights are green.
4. Disconnect the cable.
5. Close the USB-C cover.
6. Record the charge on the charging sheet.

**Result:** CoughDetector is fully charged.

## 2. Set the clock

1. Set the device clock with the clock program of DeviceTool. Refer to [Set the clock](../devicetool/manual/set-the-clock.md).
2. Disconnect the cable.
3. Close the USB-C cover.

**Result:** The program shows **PASS**. The device clock is set to UTC.

## 3. Put CoughDetector on the horse

1. Make sure that CoughDetector has no damage and that you do not smell something unusual.
2. Attach CoughDetector to the collar.
3. Put the collar around the neck of the horse, with CoughDetector on the trachea.
4. Make sure that the microphone opening on the top is not blocked.
5. Tighten the collar until CoughDetector cannot move. The collar must not push against the neck.

**Result:** CoughDetector stays in position on the trachea and does not rub.

## 4. Start a recording

1. To start CoughDetector, push and hold the main button for 5–6 seconds.
2. Push the main button one time and release it.
3. In less than 5 seconds, push the main button again.

**Result:** The status light becomes yellow, and then pink. The recording is in progress. After 5 seconds, the lights go off, but the recording continues.

> **Note:** During a recording, you can push the main button one time to see the status. A pink status light shows that the recording is in progress. The recording does not stop.

> **Caution:** Do not connect a USB cable during a recording. When you disconnect the cable, the recording stops.

## 5. Stop the recording

1. Push the main button one time and release it.
2. In less than 5 seconds, push the main button again.

**Result:** The status light becomes yellow, and then green. The recording is completed.

## 6. Copy the data

1. Open the USB-C cover and connect CoughDetector to your computer.
2. Wait until the status light is blue.
3. Do a check of the clock, but do not set it. Refer to [Check the clock](../devicetool/manual/set-the-clock.md#check-the-clock-without-setting-it).
4. Record the **Clock difference**.
5. Copy the full recording folder, for example `C_001_20261218_213045_20261028_00`, to your computer. Refer to [Copy the recordings](manual/after-a-recording.md#copy-the-recordings).
6. Eject CoughDetector on your computer.
7. Disconnect the cable and close the USB-C cover.

**Result:** The recording is on your computer. To delete it from the card, refer to [Delete the recordings from the card](manual/after-a-recording.md#delete-the-recordings-from-the-card).

## The lights

| Status light | Condition |
|---|---|
| Green | On, with battery power. You can start a recording. |
| Blue | On, with a USB cable connected |
| Yellow | A task is in progress. Wait. |
| Pink | A recording is in progress. |
| Red flash after you start CoughDetector | The clock is not set. |
| Red, stays on | Malfunction. Contact the maintainer. |
| Off | The lights went off after 5 seconds. Push the main button one time. |

The first battery light is the light nearest to the main button. Each light shows approximately 20% of a full charge. For the full list, refer to [Overview](manual/overview.md#the-main-button).

## Problems and solutions

| Problem | Solution |
|---|---|
| You push the main button, but the lights stay off. | Push and hold the main button for 5–6 seconds. If the lights stay off, charge CoughDetector. |
| A recording does not start. | The battery charge is less than 15%, or the card is full. Charge CoughDetector, or delete previous recordings from the card. |
| The status light is red while you hold the main button. | A USB cable is connected. Disconnect it. |
| The computer does not show CoughDetector. | Stop the recording. Try a different cable. |
| CoughDetector does not operate. | Push and hold the main button for approximately 20 seconds, until CoughDetector starts again. |

For more problems and solutions, refer to [Troubleshooting](manual/troubleshooting.md).

## Version and support

This guide is applicable to DeviceTool 0.4.0 and the CoughDetector firmware in it (December 2026).

For support, contact the maintainer: [janusnaefus on GitHub](https://github.com/janusnaefus). Send the device ID, a description of the problem, and the log files. For the list of log files, refer to [Contact the maintainer](manual/troubleshooting.md#contact-the-maintainer).
