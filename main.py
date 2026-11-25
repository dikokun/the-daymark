#!/usr/bin/env python3
"""THE DAYMARK — one frame of Wednesday 25 November 2026.
Renders a 1024x1024 news poster to /output/entry.png (or $MAKEFUN_OUTPUT_DIR).
Deterministic: same bytes on every run."""
import os
from PIL import Image, ImageDraw, ImageFont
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

FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
_cache = {}
def F(name, size):
    key = (name, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(os.path.join(FD, name), size)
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
    """Square-cut certainty chip with a left notch bar."""
    f = arch(13, 800)
    wdt = tw(d, label, f) + 18
    d.rectangle([x, y, x + wdt, y + 18], fill=color)
    d.rectangle([x, y, x + 5, y + 18], fill=INK)
    d.text((x + 11, y + 2), label, font=f, fill=(255, 255, 255))
    return wdt

REGION_TICK = {"ASIA": COBALT, "EUROPE": (30, 110, 60), "MIDDLE EAST": (178, 84, 30),
               "AMERICAS": (110, 52, 160), "OCEANIA": TEAL, "AFRICA": GOLD, "GLOBAL": GREY}

# ---------------------------------------------------------------- scenes
def scene_rocket(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 24, 52))
    for i in range(26):  # stars
        sx = x + (i * 67) % max(w - 8, 1); sy = y + (i * 37) % max(h // 2, 1)
        d.point((sx, sy), fill=(220, 228, 255)); d.point((sx + 1, sy), fill=(160, 175, 220))
    # Tiangong, upper right: core + two solar wings + docking line
    sx, sy = x + w - 118, y + 16
    d.rectangle([sx, sy + 8, sx + 34, sy + 20], fill=(210, 214, 222))
    d.rectangle([sx - 26, sy + 4, sx, sy + 24], fill=(70, 110, 200))
    d.rectangle([sx + 34, sy + 4, sx + 60, sy + 24], fill=(70, 110, 200))
    for t in range(0, 44, 6):
        d.point((sx - 30 + t, sy + 30 + t // 2), fill=(240, 190, 60))
    # gantry
    gx = x + int(w * 0.40)
    d.rectangle([gx - 26, y + 10, gx - 18, y + h], fill=(90, 98, 116))
    for gy in range(y + 16, y + h - 6, 12):
        d.line([gx - 26, gy, gx + 16, gy + 7], fill=(90, 98, 116), width=2)
    # rocket body (height-relative so the scene works at any panel size)
    rx = gx + 2
    body_top = y + int(h * 0.30)
    body_bot = y + h - 16
    d.rectangle([rx, body_top, rx + 15, body_bot], fill=(238, 240, 244))
    d.polygon([(rx, body_top), (rx + 15, body_top), (rx + 7, body_top - int(h * 0.22))], fill=(238, 240, 244))
    d.rectangle([rx, body_top + int(h * 0.28), rx + 15, body_top + int(h * 0.28) + 7], fill=RED)
    d.rectangle([rx - 4, body_bot - 8, rx, body_bot + 6], fill=(200, 204, 212))
    d.rectangle([rx + 15, body_bot - 8, rx + 19, body_bot + 6], fill=(200, 204, 212))
    # plume
    d.polygon([(rx - 2, body_bot + 4), (rx + 17, body_bot + 4), (rx + 7, y + h - 1)], fill=(245, 166, 35))
    d.polygon([(rx + 2, body_bot + 4), (rx + 13, body_bot + 4), (rx + 7, y + h - 4)], fill=(255, 226, 150))
    d.rectangle([x, y + h - 4, x + w, y + h], fill=(8, 10, 18))

def scene_tariffs(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 226, 210))
    base = y + h - 4
    cols = [(196, 84, 40), (40, 110, 160), (60, 140, 90), (150, 60, 130)]
    rows = 2 if h >= 60 else 1
    ch = 11 if h >= 60 else 8
    for i in range(7):  # container stacks
        cx = x + 10 + i * (w // 7)
        for j in range(rows):
            d.rectangle([cx, base - ch - j * ch, cx + w // 7 - 8, base - 1 - j * ch],
                        fill=cols[(i + j) % 4], outline=INK)
    # 14 duty bars, China double height, 2 greyed (Mexico, Norway)
    bw = (w - 150) / 14.0
    lift = 24 if h >= 44 else 6
    span = max(h - lift - 6, 6)
    heights = [0.42, 0.5, 0.46, 1.0, 0.55, 0.48, 0.52, 0.44, 0.5, 0.47, 0.53, 0.45, 0.3, 0.3]
    for i, hh in enumerate(heights):
        bx = x + 128 + i * bw
        bh = max(span * hh, 2)
        col = (168, 172, 178) if i >= 12 else RED
        d.rectangle([bx, base - lift - bh, bx + bw - 3, base - lift], fill=col)
    d.line([x + 122, base - lift - span * 0.55, x + w - 8, base - lift - span * 0.55], fill=COBALT, width=3)
    if h >= 44:
        d.text((x + 10, y + 6), "DUTY BARS BY PARTNER — CHINA TALLEST", font=arch(12, 800), fill=INK)

def scene_blackout(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(10, 12, 18))
    base = y + h - 4
    top = y + max(h // 5, 6)
    # cooling towers
    for i, tx in enumerate((x + 18, x + 58)):
        d.polygon([(tx, base), (tx + 6, top), (tx + 24, top), (tx + 30, base)], fill=(52, 58, 70))
        d.ellipse([tx + 6, top - 4, tx + 24, top + 4], fill=(30, 34, 44))
    # pylon
    px = x + w - 92
    d.line([px, base, px + 16, top - 4], fill=(120, 128, 144), width=3)
    d.line([px + 32, base, px + 16, top - 4], fill=(120, 128, 144), width=3)
    d.line([px - 8, top + 8, px + 40, top + 8], fill=(120, 128, 144), width=3)
    # snapped cable
    d.line([px - 8, top + 8, px + 4, top + 20], fill=(200, 90, 60), width=2)
    d.line([px + 40, top + 8, px + 30, top + 18], fill=(200, 90, 60), width=2)
    # one sodium flare at Poltava
    fx, fy = x + w // 2 + 8, base - 18
    d.ellipse([fx - 12, fy - 12, fx + 12, fy + 12], fill=(255, 150, 40))
    d.ellipse([fx - 5, fy - 5, fx + 5, fy + 5], fill=(255, 214, 120))
    # dark city blocks
    for i in range(6):
        bx = x + 108 + i * 34
        d.rectangle([bx, base - 12 - (i % 3) * 4, bx + 26, base], fill=(24, 28, 38))
    if h >= 44:
        d.text((x + 10, y + 6), "FIVE REGIONS DARK", font=arch(12, 800), fill=(200, 208, 224))

SCENES = {"rocket": scene_rocket, "tariffs": scene_tariffs, "blackout": scene_blackout}

# coarse landmass grid for the dotted world map (50 x 21)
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
"       ooo                                     ",
"       oo                                         ",
"                                                  ",
"                                                  ",
"                                                  ",
]

CHIP_COL = {"CONFIRMED": (30, 110, 60), "REPORTED": COBALT, "OFFICIAL": (90, 60, 150), "CLAIM": RED}

def hero_panel(d, hero, x, y, w, h, scene_h, deck_lines=2, head_lines=2):
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    SCENES[hero["scene"]](d, x + 2, y + 26, w - 4, scene_h)
    # verdict banner across the scene's lower edge
    bf = arch(15, 900)
    bw_ = tw(d, hero["banner"], bf) + 20
    by = y + 26 + scene_h
    d.rectangle([x + 8, by - 18, x + 8 + bw_, by + 6], fill=INK)
    d.text((x + 18, by - 14), hero["banner"], font=bf, fill=(255, 255, 255))
    # tab row: number + region + certainty chip on the right
    d.rectangle([x + 2, y + 2, x + 44, y + 24], fill=COBALT)
    d.text((x + 10, y + 4), f"{hero['n']:02d}", font=arch(16, 900), fill=(255, 255, 255))
    tab = f"{hero['region']} · {hero['field']}"
    d.text((x + 52, y + 6), tab, font=arch(12, 800), fill=INK)
    cw_ = tw(d, hero["chip"], arch(13, 800)) + 18
    chip(d, x + w - cw_ - 4, y + 3, hero["chip"], CHIP_COL.get(hero["chip"], GREY))
    ty = by + 12
    for ln in wrap(d, hero["head"], arch(19, 900), w - 20)[:head_lines]:
        d.text((x + 10, ty), ln, font=arch(19, 900), fill=INK); ty += 23
    for ln in wrap(d, hero["deck"], inter(13, 400), w - 20)[:deck_lines]:
        d.text((x + 10, ty + 1), ln, font=inter(13, 400), fill=(52, 56, 64)); ty += 17

def build():
    img = Image.new("RGB", (W, W), PAPER)
    d = ImageDraw.Draw(img)
    y = 18
    # ---- masthead: nameplate left, date slab right
    d.ellipse([MARGIN, y + 6, MARGIN + 44, y + 50], outline=INK, width=3)
    d.line([MARGIN + 22, y + 6, MARGIN + 22, y + 50], fill=INK, width=2)
    d.arc([MARGIN + 8, y + 6, MARGIN + 36, y + 50], 90, 270, fill=INK, width=2)
    d.arc([MARGIN + 8, y + 6, MARGIN + 36, y + 50], 270, 90, fill=INK, width=2)
    d.text((MARGIN + 56, y), "THE DAYMARK", font=serif(54), fill=INK)
    d.text((MARGIN + 58, y + 58), "ONE DAY · ONE FRAME · EVERY STORY DATED AND SOURCED", font=arch(13, 800), fill=COBALT)
    slab_x = W - MARGIN - 296
    d.rectangle([slab_x, y, W - MARGIN, y + 76], fill=INK)
    d.text((slab_x + 16, y + 6), "WEDNESDAY", font=arch(17, 900), fill=(255, 255, 255))
    d.text((slab_x + 16, y + 26), "25 NOV 2026", font=arch(36, 900), fill=(255, 255, 255))
    y += 78
    d.rectangle([MARGIN, y, W - MARGIN, y + 3], fill=COBALT)
    y += 9
    # ---- red deck naming the three leads
    d.rectangle([MARGIN, y, W - MARGIN, y + 34], fill=RED)
    deck = "SHENZHOU-24 DOCKS AT TIANGONG  ·  TARIFFS ON 14 PARTNERS  ·  FIVE UKRAINIAN REGIONS DARK"
    d.text((MARGIN + 12, y + 8), deck, font=arch(16, 900), fill=(255, 255, 255))
    y += 38
    # ---- counts + HOW SURE legend
    d.text((MARGIN, y), REGION_COUNTS, font=arch(15, 900), fill=INK)
    y += 20
    lx = MARGIN
    d.text((lx, y + 2), "HOW SURE:", font=arch(13, 900), fill=INK); lx += tw(d, "HOW SURE:", arch(13, 900)) + 8
    for label, col, note in [("CONFIRMED", (30, 110, 60), "wire-verified"), ("OFFICIAL", (90, 60, 150), "statement"),
                             ("REPORTED", COBALT, "attributed"), ("CLAIM", RED, "contested, not verified")]:
        lx += chip(d, lx, y, label, col) + 6
        d.text((lx, y + 3), note, font=inter(12, 400), fill=GREY); lx += tw(d, note, inter(12, 400)) + 14
    y += 22
    # ---- markets strip
    d.rectangle([MARGIN, y, W - MARGIN, y + 32], fill=(238, 233, 220))
    tx = MARGIN + 12
    d.text((tx, y + 8), "WED MARKETS", font=arch(13, 900), fill=INK); tx += tw(d, "WED MARKETS", arch(13, 900)) + 16
    for name, val in TICKERS:
        col = RED if val.startswith("−") else (30, 110, 60)
        d.text((tx, y + 7), f"{name} ", font=arch(15, 800), fill=INK); tx += tw(d, f"{name} ", arch(15, 800))
        d.text((tx, y + 7), val, font=arch(15, 900), fill=col); tx += tw(d, val, arch(15, 900)) + 18
    y += 36
    # ---- heroes: A tall left, B and C stacked right
    hh = 196
    hero_panel(d, HEROES[0], MARGIN, y, 446, hh, 54, deck_lines=2)
    hero_panel(d, HEROES[1], MARGIN + 458, y, 518, (hh - 8) // 2, 16, deck_lines=1, head_lines=1)
    hero_panel(d, HEROES[2], MARGIN + 458, y + (hh - 8) // 2 + 8, 518, (hh - 8) // 2, 16, deck_lines=1, head_lines=1)
    y += hh + 4
    # ---- numbers rail
    d.rectangle([MARGIN, y, W - MARGIN, y + 50], fill=INK)
    rw = CW // 6
    for i, (fig, cap) in enumerate(RAIL):
        rx = MARGIN + i * rw + 12
        d.text((rx, y + 3), fig, font=serifb(25), fill=(255, 255, 255))
        for j, ln in enumerate(wrap(d, cap, arch(9, 700), rw - 20)[:2]):
            d.text((rx, y + 31 + j * 11), ln, font=arch(9, 700), fill=(196, 205, 230))
    y += 52
    # ---- map + timeline
    map_w = 400
    d.rectangle([MARGIN, y, MARGIN + map_w, y + 58], fill=(232, 236, 242))
    rows, cols = len(LAND), 50
    for r in range(rows):
        line = LAND[r].ljust(50)
        for c in range(cols):
            if line[c] == "o":
                d.ellipse([MARGIN + 8 + c * 7.6, y + 4 + r * 2.9, MARGIN + 11 + c * 7.6, y + 7 + r * 2.9], fill=(150, 160, 178))
    for n, (fx, fy) in PINS.items():
        px, py = MARGIN + 8 + fx * (map_w - 16), y + 4 + fy * 50
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=COBALT)
        s = str(n)
        d.text((px - tw(d, s, arch(9, 900)) / 2, py - 5), s, font=arch(9, 900), fill=(255, 255, 255))
    d.text((MARGIN + map_w + 14, y), "WEDNESDAY IN UTC", font=arch(13, 900), fill=INK)
    tl = TIMELINE
    for i, (t, ev) in enumerate(tl):
        cx = MARGIN + map_w + 14 + (i % 2) * 282
        cy = y + 18 + (i // 2) * 14
        d.text((cx, cy), t, font=arch(12, 900), fill=COBALT)
        d.text((cx + 44, cy + 1), ev, font=inter(11, 600), fill=INK)
    y += 56
    # ---- mids: 2 cols x 6 rows
    colw = (CW - 12) // 2
    rowh = 46
    for i, m in enumerate(MIDS):
        cx = MARGIN + (i % 2) * (colw + 12)
        cy = y + (i // 2) * rowh
        d.rectangle([cx, cy, cx + 4, cy + 42], fill=REGION_TICK[m["region"]])
        d.text((cx + 10, cy), f"{m['n']:02d}", font=arch(17, 900), fill=COBALT)
        hx = cx + 44
        d.text((hx + colw - 44 - tw(d, m["fig"], serifb(19)), cy), m["fig"], font=serifb(19), fill=INK)
        lines = wrap(d, m["head"], arch(14, 800), colw - 52 - tw(d, m["fig"], serifb(19)) - 8)[:2]
        for j, ln in enumerate(lines):
            d.text((hx, cy + j * 15), ln, font=arch(14, 800), fill=INK)
        dl = wrap(d, m["deck"], inter(11, 400), colw - 52)[:1]
        if dl: d.text((hx, cy + 31), dl[0], font=inter(11, 400), fill=(70, 74, 82))
        d.line([cx, cy + rowh - 2, cx + colw, cy + rowh - 2], fill=LIGHT)
    y += 6 * rowh + 4
    # ---- ALSO
    d.rectangle([MARGIN, y, W - MARGIN, y + 2], fill=INK); y += 8
    d.text((MARGIN, y), "ALSO WEDNESDAY", font=arch(15, 900), fill=INK)
    d.text((MARGIN + 170, y + 2), "— the rest of the day, one line each, numbered to the map's edge", font=inter(12, 400), fill=GREY)
    y += 22
    acolw = (CW - 24) // 3
    for i, (n, region, text) in enumerate(ALSO):
        cx = MARGIN + (i % 3) * (acolw + 12)
        cy = y + (i // 3) * 19
        d.rectangle([cx, cy + 2, cx + 3, cy + 15], fill=REGION_TICK[region])
        d.text((cx + 8, cy), f"{n:02d}", font=arch(13, 900), fill=COBALT)
        for j, ln in enumerate(wrap(d, text, inter(10, 500), acolw - 40)[:2]):
            d.text((cx + 38, cy + 1 + j * 12), ln, font=inter(10, 500), fill=(40, 44, 52))
    y += 7 * 19 + 4
    # ---- DATE CHECK band
    d.rectangle([MARGIN, y, W - MARGIN, y + 50], fill=(238, 233, 220), outline=INK, width=1)
    d.text((MARGIN + 10, y + 5), "DATE CHECK — NOT WEDNESDAY, NOT PRINTED AS ITS NEWS:", font=arch(13, 900), fill=RED)
    items = "  ·  ".join(f"{s} ({dd})" for s, dd in DATE_CHECK)
    for j, ln in enumerate(wrap(d, items, inter(11, 500), CW - 20)[:2]):
        d.text((MARGIN + 10, y + 23 + j * 14), ln, font=inter(11, 500), fill=(52, 56, 64))
    return img

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    img = build()
    img.save(os.path.join(out_dir, "entry.png"))
    print("wrote entry.png", img.size)

if __name__ == "__main__":
    main()
