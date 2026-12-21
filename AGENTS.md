# AGENTS.md

User documentation for CoughDetector, DustMonitor and the Connect-Tool. Plain Markdown. CI builds the PDFs and the website.

Read [STYLE.md](STYLE.md) before you write.

## Layout

- `coughdetector/`, `dustmonitor/`, `connect-tool/`: `quick-start.md`, `manual/`, `data-reference.md` (devices only), `images/`.
- `shared/`: chapters that are the same for both devices.
- Each folder's `README.md` lists the manual chapters in order. That list is the PDF order. Update it when you add, remove or rename a chapter.
- `templates/`: start new tasks, troubleshooting rows and log events here.

## Rules

- Write each piece of text once. Shared text goes in `shared/`, tool steps in `connect-tool/`. Only a Quick Start may repeat the clock steps.
- Take facts from the current firmware and Connect-Tool source. Don't guess. If unsure, ask in the PR.
- Engineering detail (byte layouts, registers, test results) stays in the firmware repos.
- The site is public: no full device UIDs, personal contacts or study details.
- A change users can see in the firmware or Connect-Tool updates these docs in the same release.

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
