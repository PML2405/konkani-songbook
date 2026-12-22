# Konkani Songbook

[Open the songbook](https://pml2405.github.io/konkani-songbook/) · [Project guide](CONTEXT.md) · [Timed lyrics](songs.json) · [Print edition](https://pml2405.github.io/konkani-songbook/print.pdf)

Nine Roman Konkani love songs and wedding toasts, with inline video, tap-to-seek lyrics, automatic scrolling and two PDF editions. The whole project lives here, including the recordings, artwork, fonts and build tools.

Song six also has a [Kannada-script sing-along for Denzil and Ravina](https://pml2405.github.io/konkani-songbook/denzil-and-ravina.html) with a separate backing track.

## Continue from any device

Share the [website](https://pml2405.github.io/konkani-songbook/) with a web-enabled assistant. The footer links to the guide, AI context and GitHub. If the assistant can only read one page, share [the guide directly](https://pml2405.github.io/konkani-songbook/project.html).

> Read the project guide linked from this songbook. Check the latest GitHub files, then make this change: ____. Preserve mobile playback and the print layout. Rebuild and check the result. If you cannot write to GitHub, give me a patch.

For changes, connect an assistant with GitHub write access or use a [browser-based Codespace](https://codespaces.new/PML2405/konkani-songbook). The public link alone grants read access.

## Quick start

Edit [songs.json](songs.json) for lyrics, [app.js](app.js) for playback or [style.css](style.css) for appearance. The [guide](CONTEXT.md) explains the data format and publishing workflow.

```sh
python -m pip install -r requirements.txt
python build.py
python -m http.server 8000 --bind 127.0.0.1
```

Use Python 3.11 or newer. Commit the source and regenerated pages and PDFs together. GitHub Pages publishes the root of `main`. No database, private server, desktop app or YouTube embed is needed.

The two PDF typefaces are distributed under the SIL Open Font License. See the [DM Sans](tools/fonts/DM-OFL.txt) and [Libre Baskerville](tools/fonts/LB-OFL.txt) notices. Recording and lyric credits are listed per song. Public availability does not grant reuse rights.
