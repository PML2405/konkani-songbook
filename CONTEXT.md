# Konkani Songbook project guide

[Open the songbook](https://pml2405.github.io/konkani-songbook/) · [GitHub repository](https://github.com/PML2405/konkani-songbook) · [All songs and timings](https://pml2405.github.io/konkani-songbook/songs.json) · [Plain text guide](https://raw.githubusercontent.com/PML2405/konkani-songbook/main/CONTEXT.md)

This is a public family songbook for singing along to Roman Konkani love songs and wedding toasts on phones and laptops. The GitHub repository holds the editable project. GitHub Pages serves the latest published copy. A fresh checkout contains everything needed to read, change, rebuild and publish it.

## Continue with an AI from any device

Share the website link and describe the change. Here is a request you can copy.

> Open https://pml2405.github.io/konkani-songbook/ and follow the Project guide link. Check the latest files on GitHub. I want to change ____. Update the source, rebuild the affected pages and PDFs, and check the result. If you have no write access, give me a patch and say what still needs publishing.

An assistant needs web access to read links. If it cannot follow links automatically, give it this guide and the [raw catalog](https://raw.githubusercontent.com/PML2405/konkani-songbook/main/songs.json). A public link gives read access. To save changes, use an authorized GitHub connection or [open a Codespace in the browser](https://codespaces.new/PML2405/konkani-songbook). Keep credentials out of chat, site files and commits.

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

## Song six has two versions

[Wilroy and Janice](https://pml2405.github.io/konkani-songbook/wilroy-and-janice.html) retains the original video and Roman Konkani transcription. The switch opens [Denzil and Ravina](https://pml2405.github.io/konkani-songbook/denzil-and-ravina.html) with 42 supplied Konkani lines in Kannada script and an [instrumental M4A](https://pml2405.github.io/konkani-songbook/media/06-instrumental.m4a). The two versions share one favourite and separate shareable addresses.

Edit the nested `alternate.verses` of song ID 5 for the custom version. These are different words for the same tune. The cue times are estimates for singing along. Leave the original verses and the nine-song Roman-script PDFs intact when changing this adaptation.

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

Open the preview on port 8000. The build regenerates the website, guide, sitemap and PDFs and runs `tools/check.py`. The read-only Check songbook workflow also runs on GitHub for pushes to main and pull requests. It can be started manually in Actions. The checks compare timed rows to the catalog, validate links, check print text and ink values and verify the illustrated PDF’s timestamps.

1. Start from current `main`. Inspect the diff and keep unrelated work intact. Use a branch and draft pull request for review when appropriate.
2. Check a narrow phone and desktop view. Try a text tap, timestamp tap, older deep link, scrolling, search, favourites and PDF links. Look at changed print pages for clipping.
3. Commit the sources and regenerated outputs together. GitHub Pages publishes from `main` at the repository root. Keep `.nojekyll`, the repository subpath and existing filenames. No separate hosting service is involved.
4. Once changes reach `main`, check the [deployment](https://github.com/PML2405/konkani-songbook/actions) and open the changed public page. Confirm the live content before calling it published.

Keep this guide current when decisions change. Record project facts, known limitations and source links here. Private conversations, personal paths, access tokens and temporary processing files stay out of the public project.
