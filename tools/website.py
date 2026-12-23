"""Build searchable static pages so a plain HTTP client can read every song."""

from hashlib import sha256
from html import escape as h

import json

import markdown
from catalog import BASE as base
from catalog import ROOT as root
from catalog import audio_versions, catalog, playback_url

songs = catalog()


def asset_version(name):
    return sha256((root / name).read_bytes()).hexdigest()[:10]


icons = {
    "share": "M12 15V2m-5 5 5-5 5 5M6 10H4v11h16V10h-2",
    "sun": "M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M19 5l-1.5 1.5m-11 11L5 19M17 12a5 5 0 1 0-10 0 5 5 0 0 0 10 0",
    "moon": "M21 13A9 9 0 0 1 11 3 9 9 0 1 0 21 13Z",
    "heart": "M20 5.5a5.3 5.3 0 0 0-8 1 5.3 5.3 0 0 0-8-1c-4 4 0 9 8 15 8-6 12-11 8-15Z",
    "pdf": "M14 2H5v20h14V7l-5-5v5h5M12 10v8m-3-3 3 3 3-3",
    "search": "M17 10.5a6.5 6.5 0 1 1-13 0 6.5 6.5 0 0 1 13 0Zm-2 5 6 6",
    "play": "M6 3v18l15-9Z",
    "back": "M20 12H4m7 7-7-7 7-7",
    "next": "M4 12h16m-7 7 7-7-7-7",
    "up": "M6 14l6-6 6 6",
    "out": "M10 5H4v15h15v-6m-9 0L21 3m-8 0h8v8",
    "close": "M5 5l14 14M19 5 5 19",
}


def icon(name):
    return f'<svg aria-hidden="true" class="icon {name}" viewBox="0 0 24 24"><path d="{icons[name]}"/></svg>'


def time(t):
    return f"{int(t) // 60}:{int(t) % 60:02d}"


def page(title, desc, name, body):
    head = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>{h(title)}</title>
<meta name="description" content="{h(desc)}"><meta name="theme-color" content="#091721"><meta name="apple-mobile-web-app-title" content="Konkani Songs"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><link rel="canonical" href="{base + name}">
<link rel="help" href="project.html" title="Songbook project guide">
<link rel="alternate" type="text/markdown" href="CONTEXT.md" title="Project context">
<link rel="alternate" type="application/json" href="songs.json" title="Timed lyrics and recordings">
<link rel="icon" href="tile-1.svg"><link rel="apple-touch-icon" href="touch.png"><link rel="manifest" href="app.webmanifest"><link rel="stylesheet" href="style.css?v={asset_version("style.css")}"><script src="app.js?v={asset_version("app.js")}" defer></script></head><body>
<header><div class="bar"><a class="brand" href="./"><img src="tile-1.svg" alt="" width="34" height="34">Konkani Songbook</a><div class="tools"><a class="tool" href="songbook.pdf" aria-label="Open songbook PDF">{icon("pdf")}<span>PDF</span></a><button class="tool" id="share" aria-label="Share this page">{icon("share")}</button><button class="tool" id="theme" aria-label="Switch to light mode">{icon("sun")}{icon("moon")}</button></div></div></header>'''
    end = """
<footer><a href="songbook.pdf">Songbook PDF</a><a href="print.pdf">Print lyrics</a><a href="project.html">Project guide</a><a href="CONTEXT.md">AI context</a><a href="https://github.com/PML2405/konkani-songbook">GitHub</a></footer><div id="msg" role="status"></div></body></html>"""
    (root / (name or "index.html")).write_text(head + body + end)


def fav(i):
    return f'<button class="fav" data-id="{songs[i]["id"]}" aria-pressed="false" aria-label="Save {h(songs[i]["title"])} to favourites">{icon("heart")}</button>'


def render_song(i, s, backing=False):
    title = h(s["title"])
    slug = s["page"]
    switch = ""
    if "alternate" in songs[i]:
        original = songs[i]
        tabs = [(original, "Original")]
        for version in audio_versions(original):
            tabs.append(
                (
                    version,
                    "Music only"
                    if version["page"] == original["alternate"]["page"]
                    else "With vocals",
                )
            )
        switch = '<nav class="versions" aria-label="Choose lyrics and recording">'
        for version, label in tabs:
            filename = version["page"]
            couple = h(version["title"].replace(" and ", " & "))
            current = ' aria-current="page"' if filename == slug else ""
            switch += f'<a href="{filename}"{current}><span>{label}</span><span>{couple}</span></a>'
        pitch = "pitch.html?vocals" if slug == original["alternate"]["withVocals"]["page"] else "pitch.html"
        switch += f'<a class="practice" href="{pitch}">Pitch changer · Denzil &amp; Raveena</a></nav>'
    kind = "audio" if backing else "video"
    filetype = "M4A" if backing else "MP4"
    lang = "kok-Knda" if backing else "kok-Latn"
    status = s["note"]
    src = playback_url(s)
    start = f' data-start="{s["playStart"]}"' if s.get("playStart") else ""
    note = f'<p class="note">{h(status)}</p>'
    article = f'''<main class="reader">
 <div class="crumb"><a href="./">{icon("back")} All songs</a>{fav(i)}</div>
 <div class="track"><img src="{s["tile"]}" width="72" height="72" alt=""><div><h1>{title}</h1><p>{h(s["credit"].replace("D’souza", "D’Souza"))}</p></div></div>
 <div class="dock">{switch}<div class="controls"><button id="play">{icon("play")}<span>Play song</span></button><a class="external" href="{src}" target="_blank" rel="noopener" aria-label="Open {kind} file">{filetype} {icon("out")}</a><div class="size"><button id="less" aria-label="Decrease lyric size">A−</button><button id="more" aria-label="Increase lyric size">A+</button></div></div>
 <div id="video" class="{kind}" hidden><{kind} id="recording" data-src="{src}"{start} data-duration="{s["duration"]}" controls playsinline preload="none" aria-label="Song {kind}"></{kind}></div></div>
 {note}<p class="guide">Tap any line to play from there. Lyrics scroll as you listen.</p><article lang="{lang}">'''
    for block in s["verses"]:
        article += '<section class="verse">'
        for t, words, *flags in block:
            lyric = h(words).replace("[ … ]", "<mark>[ … ]</mark>")
            if flags:
                lyric = f"<em>{lyric}</em>"
            article += f'<a class="row" href="{src}#t={t}" data-sec="{t}"><span class="stamp">{time(t)}</span><span class="lyric">{lyric}</span></a>\n'
        article += "</section>"
    nxt = songs[(i + 1) % len(songs)]
    extra = (
        '<a href="dees-udelo-vortho-print.pdf">Print this song</a> · '
        if s["id"] == 2
        else ""
    )
    article += f'''</article><p class="credit">{extra}<a href="{s["source"]}" target="_blank" rel="noopener">Original recording on YouTube ↗</a></p><a class="next" href="{nxt["page"]}"><div><small>NEXT SONG</small><h3>{h(nxt["title"])}</h3></div>{icon("next")}</a></main>'''
    page(
        s["title"] + " · " + s["artist"] + " | Konkani Songbook",
        s["title"]
        + " · "
        + s["artist"]
        + ". Konkani lyrics with listening links. "
        + status,
        slug,
        article,
    )


home = f"""<main class="home"><section class="hero"><div><small>ROMAN KONKANI</small><h1>Love songs &amp;<br><em>wedding toasts</em></h1></div></section>
<div class="find"><label class="search">{icon("search")}<input type="search" placeholder="Search songs or singers" id="query" aria-label="Search songs or singers" autocomplete="off"></label><div class="filters"><button id="all" aria-pressed="true">All songs</button><button id="saved" aria-pressed="false">{icon("heart")} Favourites</button></div></div>
<div class="linehead"><h2 id="count" aria-live="polite">{len(songs)} songs</h2><span>Duration</span></div><ol id="list">"""
for i, s in enumerate(songs):
    title = h(s["title"])
    artist = h(s["artist"])
    slug = s["page"]
    choices = ""
    alternate = ""
    if "alternate" in s:
        choices = '<nav class="choices" aria-label="Denzil and Raveena"><a href="denzil-and-ravina.html">Standard player</a><a href="pitch.html">Pitch changer</a></nav>'
        alternate = (
            f'<span class="alt-label">{h(s["alternate"]["title"])} · ಕನ್ನಡ</span>'
        )
    home += f'''<li><a class="item" href="{slug}"><img src="{s["tile"]}" width="50" height="50" alt=""><div><h3>{title}</h3><p>{artist}</p>{alternate}</div><time>{time(s["duration"])}</time></a>{fav(i)}{choices}</li>'''
    render_song(i, s)
    for version in audio_versions(s):
        render_song(i, version, backing=True)
home += """</ol><p id="empty" hidden></p><p class="info">Dees Udelo Vortho was revised by ear. Italics mark uncertain lines. Some other songs have gaps marked [ … ].</p></main>"""
page(
    "Konkani Songbook | Love songs & wedding toasts",
    "Songs in Roman Konkani. Read the lyrics, play the original recordings and save your favourite songs.",
    "",
    home,
)

guide = markdown.markdown(
    (root / "CONTEXT.md").read_text(encoding="utf-8"),
    extensions=["fenced_code", "tables", "toc"],
)
page(
    "Project guide | Konkani Songbook",
    "Song sources, editing, printing and publishing the Konkani Songbook.",
    "project.html",
    '<main class="project">' + guide + "</main>",
)
practice = next(s["alternate"] for s in songs if s["page"] == "wilroy-and-janice.html")
template = (root / "tools/pitch.html").read_text(encoding="utf-8")
lyrics = json.dumps(practice["verses"], ensure_ascii=False).replace("<", r"\u003c")
(root / "pitch.html").write_text(template.replace("__VERSES__", lyrics), encoding="utf-8")
(root / "sitemap.xml").write_text(
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    + "".join(
        "<url><loc>" + base + name + "</loc></url>"
        for name in ["", "project.html", "pitch.html"]
        + [v["page"] for s in songs for v in [s, *audio_versions(s)]]
    )
    + "</urlset>"
)
