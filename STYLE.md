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

- Keep sentences under 25 words. Write "you", active voice, present tense.
- Give each task its own heading that starts with a verb: "Set the clock".
- Number the steps, at most 7. Start each step with a verb.
- End a task with **Result:** and what the reader sees.
- Put a warning before the step it applies to: `> **Warning:**` (injury, fire), `> **Caution:**` (data loss, damage) or `> **Note:**`.
- Write facts only. If something isn't measured, write "To be measured".
- Use `code` for file names, commands and log fields. Use tables for lookups.
- Use relative links between files. Give every image alt text.
- Don't write "simply", "just" or "please".

## Terms

| Use | Not |
|---|---|
| CoughDetector, DustMonitor, Connect-Tool | Coughy, Dusty, detector, clock tool |
| device (for both) | recorder, unit, board |
| button | ON button, main button |
| BOOT hole | BOOT button, reset hole |
| status LED, battery LEDs | lights, battery bar |
| microSD card, or card | SD-card, memory card |
| recording, recording folder | session, session folder |
| unit ID (for example `C_001`) | serial, device name |
| maintainer | developer, support team |

Vale checks the clear-cut terms in `.vale/styles/Manual/Terms.yml`. When you add a term here, add it there too if it is always wrong.
