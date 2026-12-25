# Konkani Songbook project guide

[Open the songbook](https://pml2405.github.io/konkani-songbook/) · [GitHub repository](https://github.com/PML2405/konkani-songbook) · [All songs and timings](https://pml2405.github.io/konkani-songbook/songs.json) · [Plain text guide](https://raw.githubusercontent.com/PML2405/konkani-songbook/main/CONTEXT.md)

This is a public family songbook for singing along to Roman Konkani love songs and wedding toasts on phones and laptops. The GitHub repository holds the editable project. GitHub Pages serves the latest published copy. The hosted project can be rebuilt from a clean checkout with the listed Python dependencies.

## Continue with an AI from any device

**One link is enough to find the project.** Share the [GitHub repository](https://github.com/PML2405/konkani-songbook) with an assistant that can open public links. The README points here. From the [website](https://pml2405.github.io/konkani-songbook/), use **Project guide** or **AI context** in the footer. The [machine-readable index](https://pml2405.github.io/konkani-songbook/llms.txt) also points to the sources.

If you want the assistant to start editing, add a sentence describing the change. For example, paste this and replace the last line.

```text
https://github.com/PML2405/konkani-songbook
Continue this project. Read README.md, AGENTS.md and CONTEXT.md on current main. Check the actual sources before making changes. Preserve the two players, existing lyrics, timings and saved notes unless my request changes them. Rebuild, test and report what you verified.
My requested change is [describe it here].
```

A public URL gives read access. Publishing requires an authorized GitHub connection and a request to publish. If an assistant cannot browse GitHub, try the [raw guide](https://raw.githubusercontent.com/PML2405/konkani-songbook/main/CONTEXT.md) or supply a checkout. Keep account credentials and private notes out of the repository.

## Current state at a glance

This handoff covers features through [296ae12](https://github.com/PML2405/konkani-songbook/commit/296ae120c76d4c9cc6636d598081f3d0779d703c), the correction to the 4:42 line. Check current `main` and later commits for newer work. Earlier history below describes individual milestones. Current source files take precedence over historical counts.

- **Main songbook.** Nine Roman Konkani songs, 395 timed lines, inline video, search, favourites, sharing, lyric sizing, automatic following and illustrated and printable editions. Start with [the catalog](https://github.com/PML2405/konkani-songbook/blob/main/songs.json).
- **Song six.** The original [Wilroy and Janice](https://pml2405.github.io/konkani-songbook/wilroy-and-janice.html) performance supplies the tune. Denzil and Raveena is a family adaptation in Konkani written in Kannada script. The singer uses the original words. Keep the adapted names and spellings, even when the guide voice differs.
- **Two ways to rehearse.** [Standard player](https://pml2405.github.io/konkani-songbook/denzil-and-ravina.html) has three recording tabs and line-level timing. [Pitch changer](https://pml2405.github.io/konkani-songbook/pitch.html) has word-level highlighting, pitch, tempo, breath guidance, markup and focus view. [Pitch changer with vocals](https://pml2405.github.io/konkani-songbook/pitch.html?vocals) opens the guide recording.
- **Current practice data.** Eight stanzas, 42 displayed lines and 43 sung phrases with the repeated blessing. The supplied punctuation divides some words into syllables, making 207 highlight segments and 23 within-line breath entries across both passes. The original key is D major. The working tempo is 100 BPM.
- **Source of truth.** The website builds from the repository. The practice player uses `tools/pitch.html` for its own design, scripts and word timings. The shared lyric text comes from `songs.json`. Regenerating the site replaces edits made only to the root HTML.

**Jump to** [source map](#where-to-make-changes) · [song six](#song-six-player-options) · [practice timing and notes](#practice-player-maintenance) · [release checklist](#practice-player-checks) · [build and publish](#build-and-publish) · [history](#project-history).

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

The Denzil and Raveena lyrics were revised on both rehearsal tabs. The supplied text has eight stanzas, including a separate closing blessing marked (೨). The build checks the timed rows on both pages against the catalog. Cue times follow the original performance and are approximate.

The Music only remaster restored the original instrumental intro, two breaks and outro. A comparison of the old and new files found that the old mix reduced the high melody around 4:05. In the revised file the 945–1045 Hz band from 4:05 to 4:06 measured within 0.2 dB of the original recording. The intro, breaks and outro checked within 0.3 dB of the original level in the sampled passages. The duration and lyric cues are unchanged.

Added a separate [pitch changer](https://pml2405.github.io/konkani-songbook/pitch.html) alongside the standard player. Browser checks at 320 and 1200 pixels covered both routes. Playback checks covered position transfer, key changes, switching recordings and the 42 marked lyric lines. Yellow highlighting follows the estimated word entries, including the final repeat, and clears during breaks. Breath points and timings are suggestions based on a guide vocal with different words.

Corrected the fourth line to use ತುಮ್ಚ್ಯಾಚ್. Added personal markup to the pitch player. Use **Mark now** to capture the highlighted word or **Mark words** to tap several words without seeking. **Notes** lets you add corrections, replay lines, remove marks and export a text copy. Notes stay in browser storage on the current device and origin. They are separate from the public catalog. Browser checks cover marking, saving across a reload, export and removal.

Added a fixed playback bar to the pitch changer. The backing track has a steady pulse near 100 BPM across three measured sections. The tempo control spans 50–150 BPM and resets to 100. Files opened locally use relative speed instead. Browser checks covered pause, resume, pitch and vocal switches at 80 BPM, faster playback at 120 BPM, reset and phone layout. The playback rate affects live playback and countdowns only. Saved audio retains its original tempo.

Retimed the practice player by listening to the isolated vocal in short sections and checking proposed word boundaries against the performance. At that revision the 42 lines and final repeat had 214 word entries. The later 4:42 edit reduced the total to 213. Line taps use the sung entrance. A slash marks a short breath, while a dot groups words sung continuously. The yellow highlight clears at releases. The adapted syllables, especially those in the longer wedding toast, remain performance suggestions. The standard player keeps its original links and times. Timing checks sampled all six practice recordings and validated the entries, releases and repeat.

Redesigned the practice page around a dedicated lyric pane with a coastal illustration, fixed playback controls, seeking and ten-second skips. A− and A+ adjust the saved lyric size. The expand icon opens a focus view with larger words. On narrow screens the sliders button opens pitch presets, key selection and downloads. The question mark opens the singing guide. Browser checks covered phone, tablet and desktop widths, focus mode, playback, track changes and lyric markup. The standard player is unchanged.

Restart in the playback bar plays from 0:00 and returns the lyrics to the intro. It preserves the selected recording, pitch and tempo.

At that revision, the 4:42 practice line had seven words. Its sixth cue was removed, keeping the remaining timing and note identifiers stable. The later full lyric revision merged two words in that line.

The owner later supplied a complete revision of the 42 adapted lines and corrected the English name to **Raveena**. Both standard tabs and the pitch player use the new text. The supplied `/` marks breathing and `.` joins a phrase, including inside a word. The songbook shows the supplied punctuation, and the pitch player highlights the resulting word or syllable segments. Existing audio files and page URLs stay in place. Where wording was joined or split, segment timings were adapted from the earlier map and need singing review. Earlier personal notes appear separately with their original wording.

Updated seven Denzil and Raveena lyric lines across the two standard tabs and practice player. Revised practice word entrances are approximate. The practice player was checked in Chromium against all 42 catalog lines. Notes on changed segments remain available under Earlier lyrics, and new marks survive a reload.

### Revisions to inspect

| Work | GitHub changes |
| --- | --- |
| Adaptation, guide vocal, backing remaster and revised text | [Initial edition](https://github.com/PML2405/konkani-songbook/commit/f47dc7d312228515358f6d379ba1e026f477d0c7) · [Vocals](https://github.com/PML2405/konkani-songbook/commit/6ef3a48a494336b6283a4e78f09462172a158f09) · [Remaster](https://github.com/PML2405/konkani-songbook/commit/7bf6f76fa2c42a05bc5524b7545b0ab014b4608d) · [Lyrics](https://github.com/PML2405/konkani-songbook/commit/e51e542d42f4d66b7a53cc4b234837c0dcb8b73b) |
| Rehearsal controls | [Pitch](https://github.com/PML2405/konkani-songbook/commit/1e67569000c148f9d21fc97949a218987809458d) · [Highlighting](https://github.com/PML2405/konkani-songbook/commit/a78725740c07fec6a5766730877f838b8c7e3a09) · [Notes and spelling](https://github.com/PML2405/konkani-songbook/commit/718c5d5abf0b912a5d117a2ff6af1258b22d1b69) · [Tempo](https://github.com/PML2405/konkani-songbook/commit/7af36cb819720786c62a2c0953a02f70bf9c40f8) |
| Current singing experience | [Vocal timing](https://github.com/PML2405/konkani-songbook/commit/661a94b5953cb2d99086727c8f4feb2ff1a94f4f) · [Layout](https://github.com/PML2405/konkani-songbook/commit/d898c93744cc52c99f1c871c4528ea86be4cbb2b) · [Restart](https://github.com/PML2405/konkani-songbook/commit/da6adcc4f8b5882d628647c990a90870dc24e6da) · [Word removal](https://github.com/PML2405/konkani-songbook/commit/296ae120c76d4c9cc6636d598081f3d0779d703c) |

This handoff consolidated the history, checked current cue counts and added maintenance and browser checklists. It also linked the README, AI index and contributor instructions to this guide.

### Verification and remaining work

The initial cloud build passed. The published song-six switch, lyric seeking, auto-scroll and return to the original recording were checked in WebKit at a phone-sized viewport. Layout checks covered widths of 320, 390 and 1200 pixels. These were browser simulations. The PDF pages were rendered for visual review and the print colour values were checked.

The most useful remaining work is reviewing uncertain lyrics with a fluent speaker. At the portable release, 129 lines across songs four through nine contained at least one gap. The new Kannada-script version is an adaptation for singing along. Its timing can be refined independently from the original performance.

For later changes, see the [commit history](https://github.com/PML2405/konkani-songbook/commits/main/) and [build results](https://github.com/PML2405/konkani-songbook/actions). Add a short entry here when a release changes behaviour, content, sources or known limitations. Include what was checked and any unresolved issues.

## Where to make changes

| Change | Editable source |
| --- | --- |
| Lyrics, timing, credits, order and recording links | [songs.json](https://github.com/PML2405/konkani-songbook/blob/main/songs.json) |
| Practice player layout, audio, tempo, markup and word timing | [tools/pitch.html](https://github.com/PML2405/konkani-songbook/blob/main/tools/pitch.html) |
| Catalog validation and build checks | [tools/catalog.py](https://github.com/PML2405/konkani-songbook/blob/main/tools/catalog.py) and [tools/check.py](https://github.com/PML2405/konkani-songbook/blob/main/tools/check.py) |
| Standard player, following, size, search, favourites and sharing | [app.js](https://github.com/PML2405/konkani-songbook/blob/main/app.js) |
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

Search for Raveena on the home page and choose **Standard player** or **Pitch changer**. The standard player keeps its three recording tabs. The pitch changer has both practice tracks, auto-scroll, countdowns, suggested breaths and an ending cue. Use Open audio for local files. Their keys are estimated in the browser and the song-specific lyrics are hidden.

See [practice player maintenance](#practice-player-maintenance) for word timing, audio and note storage.

### Standard player tabs

Search for either couple on the home page. Choose a tab above the player to change versions.

| Tab | Words on screen | Recording |
| --- | --- | --- |
| [Original](https://pml2405.github.io/konkani-songbook/wilroy-and-janice.html) | Wilroy and Janice in Roman Konkani | Original video and singing |
| [Music only](https://pml2405.github.io/konkani-songbook/denzil-and-ravina.html) | Denzil and Raveena in Kannada script | [Instrumental backing track](https://pml2405.github.io/konkani-songbook/media/06-instrumental.m4a) |
| [With vocals](https://pml2405.github.io/konkani-songbook/denzil-and-ravina-vocals.html) | The same Denzil and Raveena lyrics | [Original music and singing](https://pml2405.github.io/konkani-songbook/media/06-vocals.m4a) |

The last tab is for rehearsing the new words against the original performance. The singer still sings the Wilroy and Janice words. The audio comes directly from the original MP4 without re-encoding. Switching during playback carries the position across to the nearest earlier whole second. Each tab has a shareable link and all three share one favourite.

Edit song ID 5 in `songs.json`. Both Denzil and Raveena pages use the same 42 lines and approximate cue times from `alternate.verses`. Only the page name, audio file, credit and note change in `alternate.withVocals`. Keep the original verses and nine-song Roman-script PDFs intact when updating the adaptation.

On Music only, Play song starts at 0:34 to skip the muted spoken introduction. The full file keeps that lead-in so timestamp links and switching stay aligned. The other tabs retain the original introduction. The player adds a content hash to the backing track URL to refresh cached copies.

The backing track generator crossfades into the original recording during instrumental passages. It retains the stronger separation in sung passages because gentler settings let more words through. A short stereo peak limiter protects loud notes without lowering the entire track. The crossfade times in `tools/backing.py` are specific to this recording.

The backing track is already included. Voice separation can leave faint traces of singing. To make another copy for comparison, use FFmpeg and a Python environment with NumPy, SciPy and ONNX Runtime. Download the [Inst HQ 3 model](https://github.com/TRvlvr/model_repo/releases/download/all_public_uvr_models/UVR-MDX-NET-Inst_HQ_3.onnx) separately, then run `python tools/backing.py UVR-MDX-NET-Inst_HQ_3.onnx review.m4a`. The script checks the model and reads the repository’s original song-six MP4. This step is optional.

## Practice player maintenance

### How the parts fit together

Open [tools/pitch.html](https://github.com/PML2405/konkani-songbook/blob/main/tools/pitch.html) for the practice interface. The template includes the CSS, inline coastal artwork, markup, audio worker and playback logic. [tools/website.py](https://github.com/PML2405/konkani-songbook/blob/main/tools/website.py) reads the song whose page is `wilroy-and-janice.html`, serializes its `alternate.verses` and replaces `__VERSES__` to build `pitch.html`. The same generator builds the standard pages, home page, project guide and sitemap.

The main songbook offers Standard player and Pitch changer under the same song. Keep both routes. The player page can also open a local file. That mode hides the Denzil and Raveena lyrics and estimates the key locally. It does not transcribe the new recording.

### Two audio clocks

The standard player uses the full recording, about 6:14. The practice files omit 34 seconds and last about 5:40. To map an **audio position** into practice time, subtract 34 seconds and clamp at zero. Add 34 to go back. The standard player carries whole seconds in `#t=` links. For example, [pitch.html#t=154](https://pml2405.github.io/konkani-songbook/pitch.html#t=154) opens at practice time 2:00. The hash uses the full recording clock even on the pitch page.

Catalog lyric timestamps are coarse seek points. Word starts follow the actual phrase and can differ by seconds from the converted catalog position. A screenshot of the pitch player shows the first word time rounded down to a whole second. To identify an edit, match the words and stanza as well as the time.

| Practice time | What to check |
| --- | --- |
| 0:00 to 0:21.86 | Instrumental intro and countdown. Restart returns here. |
| 0:36.21 | Fourth line. The corrected word ತುಮ್ಚ್ಯಾಚ್ starts at 0:38.06. |
| 1:37.45 to 2:00.19 | First instrumental break. Denzil enters at the end. |
| 2:02.10 to 2:02.28 | Suggested short breath between ತು and ಮೊಗಾಳ್. |
| 2:39.82 | Raveena verse starts. |
| 3:16.01 to 3:38.61 | Second instrumental break. |
| 4:42.20 | Seven-word toast line. Keep the removed word ಹಾಂಗಾ out of this line. |
| 4:46.98 and 4:56.59 | Sing the same blessing twice with a break between passes. |
| 5:04.04 | Stop singing. Leave the instrumental outro playing. |

### Editing a lyric or moving a word

1. Find the phrase in `songs.json` under the song with `id` 5, then `alternate.verses`. Flatten the stanzas in order to locate its zero-based row in the timing arrays. The displayed line number is one greater. Preserve the original Roman song in `verses` and all eight adapted stanza breaks.
2. For a spelling correction with the same word count, change the catalog once. Confirm the syllables still fit. For timing-only work, edit the template timing arrays. The standard tab times can stay unchanged.
3. In `tools/pitch.html`, `wordStarts` contains one ascending list of practice seconds per sung phrase. The player splits segments at whitespace, commas, dots and slashes. A dot can divide a word. The repeat sign (೨) is visual only. `releases` gives the end of the held note for each phrase. A release follows the last segment and cannot run past the next phrase. The player derives rests, countdowns and the outro from these values.
4. Keep the owner's `/` and `.` marks in the catalog text. `phrasing` has a corresponding row per displayed line. `[2]` represents a dot after the second segment. `[3,122.1]` represents a slash after the third segment, ending it at 122.10 seconds. The next segment begins at 122.28. For the final line supply a breath start for each pass. The renderer displays the catalog punctuation and uses these entries for cues, without adding another slash or dot. Review the explicit repeat and stop labels if those times change.
5. When adding, removing or splitting a word, update the matching starts, phrase boundaries and note IDs together. Recheck later words and the next entrance. Preserve the single-line JSON declarations used by `tools/check.py`, or update its parser in the same change.
6. Listen to the guide at normal and slower speed. Locate consonant entrances, held vowels and rests, then fit the adapted syllables into the same melodic groups. A previous attempt distributed time by word length and moved cues to nearby volume dips. Some entries were up to 2.2 seconds early. The current map was checked by listening to the isolated guide in sections and replaying cuts at candidate boundaries. The new words have no matching vocal recording, so placement remains a musical judgment.

**Worked example.** The current line reads **ವಿವಾ ವಿವಾ ಮ್ಹಣೊನ್ ಹಿಸಾವುದ್ ಸಂಪಯ್ತಾ.ಹಾಂವ್**. It is the fifth line of stanza seven, displayed line 41, timing index 40. Its catalog stamp is 314 seconds. The practice note anchor uses 314 − 34 = 280, while the first sung segment begins at 282.20. The merged `ಹಿಸಾವುದ್` begins at 283.71. The final two segments begin at 285.09 and 286.17, and the release is 286.73. Earlier versions and their note anchors remain in Git history.

### Personal marks and offline copies

Mark now captures the yellow segment. Mark words lets the singer select several words or syllables without seeking. Notes stores corrections, replays a line and exports text. Current notes use `konkani.denzil-raveena.notes.v2`, with keys made from the catalog timestamp minus 34 and a zero-based segment position. Earlier notes remain under `konkani.denzil-ravina.notes.v1`. They are shown with their previous lyric text and can be edited or exported, without being attached to changed words. The template contains `previousLyrics` to identify those earlier anchors, including the previously removed `280-5` slot.

Preserve existing keys or provide a migration when editing. An exported note is a proposed correction until the owner asks for it to be applied. Private marks, favourites and text preferences stay in the user's browser. A URL cannot transfer them. If a future task needs marked corrections, use the user's exported text or screenshot. Do not put the private export in the public site.

An earlier standalone HTML player embedded the six recordings for local use. That copy and temporary vocal-analysis files were kept outside GitHub. The repository has everything needed for the hosted player. A fresh checkout works over local HTTP. Opening the generated HTML alone from the filesystem can break relative audio requests. If the owner also needs a refreshed standalone copy, package the updated player with its media separately and test it offline. A GitHub push does not update a previously downloaded HTML file.

### Audio and tempo

- [Practice recordings](https://github.com/PML2405/konkani-songbook/tree/main/media/practice) use `instrumental` or `vocals` plus `-d.m4a`, `-db.m4a` or `-c.m4a`. These mean D major, D-flat major one semitone lower, and C major two semitones lower. The D original was analysed in advance. The two shifts were made with Rubber Band at unchanged duration. The guide voice is the full original mix.
- For a replacement, start with the matching full track. Keep the 34-second trim, alignment and stereo timing identical on all six files. The shifted copies were processed using Rubber Band's finer engine at −1 and −2 semitones and encoded as AAC with FFmpeg. Compare the intro, both instrumental breaks and the repeated ending for drift and clipping. The normal build reuses the committed media.
- Other pitch changes up to an octave either way use browser audio decoding, resampling and a worker that overlaps matched segments. Allow extra time and memory for large files. A manual key override corrects the displayed key label. Pitch changes are relative to the source.
- Tempo uses pitch-preserving playback. Built-in tracks use 50–150 BPM, with 100 BPM as the reset point. Local files use 50–150 percent speed. The lyric clock reads the media position. Countdown seconds reflect playback speed. Save audio retains the selected pitch at source tempo. Tempo-adjusted export is outside the current feature set.

## Practice player checks

Run the [build and publish steps](#build-and-publish) first. The Python checks cover generated links, cue order, word counts, breaths, releases, the six audio assets and PDF consistency. They do not listen to the song or exercise the interactive controls. Use this browser checklist after changing the player.

- Search for Raveena, try both routes and switch between players mid-song. Confirm positions against the two clocks. Check Music only and With vocals and verify the adaptation notice.
- Tap a time and a word outside marking mode. Confirm the line starts at its sung entrance. Follow the yellow word, check that it clears during breaths, and watch the two passes of the blessing. Scroll manually during playback. Auto-scroll should resume after about 3.5 seconds unless switched off.
- Test original, half-step down, whole-step down and one other pitch. Try 80, 100 and 120 BPM. Pause, seek, skip ten seconds and restart from both paused and playing states. Restart should play immediately from the intro with pitch, tempo and recording intact.
- In a test browser profile, mark two words, add a note, reload, replay, export and remove a test mark. Confirm that old marks on unchanged words survive an edit. Use a non-private test file for Open audio.
- Check widths of 320, 390, 768, 1024 and 1366 pixels. Keep the control bar clear of the highlighted word. Check text size, focus mode, the phone settings button, touch targets, keyboard controls and reduced motion. Prior checks used browser simulations. Actual phone audio and autoplay behavior may differ.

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

Use Python 3.11 or newer in a fresh checkout or browser Codespace. The [workflow](https://github.com/PML2405/konkani-songbook/blob/main/.github/workflows/check.yml) uses Python 3.12. The repository includes both font families and their licenses. No original computer, transcript archive, local font installation or secret is needed for the build.

```sh
git clone https://github.com/PML2405/konkani-songbook.git
cd konkani-songbook
python -m pip install -r requirements.txt
python build.py
python -m http.server 8000 --bind 127.0.0.1
```

Skip the first two commands in an existing checkout. Run from the repository root and open the preview on port 8000. The build regenerates the website, guide, sitemap and PDFs and runs `tools/check.py`. The read-only [Check songbook workflow](https://github.com/PML2405/konkani-songbook/actions/workflows/check.yml) runs on pushes to main and pull requests. It can also be started manually in Actions. It checks the committed files, rebuilds them and reports stale HTML or sitemap changes. Publishing uses the files committed to main, so include regenerated outputs in the commit. The checks compare timed rows to the catalog, validate links, check print text and ink values and verify the illustrated PDF’s timestamps.

1. Start from current `main`. Inspect the diff and keep unrelated work intact. Use a branch and draft pull request for review when appropriate.
2. Check a narrow phone and desktop view. Try a text tap, timestamp tap, older deep link, scrolling, search, favourites and PDF links. Look at changed print pages for clipping.
3. Commit the sources and regenerated outputs together. GitHub Pages publishes from `main` at the repository root. Keep `.nojekyll`, the repository subpath and existing filenames. No separate hosting service is involved.
4. Once changes reach `main`, check the [deployment](https://github.com/PML2405/konkani-songbook/actions) and open the changed public page. Confirm the live content before calling it published.

Edit `CONTEXT.md` and rebuild to update the public `project.html` guide. Keep the README, `AGENTS.md` and `llms.txt` entry points aligned. Record project facts, known limitations and source links here. Private conversations, personal paths, access tokens and temporary processing files stay out of the public project.
