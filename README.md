# Konkani Songbook

[Open the songbook](https://pml2405.github.io/konkani-songbook/) · [Project guide](CONTEXT.md) · [Timed lyrics](songs.json) · [Print edition](https://pml2405.github.io/konkani-songbook/print.pdf)

Nine Roman Konkani love songs and wedding toasts, with inline video, tap-to-seek lyrics, automatic scrolling and two PDF editions. The whole project lives here, including the recordings, artwork, fonts and build tools.

## Continue this project with another AI

**Share just this repository URL** with an assistant that can open GitHub.

```text
https://github.com/PML2405/konkani-songbook
```

The next assistant should read [CONTEXT.md](CONTEXT.md) and [AGENTS.md](AGENTS.md) on the latest `main` before editing. The guide records the project history, current features, musical decisions, source files, known limitations and release checks. Add your next request so the assistant knows what to change.

[One-page handoff](https://pml2405.github.io/konkani-songbook/project.html) · [Raw context](https://raw.githubusercontent.com/PML2405/konkani-songbook/main/CONTEXT.md) · [Copy a starter prompt](https://pml2405.github.io/konkani-songbook/project.html#continue-with-an-ai-from-any-device) · [History](CONTEXT.md#project-history)

The [website](https://pml2405.github.io/konkani-songbook/) also links to this guide in its footer. The public links give read access. Publishing requires authorized write access. Private browser notes and local files stay on the device.

## Denzil and Raveena

| Open | Use it for |
| --- | --- |
| [Standard player](https://pml2405.github.io/konkani-songbook/denzil-and-ravina.html) | Kannada-script Konkani lyrics, backing track and [original guide vocals](https://pml2405.github.io/konkani-songbook/denzil-and-ravina-vocals.html) |
| [Pitch changer](https://pml2405.github.io/konkani-songbook/pitch.html) | Word highlighting, breaths, key and tempo controls, focus view, restart and personal notes |
| [Practice maintenance guide](CONTEXT.md#practice-player-maintenance) | How to change a word, preserve note IDs and align the two recording clocks |

The tune comes from Wilroy and Janice. Keep the Denzil and Raveena adaptation in song ID 5 under `alternate.verses` in [songs.json](songs.json). The pitch player's own design, JavaScript and word timings live in [tools/pitch.html](tools/pitch.html). The build writes the root `pitch.html` and standard pages. Check the [browser checklist](CONTEXT.md#practice-player-checks) after changes.

## Quick start

Edit [songs.json](songs.json) for lyrics, [app.js](app.js) for standard playback or [style.css](style.css) for appearance. The [guide](CONTEXT.md) explains the data format and publishing workflow.

```sh
python -m pip install -r requirements.txt
python build.py
python -m http.server 8000 --bind 127.0.0.1
```

Use Python 3.11 or newer. Commit the source and regenerated pages and PDFs together. GitHub Pages publishes the root of `main`. No database, private server, desktop app or YouTube embed is needed.

The two PDF typefaces are distributed under the SIL Open Font License. See the [DM Sans](tools/fonts/DM-OFL.txt) and [Libre Baskerville](tools/fonts/LB-OFL.txt) notices. Recording and lyric credits are listed per song. Public availability does not grant reuse rights.
