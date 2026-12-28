# AGENTS.md

User documentation for CoughDetector, DustMonitor and DeviceTool. Plain Markdown. CI builds the PDFs and the website.

Read [STYLE.md](STYLE.md) before you write.

## Layout

- `coughdetector/`, `dustmonitor/`, `devicetool/`: `quick-start.md`, `manual/`, `data-reference.md` (devices only), `images/`.
- Each folder's `README.md` lists the manual chapters in order. That list is the PDF order. Update it when you add, remove or rename a chapter.
- `templates/`: start new tasks, troubleshooting rows and log events here.

## Rules

- Each device manual is complete on its own. Text both device manuals have is written in each, and changed in both in the same PR.
- Tool steps are written once, in `devicetool/`. Device manuals list those chapters, and Quick Starts link to them instead of repeating their steps, because DeviceTool may change.
- Take facts from the current firmware and DeviceTool source. Don't guess. If unsure, ask in the PR.
- Engineering detail (byte layouts, registers, test results) stays in the firmware repos.
- The site is public: no full device UIDs, personal contacts or study details.
- A change users can see in the firmware or DeviceTool updates these docs in the same release.

## Check your work

```sh
python3 .github/scripts/check_quick_start.py   # Quick Starts: at most 900 words
python3 .github/scripts/build.py               # PDFs and website in build/ (needs pandoc and XeLaTeX)
```

CI also runs Vale and a link check on every PR.

## Pull requests

- Work on a branch and open a PR. Never push to `main`.
- Say in the PR if you changed a Quick Start or a safety chapter: they need a careful human read.
- Only a maintainer merges and creates `v*` release tags.
