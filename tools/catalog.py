"""Load the public catalog once and validate links and timing before publishing."""

from hashlib import sha256
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://pml2405.github.io/konkani-songbook/"
REPO = "https://github.com/PML2405/konkani-songbook"
FONTS = ROOT / "tools" / "fonts"


def playback_url(track):
    path = track["media"]
    if path.endswith("-instrumental.m4a"):
        # Keep the original download path but invalidate old phone caches.
        return path + "?v=" + sha256((ROOT / path).read_bytes()).hexdigest()[:10]
    return path


def audio_versions(song):
    """The two sing-along tracks share the same lyrics, cues and favourite."""
    if "alternate" in song:
        custom = {**song, **song["alternate"], "artist": "Backing track"}
        yield custom
        if "withVocals" in custom:
            yield {**custom, **custom["withVocals"], "artist": "Original vocals"}


def catalog():
    songs = json.loads((ROOT / "songs.json").read_text(encoding="utf-8"))
    versions = songs + [audio for s in songs for audio in audio_versions(s)]
    for field in ("id", "page", "media"):
        collection = songs if field == "id" else versions
        if len({s[field] for s in collection}) != len(collection):
            raise ValueError(f"Duplicate {field}")
    for song in versions:
        page = song["page"]
        if not re.fullmatch(r"[a-z0-9-]+\.html", page) or page in {
            "index.html",
            "project.html",
        }:
            raise ValueError(page)
        if not re.fullmatch(r"https://youtu\.be/[a-zA-Z0-9_-]{11}", song["source"]):
            raise ValueError(f"Invalid recording link in {page}")
        for field, pattern in (
            ("tile", r"tile-\d+\.svg"),
            ("media", r"media/\d+(?:\.mp4|-(?:instrumental|vocals)\.m4a)"),
        ):
            path = song[field]
            if not re.fullmatch(pattern, path) or not (ROOT / path).is_file():
                raise ValueError(f"Missing or invalid {field} in {page}")
        if (
            type(song["id"]) is not int
            or song["id"] < 0
            or not song["verses"]
            or not all(song["verses"])
        ):
            raise ValueError(f"Invalid id or empty verse in {page}")
        last = -1
        for verse in song["verses"]:
            for sec, lyric, *flags in verse:
                if type(sec) is not int or not last < sec < song["duration"]:
                    raise ValueError(f"Invalid timestamp in {page} at {sec}")
                if not lyric.strip() or flags not in ([], ["uncertain"]):
                    raise ValueError(f"Invalid lyric in {page} at {sec}")
                last = sec
        song["artist"] = song["credit"].split("  •")[0]
    return songs
