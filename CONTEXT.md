# Konkani Songbook project guide

[Open the songbook](https://pml2405.github.io/konkani-songbook/) · [GitHub repository](https://github.com/PML2405/konkani-songbook) · [All songs and timings](https://pml2405.github.io/konkani-songbook/songs.json) · [Plain text guide](https://raw.githubusercontent.com/PML2405/konkani-songbook/main/CONTEXT.md)

This is a public family songbook for singing along to Roman Konkani love songs and wedding toasts on phones and laptops. The GitHub repository holds the editable project. GitHub Pages serves the latest published copy. A fresh checkout contains everything needed to read, change, rebuild and publish it.

## Continue with an AI from any device

Copy this into a new chat and replace the last line. The links supply the project history and current source without needing the original chat or computer.

```text
I want to continue working on the Konkani Songbook.

Website https://pml2405.github.io/konkani-songbook/
GitHub https://github.com/PML2405/konkani-songbook
Guide https://pml2405.github.io/konkani-songbook/CONTEXT.md

Read the guide and inspect the latest GitHub files. Use the repository as the source of truth. Preserve existing features and design unless my request changes them.

Update the editable sources and document lasting changes in CONTEXT.md. Rebuild and check the site and PDFs. If authorized, commit and push to GitHub, then verify the live result on GitHub Pages. If you cannot publish, provide a patch and explain what remains.

My requested change is [describe it here].
```

An assistant needs web access to read links. If it cannot follow links automatically, give it this guide and the [raw catalog](https://raw.githubusercontent.com/PML2405/konkani-songbook/main/songs.json). A public link gives read access. To save changes, use an authorized GitHub connection or [open a Codespace in the browser](https://codespaces.new/PML2405/konkani-songbook). Keep credentials out of chat, site files and commits.

## Project history

The project began with nine performance links. Early work used downloaded recordings, separate vocal tracks and speech recognition to draft the lyrics. The first two songs had written sources. The others needed listening and manual correction. An early local reader and text exports preceded the public site. The reviewed text and timings now live in `songs.json`. The original recognition output and temporary vocal files are unnecessary for editing.

### December 21, 2026

- [First public edition](https://github.com/PML2405/konkani-songbook/commit/88424ec69a73c3f57a05cc9527f6a24f433a56f5). Published nine songs on GitHub Pages for shared access from phones and laptops. Added the dark mobile reader, search, favourites, sharing, text sizing and illustrated songbook.
- [Playback and timestamps](https://github.com/PML2405/konkani-songbook/commit/9085e6451894b2a5dfcd4c170ab747ab3f72d7c7). Replaced embedded YouTube playback with nine inline MP4s after timestamp taps proved unreliable. The recordings were encoded for mobile playback and quick seeking.
- [PDF navigation](https://github.com/PML2405/konkani-songbook/commit/fcad2f258c2545105b797a1cab0bb2b470cff25b). Updated QR codes and timestamp links to open the corresponding song on the website.
- [Whole-line playback and scrolling](https://github.com/PML2405/konkani-songbook/commit/abf1db9ca5d293de39c3b26d932287adfe6a3dc1). Made lyric text and timestamps equally tappable and kept the active line visible beneath the player.

### December 22, 2026

The [portable songbook update](https://github.com/PML2405/konkani-songbook/commit/f47dc7d312228515358f6d379ba1e026f477d0c7) brought the remaining work into GitHub.

- Consolidated 395 timed lines for nine original songs in the catalog. Added the page and PDF generators, fonts, licenses, build checks and GitHub workflow. Published this guide, the AI index and contributor instructions.
- Replaced the incomplete duet transcript with 54 timed lines. Twelve are flagged as uncertain. Older links between revised cues still seek to the requested second.
- Published the 18-page illustrated edition, the nine-page dark-blue print edition and a separate replacement page for the duet. The print edition keeps one song per sheet for a printer with unavailable black ink.
- Added a second version of song six with 42 supplied Kannada-script lines and a separate instrumental recording. It shares the original favourite and has its own link. The nine-song PDFs retain the Roman lyrics.

A later update added the **With vocals** rehearsal tab. The decoded audio matched the original video’s audio exactly. The build compares both Kannada-script pages against the shared lyric cues and checks the links between all three tabs.

The Denzil and Ravina lyrics were revised on both rehearsal tabs. The supplied text has eight stanzas, including a separate closing blessing marked (೨). The build checks the timed rows on both pages against the catalog. Cue times follow the original performance and are approximate.

The Music only remaster restored the original instrumental intro, two breaks and outro. A comparison of the old and new files found that the old mix reduced the high melody around 4:05. In the revised file the 945–1045 Hz band from 4:05 to 4:06 measured within 0.2 dB of the original recording. The intro, breaks and outro checked within 0.3 dB of the original level in the sampled passages. The duration and lyric cues are unchanged.

Added a separate [pitch changer](https://pml2405.github.io/konkani-songbook/pitch.html) alongside the standard player. Browser checks at 320 and 1200 pixels covered both routes. Playback checks covered position transfer, key changes, switching recordings and the 42 marked lyric lines. Yellow highlighting follows the estimated word entries, including the final repeat, and clears during breaks. Breath points and timings are suggestions based on a guide vocal with different words.

Corrected the fourth line to use ತುಮ್ಚ್ಯಾಚ್. Added personal markup to the pitch player. Use **Mark now** to capture the highlighted word or **Mark words** to tap several words without seeking. **Notes** lets you add corrections, replay lines, remove marks and export a text copy. Notes stay in browser storage on the current device and origin. They are separate from the public catalog. Browser checks cover marking, saving across a reload, export and removal.

Added a fixed playback bar to the pitch changer. The backing track has a steady pulse near 100 BPM across three measured sections. The tempo control spans 50–150 BPM and resets to 100. Files opened locally use relative speed instead. Browser checks covered pause, resume, pitch and vocal switches at 80 BPM, faster playback at 120 BPM, reset and phone layout. The playback rate affects live playback and countdowns only. Saved audio retains its original tempo.

Retimed the practice player by listening to the isolated vocal in short sections and checking proposed word boundaries against the performance. The 42 lines and final repeat have 214 word entries. Line taps use the sung entrance. A slash marks a short breath, while a dot groups words sung continuously. The yellow highlight clears at releases. The adapted syllables, especially those in the longer wedding toast, remain performance suggestions. The standard player keeps its original links and times. Timing checks sampled all six practice recordings and validated the entries, releases and repeat.

Redesigned the practice page around a dedicated lyric pane with a coastal illustration, fixed playback controls, seeking and ten-second skips. A− and A+ adjust the saved lyric size. The expand icon opens a focus view with larger words. On narrow screens the sliders button opens pitch presets, key selection and downloads. The question mark opens the singing guide. Browser checks covered phone, tablet and desktop widths, focus mode, playback, track changes and lyric markup. The standard player is unchanged.

Restart in the playback bar plays from 0:00 and returns the lyrics to the intro. It preserves the selected recording, pitch and tempo.

The 4:42 practice line now has seven words. Its sixth cue was removed, keeping the remaining timing and note identifiers stable. The build checks the updated word count.

### Verification and remaining work

The initial cloud build passed. The published song-six switch, lyric seeking, auto-scroll and return to the original recording were checked in WebKit at a phone-sized viewport. Layout checks covered widths of 320, 390 and 1200 pixels. These were browser simulations. The PDF pages were rendered for visual review and the print colour values were checked.

The most useful remaining work is reviewing uncertain lyrics with a fluent speaker. At the portable release, 129 lines across songs four through nine contained at least one gap. The new Kannada-script version is an adaptation for singing along. Its timing can be refined independently from the original performance.

For later changes, see the [commit history](https://github.com/PML2405/konkani-songbook/commits/main/) and [build results](https://github.com/PML2405/konkani-songbook/actions). Add a short entry here when a release changes behaviour, content, sources or known limitations. Include what was checked and any unresolved issues.

## Where to make changes

| Change | Editable source |
| --- | --- |
| Lyrics, timing, credits, order and recording links | [songs.json](https://github.com/PML2405/konkani-songbook/blob/main/songs.json) |
| Playback, following, size, search, favourites and sharing | [app.js](https://github.com/PML2405/konkani-songbook/blob/main/app.js) |
| Colours, typography and mobile layout | [style.css](https://github.com/PML2405/konkani-songbook/blob/main/style.css) |
| Shared page layout, navigation and sitemap | [tools/website.py](https://github.com/PML2405/konkani-songbook/blob/main/tools/website.py) |
| Illustrated songbook and print layout | [tools/book.py](https://github.com/PML2405/konkani-songbook/blob/main/tools/book.py) and [tools/print_lyrics.py](https://github.com/PML2405/konkani-songbook/blob/main/tools/print_lyrics.py) |
| Recordings and artwork | [media](https://github.com/PML2405/konkani-songbook/tree/main/media), tile SVGs, coastal illustrations and touch icon |
| Project decisions and instructions | [CONTEXT.md](https://github.com/PML2405/konkani-songbook/blob/main/CONTEXT.md), [README](https://github.com/PML2405/konkani-songbook#readme) and [llms.txt](https://pml2405.github.io/konkani-songbook/llms.txt) |

Use the latest repository version if the website is still updating. HTML pages, sitemap and PDFs are generated and committed for static hosting. Direct edits to generated files disappear on the next build.

## Recordings and transcription history

The songs came from nine performances. The catalog preserves original YouTube links for attribution and comparison. The player uses the repository’s own MP4s. No YouTube login, downloader or local audio folder is required to continue editing.

| Song | Source performance | Lyrics |
| --- | --- | --- |
| [Don Kallzam](https://pml2405.github.io/konkani-songbook/don-kallzam.html) | [Sancho e Tasha](https://youtu.be/Uq0BF6LCYcU) | On-screen words |
| [Dis Udelo](https://pml2405.github.io/konkani-songbook/dis-udelo.html) | [Mark Revlon](https://youtu.be/Q5tPJNu6KSY) | Video description, chorus repeated |
| [Dees Udelo Vortho](https://pml2405.github.io/konkani-songbook/dees-udelo-vortho.html) | [Laveena Praphulla & Rony Crasta](https://youtu.be/YnFvorVbKs0) | Revised duet, some phonetic lines |
| [Aviraj and Shielo](https://pml2405.github.io/konkani-songbook/aviraj-and-shielo.html) | [Valencia Fernandes](https://youtu.be/s0vViS3Yikc) | Partial |
| [Tyson and Romy](https://pml2405.github.io/konkani-songbook/tyson-and-romy.html) | [Savio Leitao](https://youtu.be/4tFUmVx6HNQ) | Partial |
| [Wilroy and Janice](https://pml2405.github.io/konkani-songbook/wilroy-and-janice.html) | [Juvina Vas e Picardo](https://youtu.be/Q3LKatnfn_c) | Partial |
| [Wedding Toast](https://pml2405.github.io/konkani-songbook/wedding-toast-annie-quadros.html) | [Annie Quadros](https://youtu.be/E9u62PzTS8Y) | Partial |
| [Kevin and Vanisha](https://pml2405.github.io/konkani-songbook/kevin-and-vanisha.html) | [Nephie Rod](https://youtu.be/Ma7cUDJaOfE) | Partial |
| [Maglister and Anuncia](https://pml2405.github.io/konkani-songbook/maglister-and-anuncia.html) | [Savannah Mascarenhas](https://youtu.be/t3Nk_THmxdQ) | Partial |

The first speech recognition pass missed most of Dees Udelo Vortho. Listening to the isolated vocals and comparing repeated parts recovered 54 cues. Italics mark uncertain wording. The last six songs still have missing words marked **[ … ]**. Timings are approximate. Keep gaps visible until the singer, a reliable lyric source or a fluent listener confirms them. Preserve the spelling and repeated lines of each performance.

## Song six player options

Search for Ravina on the home page and choose **Standard player** or **Pitch changer**. The standard player keeps its three recording tabs. The pitch changer has both practice tracks, auto-scroll, countdowns, suggested breaths and an ending cue. Use Open audio for local files. Their keys are estimated in the browser and the song-specific lyrics are hidden.

Edit the pitch player in `tools/pitch.html`. The build inserts the same lyrics from `songs.json`. Check `wordStarts` for word onsets and `releases` for phrase endings in practice seconds. A `phrasing` entry gives the preceding word count and optional breath start times for each pass. Keep the catalog timestamps stable for existing notes. The last timing row covers the repeat. The repeat symbol is not sung. Practice audio in `media/practice/` starts 34 seconds into the standard recordings. Cue times for rests and breaths are relative to that trimmed audio. The D major originals and Rubber Band shifts to D-flat and C stream separately. Other shifts are rendered on the device and may take more memory or sound less natural.

### Standard player tabs

Search for either couple on the home page. Choose a tab above the player to change versions.

| Tab | Words on screen | Recording |
| --- | --- | --- |
| [Original](https://pml2405.github.io/konkani-songbook/wilroy-and-janice.html) | Wilroy and Janice in Roman Konkani | Original video and singing |
| [Music only](https://pml2405.github.io/konkani-songbook/denzil-and-ravina.html) | Denzil and Ravina in Kannada script | [Instrumental backing track](https://pml2405.github.io/konkani-songbook/media/06-instrumental.m4a) |
| [With vocals](https://pml2405.github.io/konkani-songbook/denzil-and-ravina-vocals.html) | The same Denzil and Ravina lyrics | [Original music and singing](https://pml2405.github.io/konkani-songbook/media/06-vocals.m4a) |

The last tab is for rehearsing the new words against the original performance. The singer still sings the Wilroy and Janice words. The audio comes directly from the original MP4 without re-encoding. Switching during playback carries the position across to the nearest earlier whole second. Each tab has a shareable link and all three share one favourite.

Edit song ID 5 in `songs.json`. Both Denzil and Ravina pages use the same 42 lines and approximate cue times from `alternate.verses`. Only the page name, audio file, credit and note change in `alternate.withVocals`. Keep the original verses and nine-song Roman-script PDFs intact when updating the adaptation.

On Music only, Play song starts at 0:34 to skip the muted spoken introduction. The full file keeps that lead-in so timestamp links and switching stay aligned. The other tabs retain the original introduction. The player adds a content hash to the backing track URL to refresh cached copies.

The backing track generator crossfades into the original recording during instrumental passages. It retains the stronger separation in sung passages because gentler settings let more words through. A short stereo peak limiter protects loud notes without lowering the entire track. The crossfade times in `tools/backing.py` are specific to this recording.

The backing track is already included. Voice separation can leave faint traces of singing. To make another copy for comparison, use FFmpeg and a Python environment with NumPy, SciPy and ONNX Runtime. Download the [Inst HQ 3 model](https://github.com/TRvlvr/model_repo/releases/download/all_public_uvr_models/UVR-MDX-NET-Inst_HQ_3.onnx) separately, then run `python tools/backing.py UVR-MDX-NET-Inst_HQ_3.onnx review.m4a`. The script checks the model and reads the repository’s original song-six MP4. This step is optional.

## Edit a song

1. Locate the song by its stable `page` in `songs.json`. Each `verses` entry is a stanza. Each line is an array with start time in whole seconds and Roman Konkani text. A third value, `"uncertain"`, prints the line in italics.
2. For example, `[39, "Dees udelo vortho"]` starts at 0:39. Compare [that point in the recording](https://pml2405.github.io/konkani-songbook/dees-udelo-vortho.html#t=39) with the text. Change only the word or timing you verified. Check repeated occurrences separately.
3. Keep timestamps strictly increasing and below `duration`. Preserve `id` for device favourites and `page` for bookmarks and QR codes. The `credit` starts with the artist, followed by an optional bullet and attribution. Update the note if transcription quality changes.
4. For a new song, append an entry with an unused numeric ID, a unique lowercase HTML filename, a tile, duration, credits, source and timed verses. Add a permitted H.264/AAC MP4 under `media/` and use its relative path. Use fast start, frequent keyframes and a small file for mobile seeking. Review the illustrated contents layout before expanding beyond nine songs.
5. Rebuild and check both PDF layouts. Update this inventory and the assistant index when the collection changes.

## What the reader should preserve

- Public, searchable, dark by default, with a light option. Keep the layout usable on narrow iPhones, larger phones and laptops. The home screen supports song and singer search, favourites and sharing.
- Tapping the timestamp or any part of the lyric starts playback at that line. The native video uses inline playback and loads on demand. The MP4 link is a fallback. A direct song URL ending in `#t=39` seeks to that second. Some mobile browsers require a play tap.
- The active lyric stays visible below the player during playback. Keep reduced-motion support, keyboard-accessible links and the text size controls. Favourites, theme and size are stored per browser. They do not sync between devices.
- The [illustrated PDF](https://pml2405.github.io/konkani-songbook/songbook.pdf) has contents, QR codes and timed links. The [A4 print PDF](https://pml2405.github.io/konkani-songbook/print.pdf) has just the title and lyrics, one song per page. Use dark blue on white with CMYK 100/84/0/0 for zero black in the artwork. Choose colour printing. Printer drivers may still mix inks. There is also a [single replacement page for the duet](https://pml2405.github.io/konkani-songbook/dees-udelo-vortho-print.pdf).

## Build and publish

Use Python 3.11 or newer in a fresh checkout or browser Codespace. The repository includes both font families and their licenses. No original computer, transcript archive, local font installation or secret is needed for the build.

```sh
python -m pip install -r requirements.txt
python build.py
python -m http.server 8000 --bind 127.0.0.1
```

Open the preview on port 8000. The build regenerates the website, guide, sitemap and PDFs and runs `tools/check.py`. The read-only [Check songbook workflow](https://github.com/PML2405/konkani-songbook/actions/workflows/check.yml) runs on pushes to main and pull requests. It can also be started manually in Actions. It checks the committed files, rebuilds them and reports stale HTML or sitemap changes. Publishing uses the files committed to main, so include regenerated outputs in the commit. The checks compare timed rows to the catalog, validate links, check print text and ink values and verify the illustrated PDF’s timestamps.

1. Start from current `main`. Inspect the diff and keep unrelated work intact. Use a branch and draft pull request for review when appropriate.
2. Check a narrow phone and desktop view. Try a text tap, timestamp tap, older deep link, scrolling, search, favourites and PDF links. Look at changed print pages for clipping.
3. Commit the sources and regenerated outputs together. GitHub Pages publishes from `main` at the repository root. Keep `.nojekyll`, the repository subpath and existing filenames. No separate hosting service is involved.
4. Once changes reach `main`, check the [deployment](https://github.com/PML2405/konkani-songbook/actions) and open the changed public page. Confirm the live content before calling it published.

Edit `CONTEXT.md` and rebuild to update the public `project.html` guide. Keep the README, `AGENTS.md` and `llms.txt` entry points aligned. Record project facts, known limitations and source links here. Private conversations, personal paths, access tokens and temporary processing files stay out of the public project.
