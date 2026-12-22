import re
from pathlib import Path

from catalog import BASE, FONTS, catalog
from reportlab.graphics.barcode import qrencoder as qr
from reportlab.lib.colors import HexColor as col
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

W, H = A4
pdf = Path("songbook.pdf")
data = catalog()
for song in data:
    song["url"] = BASE + song["page"]
for nick, name in {
    "R": "LibreBaskerville-Regular",
    "I": "LibreBaskerville-Italic",
    "B": "LibreBaskerville-Bold",
    "S": "DMSans-Regular",
    "M": "DMSans-Medium",
    "D": "DMSans-Bold",
}.items():
    fm.registerFont(TTFont(nick, str(FONTS / (name + ".ttf"))))
c = canvas.Canvas(
    str(pdf), pagesize=A4, pageCompression=1, invariant=1, initialFontName="S"
)
c.setCreator("Konkani Songbook")
c.setTitle("Konkani Songbook | Love Songs & Wedding Toasts")
c.setAuthor("Konkani Songbook")
c.setSubject("Roman Konkani lyrics, with links to the recordings")
ink = "#152D46"
blue = "#144679"
navy = "#0D325B"
teal = "#166461"
pale = "#B5D8D3"
sky = "#6FA5B9"
orange = "#B64A27"
rust = "#A44124"
gold = "#D49A46"
cream = "#FFFCF4"
light = "#D7DFD9"
gray = "#4E6067"
white = "#FFFFFF"


def fill(h):
    c.setFillColor(col(h))


def stroke(h, w=0.6):
    c.setStrokeColor(col(h))
    c.setLineWidth(w)


def line(x, y, u, v, h, w=0.6):
    stroke(h, w)
    c.line(x, y, u, v)


def circle(x, y, r, h):
    fill(h)
    c.circle(x, y, r, fill=1, stroke=0)


def path(points, h=None, b=None, w=1):
    p = c.beginPath()
    p.moveTo(*points[0])
    for point in points[1:]:
        if len(point) == 2:
            p.lineTo(*point)
        else:
            p.curveTo(*point)
    if h:
        p.close()
        fill(h)
    if b:
        stroke(b, w)
    c.drawPath(p, fill=int(h != None), stroke=int(b != None))


def txt(x, y, s, font="S", size=10, color=ink, anchor="l", space=0):
    width = fm.stringWidth(s, font, size) + (len(s) - 1) * space
    if anchor == "c":
        x -= width / 2
    elif anchor == "r":
        x -= width
    assert x >= 0 and x + width < W + 0.1, (s, x, width)
    fill(color)
    t = c.beginText(x, y)
    t.setFont(font, size)
    t.setCharSpace(space)
    t.textOut(s)
    t.setCharSpace(0)
    c.drawText(t)
    return width


def leaf(x, y, a, l, w, h):
    c.saveState()
    c.translate(x, y)
    c.rotate(a)
    path(
        [
            (0, 0),
            (0.28 * l, w, 0.71 * l, w, l, 0),
            (0.63 * l, -0.71 * w, 0.23 * l, -0.63 * w, 0, 0),
        ],
        h,
    )
    c.restoreState()


def flower(x, y, r, main=orange, center=gold, n=8):
    c.saveState()
    c.translate(x, y)
    for k in range(n):
        c.rotate(360 / n)
        leaf(0, 0, 0, r, r * 0.27, main)
    circle(0, 0, r * 0.3, cream)
    circle(0, 0, r * 0.2, center)
    c.restoreState()


def tile(x, y, size, flip=0):
    c.saveState()
    c.translate(x, y)
    c.scale(size / 100, size / 100)
    c.translate(50, 50)
    fill(blue if flip else navy)
    c.rect(-50, -50, 100, 100, stroke=0, fill=1)
    for i in range(4):
        c.rotate(90)
        path([(0, 0), (0, 19, -17, 27, 0, 49), (17, 27, 0, 19, 0, 0)], pale)
        leaf(0, 14, 90, 28, 5.5, teal if flip else blue)
        circle(0, 49, 3.1, gold)
        path(
            [
                (5, 5),
                (23, 8, 40, 17, 50, 37),
                (50, 50),
                (37, 50),
                (17, 40, 8, 23, 5, 5),
            ],
            sky,
        )
        path(
            [
                (10, 10),
                (28, 23, 24, 43, 50, 47),
                (50, 50),
                (47, 50),
                (43, 24, 23, 28, 10, 10),
            ],
            cream,
        )
        leaf(13, 13, 45, 38, 7.5, navy)
        leaf(21, 21, 45, 22, 4, gold if flip else pale)
        circle(28, 10, 2.3, cream)
        circle(10, 28, 2.3, cream)
        circle(49, 49, 8, navy)
        circle(49, 49, 5, orange)
        circle(49, 49, 2.5, gold)
    circle(0, 0, 17, navy)
    flower(0, 0, 16, cream, gold, 8)
    circle(0, 0, 4.2, orange)
    circle(0, 0, 2.3, gold)
    c.restoreState()


def sprig(x, y, scale=1):
    c.saveState()
    c.translate(x, y)
    c.scale(scale, scale)
    for d in [-1, 1]:
        c.saveState()
        c.scale(d, 1)
        path([(0, 0), (26, -8, 56, -2, 87, 16)], None, teal, 1.2)
        for xx, yy, a, l in [
            (12, -2, 48, 19),
            (18, -2, -40, 20),
            (33, -2, 60, 21),
            (42, 0, -26, 24),
            (54, 3, 65, 19),
            (68, 8, -12, 19),
            (75, 10, 52, 15),
        ]:
            leaf(xx, yy, a, l, l * 0.23, teal if a > 0 else sky)
        flower(89, 17, 7, orange, gold, 6)
        circle(63, 20, 2.5, gold)
        c.restoreState()
    flower(0, 0, 13, orange, gold)
    c.restoreState()


def dove(x, y, d):
    c.saveState()
    c.translate(x, y)
    c.scale(d, 1)
    path(
        [
            (-25, -5),
            (-43, 2, -64, -4, -85, -19),
            (-61, -15),
            (-78, -36),
            (-43, -23, -26, -16, -25, -5),
        ],
        blue,
    )
    path(
        [
            (-38, -11),
            (-24, -2, -5, 11, 16, 12),
            (28, 15, 29, 32, 44, 32),
            (52, 32, 56, 25, 56, 19),
            (45, 18, 44, 9, 40, 3),
            (24, -19, 2, -25, -38, -11),
        ],
        navy,
    )
    path([(55, 24), (69, 21), (55, 18)], orange)
    circle(48, 25, 2.1, cream)
    path(
        [
            (7, -1),
            (-21, -2, -53, 17, -69, 63),
            (-50, 42, -30, 44, -12, 32),
            (2, 23, 11, 13, 7, -1),
        ],
        blue,
    )
    path([(-8, 0), (-30, 6, -49, 22, -59, 45), (-39, 24, -24, 25, -8, 0)], sky)
    path([(-1, 4), (-14, 18, -27, 25, -46, 34), (-24, 28, -9, 25, -1, 4)], pale)
    path([(25, 8), (20, 1, 11, -9, -13, -12), (6, -15, 23, -6, 25, 8)], pale)
    c.restoreState()


def frame(x, y, w, h, step, colour, pen=None, lw=1):
    p = c.beginPath()
    p.moveTo(x + step, y)
    p.lineTo(x + w - step, y)
    p.curveTo(
        x + w - step, y + 0.56 * step, x + w - 0.56 * step, y + step, x + w, y + step
    )
    p.lineTo(x + w, y + h - step)
    p.curveTo(
        x + w - 0.56 * step,
        y + h - step,
        x + w - step,
        y + h - 0.56 * step,
        x + w - step,
        y + h,
    )
    p.lineTo(x + step, y + h)
    p.curveTo(
        x + step, y + h - 0.56 * step, x + 0.56 * step, y + h - step, x, y + h - step
    )
    p.lineTo(x, y + step)
    p.curveTo(x + 0.56 * step, y + step, x + step, y + 0.56 * step, x + step, y)
    p.close()
    if colour:
        fill(colour)
    if pen:
        stroke(pen, lw)
    c.drawPath(p, fill=int(bool(colour)), stroke=int(bool(pen)))


def page(bg=cream):
    fill(bg)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setLineCap(1)
    c.setLineJoin(1)


def center(y, s, font="R", size=12, color=ink, space=0):
    txt(W / 2, y, s, font, size, color, "c", space)


def cover():
    page(navy)
    c.bookmarkPage("cover")
    grid = W / 7
    for i in range(7):
        for j in range(10):
            tile(i * grid, (H - grid * 10) / 2 + j * grid, grid + 0.05, (i + j) % 2)
    for m, hue, pen, weight in [
        (62, cream, navy, 2.6),
        (70, None, gold, 1.2),
        (75, None, navy, 0.65),
    ]:
        frame(m, m, W - 2 * m, H - 2 * m, 35 - (m - 62) * 0.65, hue, pen, weight)
    center(713, "LOVE SONGS & WEDDING TOASTS", "D", 10.5, teal, 2.05)
    dove(W / 2 - 69, 600, 1)
    dove(W / 2 + 69, 600, -1)
    sprig(W / 2, 564, 0.79)
    path(
        [(W / 2 - 3, 621), (W / 2 - 18, 646, W / 2 + 18, 646, W / 2 + 3, 621)],
        None,
        teal,
        1.2,
    )
    flower(W / 2, 644, 13.5, orange, gold)
    leaf(W / 2 - 3, 631, 150, 14, 4, teal)
    leaf(W / 2 + 3, 631, 30, 14, 4, teal)
    center(440, "Konkani", "R", 77, navy)
    center(354, "Songbook", "I", 73, navy)
    for d in [-1, 1]:
        line(W / 2 + 16 * d, 299, W / 2 + 94 * d, 299, gold, 1)
    flower(W / 2, 299, 9, orange, gold, 8)
    center(233, "Roman Konkani lyrics", "R", 16.5, blue)
    sprig(W / 2, 144, 1.14)
    c.linkRect("", "contents", (65, 65, W - 65, H - 65), relative=0, thickness=0)
    c.showPage()


def bottom(num):
    line(48, 56, W - 48, 56, light, 0.8)
    txt(48, 31, "CONTENTS", "D", 8.8, blue, space=1.3)
    c.linkRect("", "contents", (42, 22, 130, 49), relative=0, thickness=0)
    flower(W / 2, 34, 8, teal, gold)
    txt(W - 48, 30, str(num).zfill(2), "M", 11, ink, "r")


def qrcode(x, y, size, url):
    q = qr.QRCode(None, qr.QRErrorCorrectLevel.M)
    q.addData(url)
    q.make()
    n = q.getModuleCount()
    u = size / (n + 8)
    fill(white)
    c.rect(x, y, size, size, fill=1, stroke=0)
    fill(navy)
    p = c.beginPath()
    for j in range(n):
        for i in range(n):
            if q.isDark(j, i):
                p.rect(x + (i + 4) * u, y + (n + 3 - j) * u, u + 0.04, u + 0.04)
    c.drawPath(p, fill=1, stroke=0)
    c.linkURL(url, (x, y, x + size, y + size), relative=0, thickness=0)


def prepare():
    for k, s in enumerate(data, 1):
        blocks = s["verses"]
        # Split the two long stanzas in the last toast for the illustrated edition.
        if s["id"] == 8 and list(map(len, blocks)) == [8, 8, 16, 8, 16]:
            blocks = blocks[:2] + [
                blocks[2][:8],
                blocks[2][8:],
                blocks[3],
                blocks[4][:8],
                blocks[4][8:],
            ]
        # Prefer the fewest pages, then the most even distribution of verses.
        plans = [(0, 0, [])]
        for end in range(1, len(blocks) + 1):
            choices = []
            for start in range(end):
                lines = sum(map(len, blocks[start:end]))
                if lines <= 32:
                    count, cost, parts = plans[start]
                    choices.append(
                        (count + 1, cost + lines**2, parts + [blocks[start:end]])
                    )
            if not choices:
                raise ValueError("Split a long verse in " + s["title"])
            plans.append(min(choices, key=lambda item: item[:2]))
        s["parts"] = plans[-1][2]
        s["start_page"] = 3 + sum(len(prev["parts"]) for prev in data[: k - 1])
        s["person"] = s["artist"]
        s["dur"] = s["duration"]


def mm(sec):
    return f"{int(sec) // 60:02d}:{int(sec) % 60:02d}"


def contents():
    page()
    c.bookmarkPage("contents")
    c.addOutlineEntry("Contents", "contents", 0)
    tile(48, H - 76, 38, 1)
    txt(100, H - 61, "KONKANI SONGBOOK", "D", 10, blue, space=1.7)
    txt(48, H - 145, "Contents", "R", 41, navy)
    sprig(W - 112, H - 136, 0.61)
    y = H - 184
    for xx, ss, al in [(48, "SONG", "l"), (450, "LENGTH", "r"), (W - 48, "PAGE", "r")]:
        txt(xx, y, ss, "D", 8.5, teal, al, 1.3)
    y -= 14
    for i, s in enumerate(data, 1):
        line(48, y, W - 48, y, light, 0.7)
        txt(48, y - 26, f"{i:02d}", "M", 11, rust)
        txt(86, y - 23, s["title"], "R", 16.2, ink)
        txt(86, y - 40, s["person"], "S", 10.7, gray)
        txt(450, y - 30, mm(round(s["dur"])), "M", 10.8, gray, "r")
        txt(W - 48, y - 30, f"{s['start_page']:02d}", "D", 13, blue, "r")
        c.linkRect("", f"song{i}", (48, y - 53, W - 48, y), relative=0, thickness=0)
        y -= 53
    line(48, y, W - 48, y, light, 0.7)
    txt(48, y - 28, "Reading the lyrics", "B", 11.8, teal)
    for j, ss in enumerate(
        [
            "Songs 1 and 2 use on-screen lyrics and a video description. Other transcriptions are provisional.",
            "Italics flag uncertain lines. The mark [ … ] indicates unclear words.",
            "Select a title to open its lyrics. Select a time to play the recording at that approximate point.",
        ]
    ):
        txt(48, y - 47 - j * 15, ss, "S", 10.6, ink)
    line(48, 56, W - 48, 56, light, 0.8)
    flower(W / 2, 34, 8, teal, gold)
    txt(W - 48, 30, "02", "M", 11, ink, "r")
    c.showPage()


def songpage(i, s, j, blocks):
    page()
    total = len(s["parts"])
    n = s["start_page"] + j
    if j == 0:
        c.bookmarkPage(f"song{i}")
        c.addOutlineEntry(f"{i:02d}   {s['title']}", f"song{i}", 0)
    tile(48, H - 68, 32, i % 2)
    txt(92, H - 56, f"SONG   {i:02d}", "D", 9.6, blue, space=1.45)
    if total > 1:
        txt(181, H - 56, f"PART   {j + 1} / {total}", "D", 9, teal, space=1.05)
    qrcode(W - 111, H - 100, 66, s["url"])
    txt(W - 78, H - 109, "LISTEN", "D", 7.7, blue, "c", 1.25)
    c.linkURL(s["url"], (W - 115, H - 117, W - 42, H - 99), thickness=0)
    txt(48, H - 111, s["title"], "R", 30.7, navy)
    txt(49, H - 135, s["credit"], "M", 11.6, teal)
    line(48, H - 153, W - 48, H - 153, light, 0.8)
    notice = {
        1: "Lyrics from the video",
        2: "Lyrics from the video description",
        3: "Revised by ear",
    }.get(i, "Partial transcription")
    txt(48, H - 172, notice.upper(), "D", 8.4, rust, space=1.05)
    if i == 3:
        txt(W - 48, H - 172, "Italics indicate uncertain words", "M", 9.4, gray, "r")
    elif i > 3:
        txt(W - 48, H - 172, "[ … ]  Unclear words", "M", 9.4, gray, "r")
    else:
        txt(W - 48, H - 172, "Repeated passages included", "M", 9.4, gray, "r")
    num = sum(map(len, blocks))
    gaps = len(blocks) - 1
    fsize = min(
        13.3 if num <= 25 else 12.1,
        (W - 48 - 102)
        / max(
            fm.stringWidth(words, "I" if flags else "R", 1)
            for b in blocks
            for t, words, *flags in b
        ),
    )
    gap = 12 if num < 26 else 8
    leading = min(22.4, (H - 208 - 85 - gap * gaps) / (num - 1))
    y = H - 206
    if fsize < 10 or leading < fsize * 1.1:
        raise ValueError("Review line wrapping in " + s["title"])
    for block in blocks:
        for time, words, *flags in block:
            url = s["url"] + "#t=" + str(time)
            txt(81, y + 1, mm(time), "M", 9.1, teal, "r")
            c.linkURL(url, (44, y - 3.5, W - 48, y + 10), thickness=0)
            x = 101
            for token in re.split(r"(\[ … \])", words):
                if not token:
                    continue
                x += txt(
                    x,
                    y,
                    token,
                    "I" if flags else "R",
                    fsize,
                    rust if token == "[ … ]" else ink,
                )
            assert x <= W - 47 and y >= 81, (i, j, words, x, y)
            y -= leading
        y -= gap
    bottom(n)
    c.showPage()


prepare()
cover()
contents()
for i, s in enumerate(data, 1):
    for j, b in enumerate(s["parts"]):
        songpage(i, s, j, b)
c.save()
