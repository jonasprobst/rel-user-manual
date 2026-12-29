# Writing rules

## Principles

1. **Write for the reader.** Start from what they want to do, not from how the device works.
2. **Less is more.** If the reader doesn't need it, leave it out.
3. **Use simple words.** Short sentences, everyday words, no jargon.
4. **Be practical.** Tell the reader what to do and what they will see.

## Readers

| Document | Reader | They want to |
|---|---|---|
| Quick Start | Study staff | Get a recording done, fast |
| User Manual | Study staff, technicians | Look up how to do one thing |
| Data & Log Reference | Data analysts | Understand and open the files |

## Rules

### Sentences

- Keep sentences under 25 words. Write "you", active voice, present tense.
- Write connected text, not a list of facts. Say why when it helps the reader do the right thing: "The lights go out after 5 seconds to save battery."

### Chapters and tasks

- Make fewer, longer chapters: one per stage of the work, such as recording. A chapter under about 150 words probably belongs in another one.
- Say each thing once in a document. Elsewhere, link to it.
- Give a task its own heading when readers will look it up. Start the heading with a verb: "Set the clock". A small action that belongs to a task is a sentence, not a task.
- Number steps when there are two or more and their order matters. At most 7. Start each step with a verb.
- Say what the reader sees when it shows the step worked. After numbered steps, write **Result:**. In a paragraph, say it in the sentence: "The status light turns pink."

### Warnings

- Put a warning before the step it applies to: `> **Warning:**` (injury, fire), `> **Caution:**` (data loss, damage) or `> **Note:**`.

### Both devices

- Each device manual is complete on its own and names its device: "CoughDetector", not "your device". DeviceTool chapters cover both devices, so there "the device" is right.
- When you change text that both device manuals have, change it in both, in the same PR.

### Facts and format

- Write facts only. If something isn't measured, write "To be measured".
- Use `code` for file names, commands and log fields. Use tables for lookups.
- Use relative links between files. Give every image alt text.
- Don't write "simply", "just" or "please".

## Terms

Use the words the reader sees and says: the label on the device or screen, otherwise the everyday word. Write capitals only for product names, labels printed in capitals and abbreviations (USB-C, SD, UTC, ID).

| Use | Not |
|---|---|
| CoughDetector, DustMonitor, DeviceTool | Coughy, Dusty, detector, Connect-Tool, clock tool |
| device (for both) | recorder, unit, board |
| main button | button (alone), ON button, control button |
| update button (inside the small hole next to USB-C) | BOOT button, BOOT hole, reset hole |
| status light, battery lights | status LED, battery LEDs, battery bar |
| SD card, or card ("microSD" only in specifications) | SD-card, sd card, memory card |
| device clock | UTC clock, RTC |
| device ID (for example `C_001`) | unit ID, serial, device name |
| recording (one start to stop, usually about 72 hours on a horse), recording folder | session, session folder, study (for one recording) |
| study (only the research project), study staff | |
| maintainer | developer, support team |

Until the firmware and DeviceTool messages change, write "update button (BOOT on screen)" the first time in a chapter.

Vale checks the clear-cut terms in `.vale/styles/Manual/Terms.yml`. When you add a term here, add it there too if it is always wrong.
