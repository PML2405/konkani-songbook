# Working on Konkani Songbook

Read [CONTEXT.md](CONTEXT.md) for the project decisions, transcription history, source map and publishing checklist. Follow the current user's request.

- Edit `songs.json` for content. Keep stable favourite IDs, page URLs, Roman Konkani spellings and uncertainty markers.
- Edit `tools/website.py` for shared HTML, `app.js` for interactions and `style.css` for design.
- Run `python -m pip install -r requirements.txt` and `python build.py` from the checkout. Review and commit regenerated files with their sources.
- Preserve native video, whole-line seeking, auto-follow on mobile and the dark-blue one-page-per-song print edition.
- For lasting changes, update the relevant section and project history in `CONTEXT.md` before rebuilding. Record what changed, how it was checked and any remaining limits. The repo is public. Keep personal data, credentials and local-only dependencies out.
