"""Check the files served by Pages, including what an AI sees without JavaScript."""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree

from catalog import BASE, audio_versions, catalog, playback_url
from pypdf import PdfReader


class Reader(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links = []
        self.rows = []
        self.text = None
        self.feed(Path(path).read_text(encoding="utf-8"))
        self.close()
        for href in self.links:
            url = urlsplit(href)
            if not url.scheme and url.path:
                assert Path(url.path).exists(), (path, href)
        for link in [
            "CONTEXT.md",
            "project.html",
            "songs.json",
            "print.pdf",
            "songbook.pdf",
        ]:
            assert link in self.links, (path, link)

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        for name in ("href", "src", "data-src"):
            if name in attrs:
                self.links.append(attrs[name])
        if "data-sec" in attrs:
            self.rows.append([int(attrs["data-sec"]), attrs["href"], ""])
        if attrs.get("class") == "lyric":
            self.text = True

    def handle_data(self, data):
        if self.text:
            self.rows[-1][2] += data

    def handle_endtag(self, tag):
        if tag == "span":
            self.text = None


def compact(text):
    return "".join(text.split())


songs = catalog()
home = Reader("index.html")
Reader("project.html")
pages = {n.text for n in ElementTree.parse("sitemap.xml").findall(".//{*}loc")}
book = PdfReader("songbook.pdf")
printed = PdfReader("print.pdf")
single = PdfReader("dees-udelo-vortho-print.pdf")
assert len(printed.pages) == len(songs) and len(single.pages) == 1
urls = [
    str(a.get_object()["/A"]["/URI"])
    for page in book.pages
    for a in page.get("/Annots", [])
    if "/A" in a.get_object() and "/URI" in a.get_object()["/A"]
]
times = []
for s, page in zip(songs, printed.pages, strict=True):
    name = s["page"]
    assert name in home.links and BASE + name in pages
    rows = [r for v in s["verses"] for r in v]
    expected = [
        [sec, s["media"] + "#t=" + str(sec), text] for sec, text, *flags in rows
    ]
    reader = Reader(name)
    assert reader.rows == expected, name
    if "alternate" in s:
        tracks = list(audio_versions(s))
        tabs = {name, *(track["page"] for track in tracks)}
        assert tabs.issubset(reader.links)
        for track in tracks:
            other = Reader(track["page"])
            assert tabs.issubset(other.links) and BASE + track["page"] in pages
            src = playback_url(track)
            assert src in other.links
            assert other.rows == [
                [t, src + "#t=" + str(t), text]
                for verse in s["alternate"]["verses"]
                for t, text, *flags in verse
            ]
    times.extend(BASE + name + "#t=" + str(r[0]) for r in rows)
    assert compact(page.extract_text()) == compact(
        s["title"] + "".join(r[1] for r in rows)
    ), name
    colors = [
        tuple(map(float, args))
        for args, op in page.get_contents().operations
        if op in (b"k", b"rg", b"g", b"K", b"RG", b"G")
    ]
    assert colors == [(1, 0.84, 0, 0)], name
    if s["id"] == 2:
        assert single.pages[0].extract_text() == page.extract_text()
assert times == [url for url in urls if "#t=" in url]
print(
    f"Verified {len(songs)} songs, {len(times)} timed lines, all local links and both PDF editions."
)
