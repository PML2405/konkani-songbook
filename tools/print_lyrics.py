import re
from pathlib import Path

from catalog import FONTS, catalog
from pypdf import PdfReader, PdfWriter
from reportlab.lib.colors import CMYKColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

out = Path("print.pdf")
songs = catalog()
for name, file in [
    ("Text", "DMSans-Medium.ttf"),
    ("Approx", "DMSans-MediumItalic.ttf"),
    ("Title", "LibreBaskerville-Bold.ttf"),
]:
    pdfmetrics.registerFont(TTFont(name, str(FONTS / file)))
W, H = A4
c = canvas.Canvas(
    str(out), pagesize=A4, invariant=1, enforceColorSpace="CMYK", initialFontName="Text"
)
c.setTitle("Konkani Lyrics")
c.setAuthor("Konkani Songbook")
blue = CMYKColor(1, 0.84, 0, 0)


def width(t):
    return pdfmetrics.stringWidth(t, "Text", size)


def wrap(t, limit):
    if width(t) <= limit:
        return [(0, t)]
    words = re.findall(r"\[ … \]|\S+", t)
    pairs = [(" ".join(words[:k]), " ".join(words[k:])) for k in range(1, len(words))]
    choices = [(a, b) for a, b in pairs if width(a) <= limit and width(b) + 10 <= limit]
    if not choices:
        return [(0, t)]
    a, b = min(choices, key=lambda ab: abs(width(ab[0]) - 1.42 * width(ab[1])))
    return [(0, a), (10, b)]


for n, s in enumerate(songs, 1):
    blocks = [[(r[1], len(r) > 2) for r in verse] for verse in s["verses"]]
    duet = s["id"] == 2
    if (
        duet
        and len(blocks) > 6
        and len(blocks[6]) == 6
        and all(t.startswith(("La ", "Ye ")) for t, _ in blocks[6])
    ):
        chant = blocks[6]
        blocks[6] = [
            ("   ".join(t for t, _ in chant[i : i + 2]), False) for i in range(0, 6, 2)
        ]
    title = s["title"]
    c.bookmarkPage(str(n))
    c.addOutlineEntry(title, str(n))
    c.setFillColor(blue)
    c.setFont("Title", 25)
    c.drawCentredString(W / 2, H - 60, title)
    double = sum(map(len, blocks)) > 44
    limit = (W - 68 - 24) / 2 if double else W - 78
    cap = 14 if double else 16
    for tenth in range(cap * 10, 89, -1):
        size = tenth / 10
        stanzas = [
            [(dx, t, flag) for lyric, flag in stanza for dx, t in wrap(lyric, limit)]
            for stanza in blocks
        ]
        if any(width(t) + dx > limit for stanza in stanzas for dx, t, _ in stanza):
            continue

        def units(col):
            return sum(map(len, col)) - 1 + (len(col) - 1) * 0.55

        if double:
            split = min(
                range(1, len(stanzas)),
                key=lambda i: max(units(stanzas[:i]), units(stanzas[i:])),
            )
            cols = [stanzas[:split], stanzas[split:]]
        else:
            cols = [stanzas]
        lead = min(
            1.55 * size if duet else 1.45 * size, (H - 98 - 44) / max(map(units, cols))
        )
        if lead >= 1.21 * size:
            break
    else:
        raise ValueError("Adjust print layout for " + title)
    print(n, title, size, round(lead, 1), [sum(map(len, z)) for z in cols])
    c.setFont("Text", size)
    for idx, col in enumerate(cols):
        widest = max(width(t) + dx for stanza in col for dx, t, _ in stanza)
        left = 34 + idx * (limit + 24) if double else (W - widest) / 2
        y = H - 98
        if duet and len(col) > 1:
            gap = (H - 98 - 44 - lead * (sum(map(len, col)) - 1)) / (len(col) - 1)
        for stanza in col:
            for dx, t, uncertain in stanza:
                assert y >= 43 and left + dx + width(t) < W - 33
                c.setFont("Approx" if uncertain else "Text", size)
                c.drawString(left + dx, y, t)
                y -= lead
            y -= gap if duet and len(col) > 1 else lead * 0.55
    c.showPage()
c.save()

pdf = PdfReader(out)
writer = PdfWriter()
duet_page = next(i for i, s in enumerate(songs) if s["id"] == 2)
writer.add_page(pdf.pages[duet_page])
writer.write("dees-udelo-vortho-print.pdf")
