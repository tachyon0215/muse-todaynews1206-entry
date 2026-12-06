#!/usr/bin/env python3
"""Draw 'Today's News in One Image' for Sunday 6 December 2026 (UTC).

Renders three candidate layouts (A/B/C) so they can be compared against
the judging criteria; the chosen layout is written to entry.png.
All stories were reported on 6 Dec 2026 and cross-checked across at
least two independent outlets (see NOTES.md). No network, deterministic.
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
FD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

INK = (22, 22, 22)
PAPER = (250, 247, 238)
GREY = (84, 84, 84)
RED = (164, 22, 22)
RULE = (22, 22, 22)


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


LEAD = {
    "kicker": "CHINA  |  DISASTER  |  LEAD STORY",
    "head": ["Tunnel Fire in China", "Kills 26; Five Held"],
    "body": ("A semi-trailer caught fire near midnight in Fujian's Jikeng Tunnel, "
             "trapping 58 vehicles in smoke. Most of the 26 dead were bus "
             "passengers; 10 were injured and five people, including both "
             "drivers, were held by police."),
    "src": "Source: Xinhua / CCTV via CGTN & NHK World - 6 December 2026",
}

CARDS = [
    {"kicker": "GAZA", "head": "Israel Says Strike Killed Hamas Military Chief",
     "body": ("Israel said an overnight Gaza City strike killed Nafez Sabih, "
              "head of Hamas's military wing. Shifa Hospital said six died."),
     "src": "Reuters / AP - 6 Dec 2026"},
    {"kicker": "PAKISTAN", "head": "Mine Attack Kills 8 Hostages in Balochistan",
     "body": ("Gunmen stormed Barrick's Reko Diq mine: 8 killed, incl. 3 "
              "foreigners. Over 1,000 freed; all 7 attackers killed."),
     "src": "CNN / Al Jazeera / Dawn - 6 Dec 2026"},
    {"kicker": "STRAIT OF HORMUZ", "head": "U.S. Probes Friendly Fire in F-16 Loss",
     "body": ("Washington probes whether friendly fire downed an F-16 near "
              "Hormuz. A drone boat rescued the ejected pilot."),
     "src": "WSJ / CNN / Reuters - 6 Dec 2026"},
    {"kicker": "UKRAINE", "head": "Zaporizhzhia Plant Back on Grid Power",
     "body": ("Repairs under a ninth IAEA ceasefire reconnected the "
              "Ferosplavna-1 line, ending the run on diesel since Nov 25."),
     "src": "IAEA via Xinhua / Ukrinform - 6 Dec 2026"},
    {"kicker": "AUSTRALIA", "head": "Australia Braces for 40C+ Heat and Bushfire Bans",
     "body": ("A heatwave will push inland areas past 40C - 43C at Ouyen and 44-45C in northern "
              "South Australia. Total fire bans cover nine districts at extreme risk."),
     "src": "ABC News (Australia) - 6 Dec 2026"},
]


def masthead(d):
    d.rectangle([0, 0, W, 118], fill=INK)
    d.text((W // 2, 14), "THE SUNDAY GAZETTE", font=F(FS, 52), fill=PAPER, anchor="ma")
    d.text((W // 2, 80), "WORLD NEWS IN ONE PAGE  -  SUNDAY 6 DECEMBER 2026 (UTC)",
           font=F(FD, 21), fill=(255, 205, 90), anchor="ma")
    d.line([28, 130, W - 28, 130], fill=RULE, width=4)
    d.line([28, 137, W - 28, 137], fill=RULE, width=1)


def tunnel_scene(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(38, 42, 52))
    d.pieslice([x + 60, y + 10, x + w - 60, y + h + 60], 180, 360, fill=(12, 12, 16))
    d.rectangle([x + 60, y + h - 34, x + w - 60, y + h], fill=(70, 70, 74))
    for i in range(8):
        lx = x + 96 + i * 100
        d.rectangle([lx, y + h - 20, lx + 44, y + h - 14], fill=(240, 220, 120))
    # truck with flames
    tx, ty = x + 130, y + h - 70
    d.rectangle([tx, ty, tx + 140, ty + 40], fill=(196, 60, 30))
    d.rectangle([tx + 140, ty + 12, tx + 174, ty + 40], fill=(150, 44, 22))
    for fx, fh, col in [(tx + 26, 20, (255, 140, 30)), (tx + 62, 27, (255, 90, 20)),
                        (tx + 98, 18, (255, 170, 50))]:
        d.polygon([(fx, ty), (fx + 12, ty - fh), (fx + 24, ty)], fill=col)
    for wx in (tx + 22, tx + 116, tx + 152):
        d.ellipse([wx, ty + 34, wx + 20, ty + 54], fill=(8, 8, 8))
    # bus behind
    bx, by = x + w - 290, y + h - 66
    d.rectangle([bx, by, bx + 160, by + 38], fill=(52, 96, 160))
    for i in range(5):
        d.rectangle([bx + 10 + i * 30, by + 8, bx + 30 + i * 30, by + 22], fill=(210, 228, 245))
    for wx in (bx + 20, bx + 122):
        d.ellipse([wx, by + 32, wx + 20, by + 52], fill=(8, 8, 8))
    # smoke
    for sx, sy, r in [(tx + 250, y + 26, 26), (tx + 310, y + 18, 34), (tx + 370, y + 28, 24)]:
        d.ellipse([sx - r, sy - r // 2, sx + r, sy + r // 2], fill=(105, 105, 112))



def card(d, c, x, y, w, h, wide=False):
    d.rectangle([x, y, x + w, y + h], outline=RULE, width=2)
    if wide:
        d.text((x + 16, y + 10), c["kicker"], font=F(FD, 17), fill=RED)
        yy = y + 36
        for ln in wrap(d, c["head"], F(FD, 24), 430):
            d.text((x + 16, yy), ln, font=F(FD, 24), fill=INK)
            yy += 29
        byy = y + 36
        for ln in wrap(d, c["body"], F(FR, 19), w - 500):
            d.text((x + 478, byy), ln, font=F(FR, 19), fill=(40, 40, 40))
            byy += 25
        d.text((x + 16, y + h - 27), "Source: " + c["src"], font=F(FD, 16), fill=GREY)
        return
    d.text((x + 16, y + 10), c["kicker"], font=F(FD, 17), fill=RED)
    yy = y + 36
    hf = F(FD, 25)
    for ln in wrap(d, c["head"], hf, w - 32):
        d.text((x + 16, yy), ln, font=hf, fill=INK)
        yy += 30
    yy += 3
    bf = F(FR, 19)
    for ln in wrap(d, c["body"], bf, w - 32):
        d.text((x + 16, yy), ln, font=bf, fill=(40, 40, 40))
        yy += 25
    d.text((x + 16, y + h - 27), "Source: " + c["src"], font=F(FD, 16), fill=GREY)


def layout_a():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d)
    # lead block
    d.text((28, 148), LEAD["kicker"], font=F(FD, 20), fill=RED)
    yy = 176
    for ln in LEAD["head"]:
        d.text((28, yy), ln, font=F(FS, 44), fill=INK)
        yy += 50
    tunnel_scene(d, 28, 282, 968, 80)
    yy = 374
    for ln in wrap(d, LEAD["body"], F(FR, 20), 968):
        d.text((28, yy), ln, font=F(FR, 20), fill=(35, 35, 35))
        yy += 26
    d.text((28, yy + 1), LEAD["src"], font=F(FD, 17), fill=GREY)
    top = yy + 30
    d.line([28, top, W - 28, top], fill=RULE, width=3)
    # 2x2 grid + wide bottom strip (Australia, in-brief style)
    gy = top + 10
    gh = 196
    card(d, CARDS[0], 28, gy, 474, gh)
    card(d, CARDS[1], 522, gy, 474, gh)
    card(d, CARDS[2], 28, gy + gh + 10, 474, gh)
    card(d, CARDS[3], 522, gy + gh + 10, 474, gh)
    by = gy + 2 * gh + 20
    c = CARDS[4]
    d.rectangle([28, by, W - 28, by + 108], outline=RULE, width=2)
    d.text((44, by + 8), c["kicker"] + "  |  " + c["head"], font=F(FD, 20), fill=INK)
    syy = by + 38
    for ln in wrap(d, "Inland areas will top 40C - 43C at Ouyen, 44-45C in northern South "
                      "Australia; total fire bans in nine extreme-risk districts.",
                   F(FR, 18), 936):
        d.text((44, syy), ln, font=F(FR, 18), fill=(40, 40, 40))
        syy += 23
    d.text((44, by + 86), "Source: " + c["src"], font=F(FD, 15), fill=GREY)
    return img


def layout_b():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d)
    rows = [dict(kicker=LEAD["kicker"], head=" ".join(LEAD["head"]),
                 body=LEAD["body"], src=LEAD["src"].replace("Source: ", ""))] + CARDS
    y = 150
    for r in rows:
        card(d, r, 28, y, 968, 138)
        y += 148
    return img


def layout_c():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d)
    rows = [dict(kicker=LEAD["kicker"], head=" ".join(LEAD["head"]),
                 body=LEAD["body"][:260], src=LEAD["src"].replace("Source: ", ""))] + CARDS
    y = 150
    for i in range(3):
        card(d, rows[2 * i], 28, y, 474, 272)
        card(d, rows[2 * i + 1], 522, y, 474, 272)
        y += 284
    return img


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "A"
    out = sys.argv[2] if len(sys.argv) > 2 else "entry.png"
    img = {"A": layout_a, "B": layout_b, "C": layout_c}[which]()
    img.save(out)
    print(which, out, os.path.getsize(out))
