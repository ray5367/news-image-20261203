#!/usr/bin/env python3
"""Draw entry.png: a newspaper front page summing up 3 December 2026.

All artwork is drawn with PIL shapes only. No photos, no copied art,
no network. Output is a fixed 1024x1024 PNG.

Layout budget (y): masthead 10-222, lead 236-446, row 1 462-688,
row 2 704-904, footer 918-1012. Each story cell keeps its icon in the
kicker row (top-right) so nothing runs past its divider rule.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (248, 244, 233)
INK = (17, 17, 17)
RED = (176, 30, 36)
BLUE = (27, 58, 107)
GOLD = (196, 154, 43)
GREY = (90, 86, 76)
DARKRED = (120, 18, 24)

F = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(F + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, width):
    lines = []
    for para in text.split("\n"):
        words = para.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for w in words[1:]:
            trial = cur + " " + w
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, width, fill=INK, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.32)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, x1, y, width=3, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def headline(draw, x, y, text, size, width, fill=INK):
    return draw_wrapped(draw, x, y, text, SERIF_B(size), width, fill=fill,
                        leading=int(size * 1.08))


def body(draw, x, y, text, width, size=18):
    return draw_wrapped(draw, x, y, text, SANS(size), width, fill=INK,
                        leading=int(size * 1.32))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)

    # ---- Masthead ----
    d.text((W // 2, 26), "THE WORLD", font=SERIF_B(96), fill=INK,
           anchor="ma")
    d.text((W // 2, 128), "THE DAY IN ONE PAGE", font=SANS_B(17),
           fill=GREY, anchor="ma")
    rule(d, 36, W - 36, 158, width=4)
    # Date band: the most important line on the page
    d.rectangle([36, 166, W - 36, 222], fill=DARKRED)
    d.text((W // 2, 174), "THURSDAY, 3 DECEMBER 2026", font=SERIF_B(40),
           fill=(255, 255, 255), anchor="ma")

    # ---- Lead story: Kim in Beijing ----
    y = 236
    d.text((36, y), "LEAD  •  CHINA — NORTH KOREA", font=SANS_B(17),
           fill=RED)
    y = headline(d, 36, y + 26, "KIM IN BEIJING", 50, 640)
    y = body(d, 36, y + 6,
             "Kim Jong Un is in Beijing on his first state visit to "
             "China, arriving by armoured train on 1 December.",
             640, size=20)
    body(d, 36, y + 2,
         "Xi Jinping pledged “unwavering support” — the first state "
         "visit to China by a North Korean leader since 1982.",
         640, size=20)
    # Drawn illustration: armoured train + two flags, right of lead
    # text. Flags sit below the date band (band ends y=222).
    tx, ty = 700, 272
    d.line([(tx + 30, ty - 34), (tx + 30, ty)], fill=INK, width=4)
    d.rectangle([tx + 30, ty - 34, tx + 92, ty - 8], fill=RED)
    for sx, sy in [(44, -28), (58, -22), (52, -14)]:
        d.text((tx + sx, ty + sy), "*", font=SANS_B(13), fill=GOLD)
    d.line([(tx + 210, ty - 34), (tx + 210, ty)], fill=INK, width=4)
    d.rectangle([tx + 210, ty - 34, tx + 272, ty - 8], fill=(255, 255, 255),
                outline=INK, width=2)
    d.polygon([(tx + 210, ty - 34), (tx + 272, ty - 34),
               (tx + 272, ty - 21), (tx + 210, ty - 21)], fill=RED)
    d.polygon([(tx + 210, ty - 21), (tx + 272, ty - 21),
               (tx + 272, ty - 8), (tx + 210, ty - 8)], fill=BLUE)
    d.ellipse([tx + 234, ty - 28, tx + 248, ty - 14], fill=RED)
    d.rectangle([tx, ty, tx + 288, ty + 138], fill=BLUE)
    d.rectangle([tx, ty, tx + 288, ty + 30], fill=(30, 70, 130))
    for i in range(5):
        wx = tx + 18 + i * 54
        d.rectangle([wx, ty + 46, wx + 38, ty + 82], fill=(210, 225, 245))
    d.rectangle([tx, ty + 102, tx + 288, ty + 138], fill=(16, 34, 66))
    for i in range(6):
        cx = tx + 26 + i * 46
        d.ellipse([cx, ty + 118, cx + 22, ty + 138], fill=(20, 20, 20))
        d.ellipse([cx + 5, ty + 123, cx + 17, ty + 135], fill=(150, 150, 150))
    d.text((tx + 8, ty + 144), "Kim arrives by armoured train.",
           font=SANS(15), fill=GREY)
    rule(d, 36, W - 36, 448, width=2)

    # ---- Middle rows: two stories per row ----
    # Each cell: kicker left + compact icon top-right (48 px tall),
    # headline, then at most 4 lines of body at 18 px.
    col_w = 462
    x0, x1 = 36, 526

    def story(x, y, kick, head, text, icon):
        d.text((x, y), kick, font=SANS_B(17), fill=RED)
        icon(x + col_w - 176, y - 6)
        yy = headline(d, x, y + 56, head, 29, col_w)
        body(d, x, yy + 4, text, col_w, size=18)

    def icon_docs(x, y):
        d.rectangle([x, y + 4, x + 34, y + 34], fill=(255, 255, 255),
                    outline=INK, width=2)
        d.rectangle([x + 8, y + 10, x + 42, y + 40], fill=(255, 255, 255),
                    outline=INK, width=2)
        for ly in (18, 25, 32):
            d.line([(x + 14, y + ly), (x + 36, y + ly)], fill=INK, width=2)
        d.text((x + 52, y + 2), "419–4", font=SANS_B(21), fill=RED)
        d.text((x + 52, y + 28), "in the House", font=SANS(14), fill=GREY)

    def icon_gavel(x, y):
        d.line([(x + 22, y + 6), (x + 22, y + 42)], fill=INK, width=3)
        d.line([(x + 2, y + 12), (x + 42, y + 12)], fill=INK, width=3)
        d.polygon([(x + 2, y + 12), (x + 12, y + 34), (x - 6, y + 34)],
                  outline=INK, width=2)
        d.polygon([(x + 42, y + 12), (x + 52, y + 34), (x + 32, y + 34)],
                  outline=INK, width=2)
        d.ellipse([x + 18, y + 2, x + 26, y + 10], fill=GOLD)
        d.text((x + 58, y + 2), "DIVIDED", font=SANS_B(20), fill=BLUE)
        d.text((x + 58, y + 28), "no ruling yet", font=SANS(14), fill=GREY)

    def icon_flame(x, y):
        d.rectangle([x, y + 26, x + 44, y + 44], fill=BLUE)
        for bx in (3, 16, 29):
            d.rectangle([x + bx, y + 32, x + bx + 10, y + 38],
                        fill=(210, 225, 245))
        d.polygon([(x + 12, y + 28), (x + 20, y + 2), (x + 28, y + 18),
                   (x + 36, y + 6), (x + 40, y + 28)],
                  fill=(230, 90, 20))
        d.ellipse([x + 20, y + 16, x + 32, y + 28], fill=GOLD)
        d.text((x + 54, y + 2), "25 KILLED", font=SANS_B(20), fill=RED)
        d.text((x + 54, y + 28), "10 in Kyiv", font=SANS(14), fill=GREY)

    def icon_oil(x, y):
        d.rectangle([x + 2, y + 12, x + 38, y + 44], fill=(30, 30, 30))
        d.rectangle([x + 2, y + 19, x + 38, y + 24], fill=GOLD)
        d.rectangle([x + 2, y + 31, x + 38, y + 36], fill=GOLD)
        d.line([(x + 50, y + 40), (x + 50, y + 12)], fill=RED, width=4)
        d.polygon([(x + 41, y + 19), (x + 50, y + 4), (x + 59, y + 19)],
                  fill=RED)
        d.text((x + 66, y + 2), "ABOVE $96", font=SANS_B(20), fill=RED)
        d.text((x + 66, y + 28), "Brent crude", font=SANS(14), fill=GREY)

    story(x0, 462, "UNITED STATES",
          "EPSTEIN FILES BILL PASSES",
          "Congress passed the Epstein Files Transparency Act II — "
          "House 419–4 on 1 Dec, Senate unanimous on 2 Dec. "
          "Survivors and states could sue over withheld records; "
          "it goes to President Trump.", icon_docs)
    story(x1, 462, "UNITED STATES",
          "COURT SPLIT ON AR-15 BANS",
          "On 2 Dec the justices heard arguments on state bans on "
          "AR-15-style rifles, from Connecticut and Cook County, "
          "Illinois, and appeared divided. No ruling yet — one is "
          "expected by June 2027.", icon_gavel)
    rule(d, 36, W - 36, 690, width=2)

    story(x0, 706, "UKRAINE",
          "KYIV UNDER FIRE",
          "Russian attacks on 2 Dec killed at least 25 people across "
          "Ukraine, 10 in Kyiv. A drone damaged the German embassy "
          "near the National Opera. Marco Rubio warned the war risks "
          "spreading beyond Ukraine.", icon_flame)
    story(x1, 706, "ENERGY",
          "OIL TOPS $96 A BARREL",
          "Brent crude rose above $96 a barrel on 2 Dec after "
          "tankers struck mines in the Strait of Hormuz. Iran’s "
          "Revolutionary Guards said two more tankers hit mines on "
          "Tuesday night.", icon_oil)
    rule(d, 36, W - 36, 912, width=2)

    # ---- Footer: Also today ----
    fy = 920
    chip_w = d.textlength("ALSO TODAY", font=SANS_B(19)) + 18
    d.rectangle([30, fy - 4, 30 + chip_w, fy + 24], fill=INK)
    d.text((39, fy), "ALSO TODAY", font=SANS_B(19), fill=(255, 255, 255))
    fy += 34
    fcol = 300
    fx = [36, 356, 676]
    items = [
        "BOUGAINVILLE: PNG parliament voted 81–25 on 2 Dec against "
        "ratifying the 2019 independence vote (97.7% yes).",
        "NVIDIA: Jensen Huang faces a public Senate Banking hearing "
        "on 3 Dec, after an 11-hour closed House interview.",
        "SPOTIFY WRAPPED 2026 is out — Bad Bunny is the global top "
        "artist for a record fifth time.",
    ]
    for x, item in zip(fx, items):
        body(d, x, fy, item, fcol, size=14)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
