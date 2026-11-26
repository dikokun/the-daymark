#!/usr/bin/env python3
"""THE DAYMARK — one frame of Wednesday 25 November 2026.
Renders a 1024x1024 news poster to /output/entry.png (or $MAKEFUN_OUTPUT_DIR).
Deterministic: same bytes on every run.

v3 layout (art direction: Beastfarmer deepseek-v4.1-flash-uncensored):
heroes dominate by area and carry real generated illustrations
full-bleed with scrim text; stats rail + map + timeline merge into
ONE black telemetry band; the mid list drops its boxes — hairline
separators and one right-aligned figure column carry the rhythm."""
import os
import sys
import tempfile
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))


def _load_pillow():
    vdir = os.path.join(HERE, "vendor")
    for name in sorted(os.listdir(vdir)):
        if name.endswith(".whl"):
            dest = os.path.join(tempfile.mkdtemp(prefix="pil-"), "x")
            with zipfile.ZipFile(os.path.join(vdir, name)) as zf:
                zf.extractall(dest)
            sys.path.insert(0, dest)
            return
    raise RuntimeError("vendored Pillow wheel not found")


_load_pillow()
sys.path.insert(0, HERE)

from PIL import Image, ImageDraw, ImageFont, ImageEnhance
from slate import HEROES, MIDS, ALSO, REGION_COUNTS, TICKERS, RAIL, TIMELINE, DATE_CHECK, PINS

W = 1024
MARGIN = 24
CW = W - 2 * MARGIN  # 976 content width

PAPER = (246, 242, 233)
INK = (18, 20, 26)
COBALT = (23, 64, 178)
RED = (178, 30, 38)
GOLD = (196, 138, 20)
TEAL = (10, 118, 110)
GREY = (96, 100, 108)
LIGHT = (228, 222, 208)
WHITE = (255, 255, 255)

BASE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(BASE, "fonts")
ART = {"rocket": "art/hero-space.webp", "tariffs": "art/hero-port.webp", "blackout": "art/hero-blackout.webp"}
FOCAL = {"rocket": (0.5, 0.42), "tariffs": (0.5, 0.45), "blackout": (0.40, 0.72)}

_cache = {}
def F(name, size):
    key = (name, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(os.path.join(FD, name), size,
                                         layout_engine=ImageFont.Layout.BASIC)
    return _cache[key]

def serif(size): return F("NotoSerifDisplay-Black.ttf", size)
def serifb(size): return F("NotoSerifDisplay-Bold.ttf", size)
def arch(size, w=800):
    return F({700: "Archivo-700.ttf", 800: "Archivo-800.ttf", 900: "Archivo-900.ttf"}[w], size)
def inter(size, w=400):
    return F({400: "Inter-400.ttf", 500: "Inter-500.ttf", 600: "Inter-600.ttf", 700: "Inter-700.ttf"}[w], size)

def tw(d, s, f):
    b = d.textbbox((0, 0), s, font=f)
    return b[2] - b[0]

def wrap(d, s, f, width):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(d, t, f) <= width or not cur:
            cur = t
        else:
            lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def chip(d, x, y, label, color):
    f = arch(13, 800)
    wdt = tw(d, label, f) + 18
    d.rectangle([x, y, x + wdt, y + 18], fill=color)
    d.rectangle([x, y, x + 5, y + 18], fill=INK)
    d.text((x + 11, y + 2), label, font=f, fill=WHITE)
    return wdt

REGION_TICK = {"ASIA": COBALT, "EUROPE": (30, 110, 60), "MIDDLE EAST": (178, 84, 30),
               "AMERICAS": (110, 52, 160), "OCEANIA": TEAL, "AFRICA": GOLD, "GLOBAL": GREY}
CHIP_COL = {"CONFIRMED": (30, 110, 60), "REPORTED": COBALT, "OFFICIAL": (90, 60, 150), "CLAIM": RED}

def flag(img, x, y, code, w=26, h=17):
    """Simplified national flag plate, drawn with flat shapes at plate size."""
    f = Image.new("RGB", (w, h), PAPER)
    fd = ImageDraw.Draw(f)
    def H(stripes):
        yy = 0.0
        for i, (col, fr) in enumerate(stripes):
            y2 = h if i == len(stripes) - 1 else yy + fr * h
            fd.rectangle([0, int(yy), w, int(y2)], fill=col)
            yy = y2
    def disc(cx, cy, r, col):
        fd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    if code == "ES": H([((170, 21, 27), .25), ((241, 191, 0), .5), ((170, 21, 27), .25)])
    elif code == "RU": H([((255, 255, 255), 1/3), ((0, 57, 166), 1/3), ((213, 0, 50), 1/3)])
    elif code == "JO":
        H([((0, 0, 0), 1/3), ((255, 255, 255), 1/3), ((0, 122, 61), 1/3)])
        fd.polygon([(0, 0), (10, h / 2), (0, h)], fill=(206, 17, 38))
    elif code == "IQ": H([((206, 17, 38), 1/3), ((255, 255, 255), 1/3), ((0, 0, 0), 1/3)])
    elif code == "CO": H([((252, 209, 22), .5), ((0, 56, 147), .25), ((206, 17, 38), .25)])
    elif code == "SB":
        fd.rectangle([0, 0, w, h], fill=(0, 91, 172))
        fd.polygon([(0, h), (w, 0), (w, h)], fill=(0, 122, 61))
        fd.polygon([(0, h), (w, 0), (w, 5), (5, h)], fill=(249, 214, 0))
    elif code == "GB":
        fd.rectangle([0, 0, w, h], fill=(1, 33, 105))
        fd.rectangle([w/2 - 4, 0, w/2 + 4, h], fill=(255, 255, 255))
        fd.rectangle([0, h/2 - 4, w, h/2 + 4], fill=(255, 255, 255))
        fd.rectangle([w/2 - 2, 0, w/2 + 2, h], fill=(200, 16, 46))
        fd.rectangle([0, h/2 - 2, w, h/2 + 2], fill=(200, 16, 46))
    elif code == "BD":
        fd.rectangle([0, 0, w, h], fill=(0, 106, 78))
        disc(w/2 - 1, h/2, 5, (244, 42, 65))
    elif code == "KR":
        fd.rectangle([0, 0, w, h], fill=(255, 255, 255))
        fd.pieslice([w/2 - 4, h/2 - 4, w/2 + 4, h/2 + 4], 0, 180, fill=(0, 71, 160))
        fd.pieslice([w/2 - 4, h/2 - 4, w/2 + 4, h/2 + 4], 180, 360, fill=(205, 46, 58))
    elif code == "ID": H([((206, 17, 38), .5), ((255, 255, 255), .5)])
    elif code == "JP":
        fd.rectangle([0, 0, w, h], fill=(255, 255, 255))
        disc(w/2, h/2, 5, (188, 0, 45))
    elif code == "IN":
        H([((247, 147, 29), 1/3), ((255, 255, 255), 1/3), ((4, 106, 56), 1/3)])
        disc(w/2, h/2, 2, (6, 3, 141))
    elif code == "AU":
        fd.rectangle([0, 0, w, h], fill=(0, 43, 127))
        fd.rectangle([0, 0, 12, 8], fill=(1, 33, 105))
        fd.rectangle([5, 0, 7, 8], fill=(255, 255, 255)); fd.rectangle([0, 3, 12, 5], fill=(255, 255, 255))
        fd.rectangle([5, 0, 6, 8], fill=(200, 16, 46)); fd.rectangle([0, 3, 12, 4], fill=(200, 16, 46))
        for sx, sy in [(19, 4), (22, 9), (18, 13), (7, 12)]:
            disc(sx, sy, 1, (255, 255, 255))
    elif code == "ZA":
        H([((222, 56, 49), 1/3), ((255, 255, 255), 1/3), ((0, 20, 137), 1/3)])
        fd.polygon([(0, 0), (11, h/2), (0, h)], fill=(0, 119, 73))
        fd.rectangle([0, h/2 - 2, 14, h/2 + 2], fill=(0, 119, 73))
    elif code == "BG": H([((255, 255, 255), 1/3), ((0, 150, 110), 1/3), ((214, 38, 18), 1/3)])
    elif code == "CN":
        fd.rectangle([0, 0, w, h], fill=(238, 28, 37))
        disc(5, 4, 2, (255, 255, 0))
        for sx, sy in [(10, 2), (11, 5), (10, 8)]:
            disc(sx, sy, 1, (255, 255, 0))
    elif code == "SA":
        fd.rectangle([0, 0, w, h], fill=(0, 84, 48))
        fd.rectangle([4, 6, w - 4, 8], fill=(255, 255, 255))
        fd.rectangle([6, 11, w - 6, 12], fill=(255, 255, 255))
    elif code == "US":
        for i in range(7):
            fd.rectangle([0, i * h / 7, w, (i + 1) * h / 7], fill=(179, 34, 52) if i % 2 == 0 else (255, 255, 255))
        fd.rectangle([0, 0, 12, h * 4 / 7], fill=(10, 49, 97))
        for sx, sy in [(3, 2), (8, 2), (3, 6), (8, 6)]:
            disc(sx, sy, 1, (255, 255, 255))
    else:  # GL — globe mark for the global item
        fd.ellipse([4, 1, w - 4, h - 1], outline=COBALT, width=1)
        fd.ellipse([w/2 - 4, 1, w/2 + 4, h - 1], outline=COBALT, width=1)
        fd.line([4, h/2, w - 4, h/2], fill=COBALT)
    img.paste(f, (x, y))
    fd2 = ImageDraw.Draw(img)
    fd2.rectangle([x, y, x + w - 1, y + h - 1], outline=(130, 126, 116))

def cover(img, w, h, focal=(0.5, 0.5)):
    """Resize + crop img to fill w x h around the focal point."""
    sw, sh = img.size
    scale = max(w / sw, h / sh)
    nw, nh = int(sw * scale + 0.5), int(sh * scale + 0.5)
    r = img.resize((nw, nh), Image.LANCZOS)
    fx, fy = focal
    x0 = min(max(int(fx * nw - w / 2), 0), nw - w)
    y0 = min(max(int(fy * nh - h / 2), 0), nh - h)
    return r.crop((x0, y0, x0 + w, y0 + h))

def scrim(img, x, y, w, h, top_alpha=0):
    """Black gradient over the bottom h px of the box at (x, y)."""
    grad = Image.new("L", (1, h))
    for i in range(h):
        grad.putpixel((0, i), int(215 * (i / max(h - 1, 1)) ** 1.4 + top_alpha))
    grad = grad.resize((w, h))
    black = Image.new("RGB", (w, h), (6, 8, 14))
    img.paste(black, (x, y), grad)

def hero_a(d, img, hero, x, y, w, h):
    art = Image.open(os.path.join(BASE, ART[hero["scene"]])).convert("RGB")
    img.paste(cover(art, w, h, FOCAL[hero["scene"]]), (x, y))
    d.rectangle([x, y, x + w, y + 22], fill=REGION_TICK[hero["region"]])
    d.text((x + 10, y + 3), f"{hero['n']:02d}", font=arch(16, 900), fill=WHITE)
    d.text((x + 52, y + 5), f"{hero['region']} · {hero['field']}", font=arch(12, 800), fill=WHITE)
    cw_ = tw(d, hero["chip"], arch(13, 800)) + 18
    chip(d, x + w - cw_ - 6, y + 2, hero["chip"], CHIP_COL.get(hero["chip"], GREY))
    scrim(img, x, y + h - 148, w, 148)
    ty = y + h - 138
    bf = arch(14, 900)
    bw_ = tw(d, hero["banner"], bf) + 16
    d.rectangle([x + 12, ty, x + 12 + bw_, ty + 20], fill=RED)
    d.text((x + 20, ty + 3), hero["banner"], font=bf, fill=WHITE)
    ty += 27
    head_lines = wrap(d, hero["head"], arch(23, 900), w - 24)
    if len(head_lines) > 3:
        raise SystemExit(f"hero {hero['n']}: headline wraps to {len(head_lines)} lines — shorten it in slate.py")
    for ln in head_lines:
        d.text((x + 12, ty), ln, font=arch(23, 900), fill=WHITE); ty += 27
    deck_lines = wrap(d, hero["deck"], inter(12, 400), w - 24)
    if len(deck_lines) > 2:
        raise SystemExit(f"hero {hero['n']}: deck wraps to {len(deck_lines)} lines — shorten it in slate.py")
    for ln in deck_lines:
        d.text((x + 12, ty + 2), ln, font=inter(12, 400), fill=(214, 220, 232)); ty += 16

def hero_bc(d, img, hero, x, y, w, h):
    art = Image.open(os.path.join(BASE, ART[hero["scene"]])).convert("RGB")
    if hero["scene"] == "tariffs":
        art = ImageEnhance.Brightness(art).enhance(0.76)
    img.paste(cover(art, w, h, FOCAL[hero["scene"]]), (x, y))
    d.rectangle([x, y, x + w, y + 20], fill=REGION_TICK[hero["region"]])
    d.text((x + 9, y + 2), f"{hero['n']:02d}", font=arch(15, 900), fill=WHITE)
    d.text((x + 48, y + 4), f"{hero['region']} · {hero['field']}", font=arch(11, 800), fill=WHITE)
    cw_ = tw(d, hero["chip"], arch(12, 800)) + 16
    f = arch(12, 800)
    d.rectangle([x + w - cw_ - 5, y + 1, x + w - 5, y + 19], fill=CHIP_COL.get(hero["chip"], GREY))
    d.rectangle([x + w - cw_ - 5, y + 1, x + w - cw_, y + 19], fill=INK)
    d.text((x + w - cw_ + 5, y + 3), hero["chip"], font=f, fill=WHITE)
    scrim(img, x, y + h - 74, w, 74, top_alpha=55)
    ty = y + h - 68
    bf = arch(11, 900)
    bw_ = tw(d, hero["banner"], bf) + 14
    d.rectangle([x + 10, ty, x + 10 + bw_, ty + 16], fill=INK)
    d.text((x + 17, ty + 2), hero["banner"], font=bf, fill=WHITE)
    ty += 21
    head_lines = wrap(d, hero["head"], arch(16, 900), w - 20)
    if len(head_lines) > 2:
        raise SystemExit(f"hero {hero['n']}: headline wraps to {len(head_lines)} lines — shorten it in slate.py")
    for ln in head_lines:
        d.text((x + 10, ty), ln, font=arch(16, 900), fill=WHITE); ty += 19

# coarse landmass grid for the dotted world map (50 x 18)
LAND = [
"                                                  ",
"    oooooooo           ooo ooooooooooooooooooo    ",
"  oooooooooooo       oooooooooooooooooooooooooo   ",
"  ooooooooooo         oooooooooooooooooooooooo    ",
"   ooooooooo           ooooo oooooooooooooooo     ",
"    ooooooo             ooo   oooooooooooooo      ",
"     ooooo              ooooo  ooooooooooo        ",
"      oooo             ooooooo   oooooooo         ",
"      ooo              oooooooo   ooooo           ",
"     oooo               oooooo     ooo  o  o      ",
"     ooooo               oooo      oo  oooo       ",
"      oooo               ooo            ooooo     ",
"      oooo               oo             oooo      ",
"       ooo                                        ",
"       oo                                         ",
"                                                  ",
"                                                  ",
"                                                  ",
]

def build():
    img = Image.new("RGB", (W, W), PAPER)
    d = ImageDraw.Draw(img)
    y = 14
    # ---- masthead
    d.ellipse([MARGIN, y + 6, MARGIN + 44, y + 50], outline=INK, width=3)
    d.line([MARGIN + 22, y + 6, MARGIN + 22, y + 50], fill=INK, width=2)
    d.arc([MARGIN + 8, y + 6, MARGIN + 36, y + 50], 90, 270, fill=INK, width=2)
    d.arc([MARGIN + 8, y + 6, MARGIN + 36, y + 50], 270, 90, fill=INK, width=2)
    d.text((MARGIN + 56, y), "THE DAYMARK", font=serif(54), fill=INK)
    d.text((MARGIN + 58, y + 58), "ONE DAY · ONE FRAME · EVERY STORY DATED AND SOURCED", font=arch(13, 800), fill=COBALT)
    slab_x = W - MARGIN - 296
    d.rectangle([slab_x, y, W - MARGIN, y + 73], fill=INK)
    d.text((slab_x + 16, y + 6), "WEDNESDAY", font=arch(17, 900), fill=(255, 255, 255))
    d.text((slab_x + 16, y + 26), "25 NOV 2026", font=arch(36, 900), fill=(255, 255, 255))
    y += 73
    d.rectangle([MARGIN, y, W - MARGIN, y + 3], fill=COBALT)
    d.rectangle([MARGIN, y + 4, W - MARGIN, y + 5], fill=GOLD)
    y += 7
    # ---- red deck naming the three leads
    d.rectangle([MARGIN, y, W - MARGIN, y + 30], fill=RED)
    deck = "SHENZHOU-24 DOCKS AT TIANGONG  ·  TARIFFS ON 14 PARTNERS  ·  FIVE UKRAINIAN REGIONS DARK"
    d.text((MARGIN + 12, y + 6), deck, font=arch(16, 900), fill=WHITE)
    y += 30
    # ---- counts + HOW SURE legend
    d.text((MARGIN, y), REGION_COUNTS, font=arch(15, 900), fill=INK)
    y += 18
    lx = MARGIN
    d.text((lx, y + 2), "HOW SURE:", font=arch(13, 900), fill=INK); lx += tw(d, "HOW SURE:", arch(13, 900)) + 8
    for label, col, note in [("CONFIRMED", (30, 110, 60), "wire-verified"), ("OFFICIAL", (90, 60, 150), "statement"),
                             ("REPORTED", COBALT, "attributed"), ("CLAIM", RED, "contested, not verified")]:
        lx += chip(d, lx, y, label, col) + 6
        d.text((lx, y + 3), note, font=inter(12, 400), fill=GREY); lx += tw(d, note, inter(12, 400)) + 14
    y += 19
    # ---- markets strip
    d.rectangle([MARGIN, y, W - MARGIN, y + 30], fill=(238, 233, 220))
    tx = MARGIN + 12
    d.text((tx, y + 7), "WED MARKETS", font=arch(13, 900), fill=INK); tx += tw(d, "WED MARKETS", arch(13, 900)) + 16
    for name, val in TICKERS:
        col = RED if val.startswith("−") else (30, 110, 60)
        d.text((tx, y + 6), f"{name} ", font=arch(15, 800), fill=INK); tx += tw(d, f"{name} ", arch(15, 800))
        d.text((tx, y + 6), val, font=arch(15, 900), fill=col); tx += tw(d, val, arch(15, 900)) + 18
    y += 30
    # ---- heroes: A dominates left, B/C stacked right, all full-bleed art
    hh = 196
    hero_a(d, img, HEROES[0], MARGIN, y, 566, hh)
    hero_bc(d, img, HEROES[1], MARGIN + 578, y, 398, (hh - 8) // 2)
    hero_bc(d, img, HEROES[2], MARGIN + 578, y + (hh - 8) // 2 + 8, 398, (hh - 8) // 2)
    d.rectangle([MARGIN, y, MARGIN + 566, y + hh], outline=INK, width=2)
    d.rectangle([MARGIN + 578, y, W - MARGIN, y + (hh - 8) // 2], outline=INK, width=2)
    d.rectangle([MARGIN + 578, y + (hh - 8) // 2 + 8, W - MARGIN, y + hh], outline=INK, width=2)
    y += hh + 4
    # ---- telemetry: ONE black band — stats row, then map + timeline
    tel_y = y
    d.rectangle([MARGIN, tel_y, W - MARGIN, tel_y + 158], fill=INK)
    rw = CW // 6
    for i, (fig, cap) in enumerate(RAIL):
        rx = MARGIN + i * rw + 12
        d.text((rx, tel_y + 4), fig, font=serifb(24), fill=WHITE)
        for j, ln in enumerate(wrap(d, cap, arch(8, 700), rw - 20)[:2]):
            d.text((rx, tel_y + 31 + j * 10), ln, font=arch(8, 700), fill=(170, 180, 205))
        if i:
            d.line([MARGIN + i * rw, tel_y + 8, MARGIN + i * rw, tel_y + 44], fill=(52, 58, 74), width=1)
    d.line([MARGIN + 10, tel_y + 52, W - MARGIN - 10, tel_y + 52], fill=(52, 58, 74), width=1)
    map_w = 590
    my = tel_y + 58
    d.text((MARGIN + 10, my), "WHERE IT HAPPENED", font=arch(12, 900), fill=GOLD)
    d.text((MARGIN + 178, my + 1), "— EVERY STORY PINNED", font=arch(10, 800), fill=(170, 180, 205))
    for r in range(len(LAND)):
        line = LAND[r].ljust(50)
        for c in range(50):
            if line[c] == "o":
                d.ellipse([MARGIN + 10 + c * 11.6, my + 18 + r * 4.6, MARGIN + 13 + c * 11.6, my + 21 + r * 4.6], fill=(158, 172, 200))
    for n, (fx, fy) in PINS.items():
        px, py = MARGIN + 10 + fx * (map_w - 20), my + 18 + fy * 78
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=GOLD)
        s = str(n)
        d.text((px - tw(d, s, arch(8, 900)) / 2, py - 4), s, font=arch(8, 900), fill=INK)
    d.text((MARGIN + map_w + 16, my), "WEDNESDAY IN UTC", font=arch(12, 900), fill=WHITE)
    for i, (t, ev) in enumerate(TIMELINE):
        cx = MARGIN + map_w + 16
        cy = my + 18 + i * 14
        d.text((cx, cy), t, font=arch(11, 900), fill=GOLD)
        d.text((cx + 42, cy + 1), ev, font=inter(10, 600), fill=(226, 230, 238))
    y += 158
    # ---- mids: spot art + hairlines, one aligned figure column, chip per story
    d.text((MARGIN, y), "THE DAY IN FULL", font=arch(13, 900), fill=INK)
    d.line([MARGIN + 128, y + 7, W - MARGIN, y + 7], fill=INK, width=2)
    y += 16
    colw = (CW - 12) // 2
    rowh = 41
    for i, m in enumerate(MIDS):
        cx = MARGIN + (i % 2) * (colw + 12)
        cy = y + (i // 2) * rowh
        d.rectangle([cx, cy + 1, cx + 4, cy + 34], fill=REGION_TICK[m["region"]])
        d.text((cx + 10, cy), f"{m['n']:02d}", font=arch(16, 900), fill=COBALT)
        # spot illustration, contain-fit into a 58x33 plate
        spot = Image.open(os.path.join(BASE, f"art/spot-{m['n']:02d}.webp")).convert("RGB")
        sw, sh = spot.size
        sc = min(58 / sw, 33 / sh)
        spot = spot.resize((max(int(sw * sc + 0.5), 1), max(int(sh * sc + 0.5), 1)), Image.LANCZOS)
        img.paste(spot, (cx + 44 + (58 - spot.size[0]) // 2, cy + 2 + (33 - spot.size[1]) // 2))
        hx = cx + 110
        figw = tw(d, m["fig"], serifb(21))
        right = cx + colw
        d.text((right - figw, cy - 2), m["fig"], font=serifb(21), fill=REGION_TICK[m["region"]])
        # certainty chip under the figure, right-aligned to the same edge
        cf = arch(9, 800)
        chw = tw(d, m["chip"], cf) + 12
        d.rectangle([right - chw, cy + 23, right, cy + 36], fill=CHIP_COL.get(m["chip"], GREY))
        d.rectangle([right - chw, cy + 23, right - chw + 3, cy + 36], fill=INK)
        d.text((right - chw + 8, cy + 25), m["chip"], font=cf, fill=WHITE)
        head_lines = wrap(d, m["head"], arch(14, 800), right - hx - figw - 18)
        if len(head_lines) > 2:
            raise SystemExit(f"mid {m['n']}: headline wraps to {len(head_lines)} lines — shorten it in slate.py")
        if len(head_lines) == 1:
            d.text((hx, cy + 1), head_lines[0], font=arch(14, 800), fill=INK)
            dl = wrap(d, m["deck"], inter(11, 400), right - hx - chw - 8)
            if len(dl) > 1:
                raise SystemExit(f"mid {m['n']}: deck wraps to {len(dl)} lines — shorten it in slate.py")
            if dl: d.text((hx, cy + 17), dl[0], font=inter(11, 400), fill=(70, 74, 82))
        else:
            for j, ln in enumerate(head_lines[:2]):
                d.text((hx, cy + j * 15), ln, font=arch(14, 800), fill=INK)
        d.line([cx, cy + rowh - 3, cx + colw, cy + rowh - 3], fill=LIGHT)
    y += 6 * rowh + 2
    # ---- ALSO: black header band, three columns
    d.rectangle([MARGIN, y, W - MARGIN, y + 20], fill=INK)
    d.text((MARGIN + 10, y + 3), "ALSO WEDNESDAY", font=arch(14, 900), fill=WHITE)
    d.text((MARGIN + 168, y + 4), "— the rest of the day, one line each, flagged by country", font=inter(11, 400), fill=(196, 205, 230))
    y += 23
    acolw = (CW - 24) // 3
    for i, (n, region, code, text) in enumerate(ALSO):
        cx = MARGIN + (i % 3) * (acolw + 12)
        cy = y + (i // 3) * 18
        flag(img, cx, cy, code)
        d.text((cx + 31, cy + 2), f"{n:02d}", font=arch(13, 900), fill=COBALT)
        lines = wrap(d, text, inter(10, 500), acolw - 64)
        if len(lines) > 1:
            raise SystemExit(f"also {n}: wraps to {len(lines)} lines — shorten it in slate.py")
        d.text((cx + 62, cy + 3), lines[0], font=inter(10, 500), fill=(40, 44, 52))
    y += 7 * 18 + 4
    # ---- DATE CHECK band with a red rail
    d.rectangle([MARGIN, y, W - MARGIN, y + 44], fill=(238, 233, 220), outline=INK, width=1)
    d.rectangle([MARGIN, y, MARGIN + 6, y + 44], fill=RED)
    d.text((MARGIN + 14, y + 4), "DATE CHECK — NOT WEDNESDAY, NOT PRINTED AS ITS NEWS:", font=arch(13, 900), fill=RED)
    items = "  ·  ".join(f"{s} ({dd})" for s, dd in DATE_CHECK)
    dc_lines = wrap(d, items, inter(11, 500), CW - 28)
    if len(dc_lines) > 2:
        raise SystemExit(f"date check wraps to {len(dc_lines)} lines — trim DATE_CHECK in slate.py")
    for j, ln in enumerate(dc_lines):
        d.text((MARGIN + 14, y + 19 + j * 13), ln, font=inter(11, 500), fill=(52, 56, 64))
    return img

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    img = build()
    img.save(os.path.join(out_dir, "entry.png"))
    print("wrote entry.png", img.size)

if __name__ == "__main__":
    main()
