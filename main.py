#!/usr/bin/env python3
"""THE DAYMARK — one frame of Wednesday 25 November 2026.
Renders a 1024x1024 news poster to /output/entry.png (or $MAKEFUN_OUTPUT_DIR).
Deterministic: same bytes on every run.

Visual rebuild (audit D1-D6): every hero gets a full native scene,
no art bleeds outside its card, the stats/map/timeline rows are
separated, mid-list figures sit on a clear right rail, and the page
carries real colour blocking instead of a beige wireframe."""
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
    """Shenzhou-24 approaching Tiangong over the Earth's limb."""
    # deep-space bands
    d.rectangle([x, y, x + w, y + h], fill=(13, 20, 46))
    d.rectangle([x, y + h // 3, x + w, y + h], fill=(17, 28, 62))
    d.rectangle([x, y + 2 * h // 3, x + w, y + h], fill=(22, 38, 80))
    # stars, two sizes
    for i in range(64):
        sx = x + (i * 89 + 13) % max(w - 6, 1); sy = y + (i * 41 + 7) % max(h - 30, 1)
        if i % 5 == 0:
            d.line([sx - 2, sy, sx + 2, sy], fill=(235, 240, 255)); d.line([sx, sy - 2, sx, sy + 2], fill=(235, 240, 255))
        else:
            d.point((sx, sy), fill=(190, 202, 235)); d.point((sx + 1, sy), fill=(140, 155, 200))
    # Earth limb across the bottom: a flat arc that stays inside the scene
    ey = y + h - 16
    d.ellipse([x - 40, ey, x + w + 40, ey + 64], fill=(26, 84, 168))
    d.arc([x - 40, ey, x + w + 40, ey + 64], 180, 360, fill=(120, 200, 235), width=3)
    for i, (cx, cw_) in enumerate(((0.12, 90), (0.42, 130), (0.72, 80))):
        wx = x + int(w * cx); wy = ey + 6 + (i % 2) * 4
        d.ellipse([wx, wy, wx + cw_, wy + 7], fill=(210, 228, 246))
    # Tiangong, centre-right: core module, two nodes, panel grids
    mx, my = x + int(w * 0.56), y + int(h * 0.30)
    for px0 in (mx - 118, mx + 62):  # solar wings
        d.rectangle([px0, my - 13, px0 + 56, my + 13], fill=(52, 92, 188), outline=(140, 175, 235))
        for g in range(1, 4):
            d.line([px0 + g * 14, my - 13, px0 + g * 14, my + 13], fill=(140, 175, 235))
        d.line([px0, my, px0 + 56, my], fill=(140, 175, 235))
    d.rectangle([mx - 62, my - 4, mx + 62, my + 4], fill=(168, 176, 192))  # truss
    d.rectangle([mx - 30, my - 11, mx + 30, my + 11], fill=(226, 230, 238), outline=(120, 128, 146))
    d.rectangle([mx - 6, my - 17, mx + 10, my + 17], fill=(206, 212, 224), outline=(120, 128, 146))
    d.ellipse([mx + 30, my - 6, mx + 42, my + 6], fill=(150, 200, 235), outline=(120, 128, 146))
    for i in range(4):  # lit portholes
        d.point((mx - 22 + i * 12, my), fill=(255, 196, 84)); d.point((mx - 21 + i * 12, my), fill=(255, 196, 84))
    # Shenzhou capsule approaching from lower left, docking line to the port
    cx, cy = x + int(w * 0.24), y + int(h * 0.52)
    d.polygon([(cx - 20, cy + 12), (cx + 14, cy + 12), (cx + 6, cy - 10), (cx - 12, cy - 10)], fill=(232, 236, 242))
    d.rectangle([cx - 12, cy - 20, cx + 6, cy - 10], fill=(198, 204, 216))
    d.ellipse([cx - 8, cy - 4, cx + 2, cy + 6], fill=(120, 190, 230))
    d.rectangle([cx - 34, cy - 2, cx - 20, cy + 8], fill=(52, 92, 188), outline=(140, 175, 235))
    d.rectangle([cx + 14, cy - 2, cx + 28, cy + 8], fill=(52, 92, 188), outline=(140, 175, 235))
    for t in range(9):  # dotted approach line
        lx = cx + 34 + t * ((mx - 42 - (cx + 34)) // 9); ly = cy - 8 + t * ((my - (cy - 8)) // 9)
        d.ellipse([lx - 1, ly - 1, lx + 1, ly + 1], fill=(255, 196, 84))

def scene_tariffs(d, x, y, w, h):
    """Container stacks below, duty bars above a 15% cap line."""
    d.rectangle([x, y, x + w, y + h], fill=(233, 227, 211))
    base = y + h - 3
    # duty bars in the upper field
    bw = (w - 150) / 14.0
    lift = 15
    span = max(h - lift - 16, 8)
    heights = [0.42, 0.5, 0.46, 1.0, 0.55, 0.48, 0.52, 0.44, 0.5, 0.47, 0.53, 0.45, 0.3, 0.3]
    for i, hh in enumerate(heights):
        bx = x + 128 + i * bw
        bh = max(span * hh, 2)
        col = (168, 172, 178) if i >= 12 else RED
        d.rectangle([bx, base - lift - bh, bx + bw - 3, base - lift], fill=col)
    cap_y = base - lift - span * 0.55
    d.line([x + 122, cap_y, x + w - 8, cap_y], fill=COBALT, width=2)
    d.text((x + 10, y + 5), "DUTY BARS BY PARTNER — LINE = 15% CAP", font=arch(11, 800), fill=INK)
    # container stacks along the base
    cols = [(196, 84, 40), (40, 110, 160), (60, 140, 90), (150, 60, 130)]
    for i in range(7):
        cx = x + 10 + i * (w // 7)
        d.rectangle([cx, base - 9, cx + w // 7 - 8, base - 1], fill=cols[i % 4], outline=INK)

def scene_blackout(d, x, y, w, h):
    """Short-wide blackout: a full skyline gone dark, one flare still burning."""
    d.rectangle([x, y, x + w, y + h], fill=(9, 11, 17))
    base = y + h - 2
    d.ellipse([x + w - 40, y + 5, x + w - 27, y + 18], fill=(214, 220, 232))  # moon
    # skyline across the whole width: varied dark blocks, almost no lit windows
    bx = x + 6
    i = 0
    while bx < x + w - 30:
        bw_ = 16 + (i * 13) % 14
        bh = 14 + (i * 7) % 16
        d.rectangle([bx, base - bh, bx + bw_, base], fill=(21, 25, 35))
        if i in (2, 7):
            d.point((bx + 5, base - bh + 5), fill=(255, 196, 84)); d.point((bx + 6, base - bh + 5), fill=(255, 196, 84))
        bx += bw_ + 4; i += 1
    # cooling towers, left
    for tx in (x + 14, x + 46):
        d.polygon([(tx, base), (tx + 5, y + 12), (tx + 19, y + 12), (tx + 24, base)], fill=(52, 58, 70))
        d.ellipse([tx + 5, y + 9, tx + 19, y + 15], fill=(28, 32, 42))
    # pylon, right: two legs, one crossarm, snapped cable
    px = x + w - 92
    d.line([px, base, px + 12, y + 8], fill=(118, 126, 142), width=3)
    d.line([px + 26, base, px + 12, y + 8], fill=(118, 126, 142), width=3)
    d.line([px - 6, y + 16, px + 32, y + 16], fill=(118, 126, 142), width=3)
    d.line([px - 6, y + 16, px + 4, y + 26], fill=(214, 96, 60), width=2)
    d.line([px + 32, y + 16, px + 23, y + 25], fill=(214, 96, 60), width=2)
    # one sodium flare at Poltava, centre
    fx, fy = x + w // 2, base - 12
    d.ellipse([fx - 16, fy - 16, fx + 16, fy + 16], fill=(120, 52, 16))
    d.ellipse([fx - 10, fy - 10, fx + 10, fy + 10], fill=(255, 148, 38))
    d.ellipse([fx - 4, fy - 4, fx + 4, fy + 4], fill=(255, 216, 122))

SCENES = {"rocket": scene_rocket, "tariffs": scene_tariffs, "blackout": scene_blackout}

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

CHIP_COL = {"CONFIRMED": (30, 110, 60), "REPORTED": COBALT, "OFFICIAL": (90, 60, 150), "CLAIM": RED}

def hero_panel(d, img, hero, x, y, w, h, scene_h, deck_lines=2, head_lines=2):
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    d.rectangle([x, y, x + w, y + 24], fill=REGION_TICK[hero["region"]])
    # scene rendered on its own canvas and pasted in: hard clip, no bleed
    scene = Image.new("RGB", (w - 4, scene_h), PAPER)
    sd = ImageDraw.Draw(scene)
    SCENES[hero["scene"]](sd, 0, 0, w - 4, scene_h)
    img.paste(scene, (x + 2, y + 26))
    d.rectangle([x + 2, y + 26 + scene_h, x + w - 2, y + 28 + scene_h], outline=INK, width=1)
    # verdict banner across the scene's lower edge
    bf = arch(15, 900)
    bw_ = tw(d, hero["banner"], bf) + 20
    by = y + 26 + scene_h
    d.rectangle([x + 8, by - 18, x + 8 + bw_, by + 6], fill=INK)
    d.text((x + 18, by - 14), hero["banner"], font=bf, fill=(255, 255, 255))
    # tab row inside the region band: number + region + certainty chip on the right
    d.text((x + 10, y + 4), f"{hero['n']:02d}", font=arch(16, 900), fill=(255, 255, 255))
    tab = f"{hero['region']} · {hero['field']}"
    d.text((x + 52, y + 6), tab, font=arch(12, 800), fill=(255, 255, 255))
    cw_ = tw(d, hero["chip"], arch(13, 800)) + 18
    chip(d, x + w - cw_ - 4, y + 3, hero["chip"], CHIP_COL.get(hero["chip"], GREY))
    ty = by + 10
    for ln in wrap(d, hero["head"], arch(19, 900), w - 20)[:head_lines]:
        d.text((x + 10, ty), ln, font=arch(19, 900), fill=INK); ty += 23
    for ln in wrap(d, hero["deck"], inter(13, 400), w - 20)[:deck_lines]:
        d.text((x + 10, ty + 1), ln, font=inter(13, 400), fill=(52, 56, 64)); ty += 17

def build():
    img = Image.new("RGB", (W, W), PAPER)
    d = ImageDraw.Draw(img)
    y = 16
    # ---- masthead: nameplate left, date slab right
    d.ellipse([MARGIN, y + 6, MARGIN + 44, y + 50], outline=INK, width=3)
    d.line([MARGIN + 22, y + 6, MARGIN + 22, y + 50], fill=INK, width=2)
    d.arc([MARGIN + 8, y + 6, MARGIN + 36, y + 50], 90, 270, fill=INK, width=2)
    d.arc([MARGIN + 8, y + 6, MARGIN + 36, y + 50], 270, 90, fill=INK, width=2)
    d.text((MARGIN + 56, y), "THE DAYMARK", font=serif(54), fill=INK)
    d.text((MARGIN + 58, y + 58), "ONE DAY · ONE FRAME · EVERY STORY DATED AND SOURCED", font=arch(13, 800), fill=COBALT)
    slab_x = W - MARGIN - 296
    d.rectangle([slab_x, y, W - MARGIN, y + 74], fill=INK)
    d.text((slab_x + 16, y + 6), "WEDNESDAY", font=arch(17, 900), fill=(255, 255, 255))
    d.text((slab_x + 16, y + 26), "25 NOV 2026", font=arch(36, 900), fill=(255, 255, 255))
    y += 76
    d.rectangle([MARGIN, y, W - MARGIN, y + 3], fill=COBALT)
    d.rectangle([MARGIN, y + 4, W - MARGIN, y + 5], fill=GOLD)
    y += 9
    # ---- red deck naming the three leads
    d.rectangle([MARGIN, y, W - MARGIN, y + 32], fill=RED)
    deck = "SHENZHOU-24 DOCKS AT TIANGONG  ·  TARIFFS ON 14 PARTNERS  ·  FIVE UKRAINIAN REGIONS DARK"
    d.text((MARGIN + 12, y + 7), deck, font=arch(16, 900), fill=(255, 255, 255))
    y += 36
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
    d.rectangle([MARGIN, y, W - MARGIN, y + 30], fill=(238, 233, 220))
    tx = MARGIN + 12
    d.text((tx, y + 7), "WED MARKETS", font=arch(13, 900), fill=INK); tx += tw(d, "WED MARKETS", arch(13, 900)) + 16
    for name, val in TICKERS:
        col = RED if val.startswith("−") else (30, 110, 60)
        d.text((tx, y + 6), f"{name} ", font=arch(15, 800), fill=INK); tx += tw(d, f"{name} ", arch(15, 800))
        d.text((tx, y + 6), val, font=arch(15, 900), fill=col); tx += tw(d, val, arch(15, 900)) + 18
    y += 34
    # ---- heroes: A tall left with a full scene, B and C stacked right
    hh = 246
    hero_panel(d, img, HEROES[0], MARGIN, y, 446, hh, 108, deck_lines=2)
    hero_panel(d, img, HEROES[1], MARGIN + 458, y, 518, (hh - 8) // 2, 40, deck_lines=1, head_lines=1)
    hero_panel(d, img, HEROES[2], MARGIN + 458, y + (hh - 8) // 2 + 8, 518, (hh - 8) // 2, 40, deck_lines=1, head_lines=1)
    y += hh + 4
    # ---- numbers rail
    d.rectangle([MARGIN, y, W - MARGIN, y + 48], fill=INK)
    rw = CW // 6
    for i, (fig, cap) in enumerate(RAIL):
        rx = MARGIN + i * rw + 12
        d.text((rx, y + 3), fig, font=serifb(25), fill=(255, 255, 255))
        for j, ln in enumerate(wrap(d, cap, arch(9, 700), rw - 20)[:2]):
            d.text((rx, y + 30 + j * 11), ln, font=arch(9, 700), fill=(196, 205, 230))
    y += 50
    # ---- map + timeline, each in its own cell with a divider
    map_w = 400
    d.rectangle([MARGIN, y, MARGIN + map_w, y + 58], fill=(232, 236, 242), outline=(178, 184, 196), width=1)
    rows, cols = len(LAND), 50
    for r in range(rows):
        line = LAND[r].ljust(50)
        for c in range(cols):
            if line[c] == "o":
                d.ellipse([MARGIN + 8 + c * 7.6, y + 4 + r * 2.9, MARGIN + 11 + c * 7.6, y + 7 + r * 2.9], fill=(150, 160, 178))
    for n, (fx, fy) in PINS.items():
        px, py = MARGIN + 8 + fx * (map_w - 16), y + 4 + fy * 50
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=COBALT)
        s = str(n)
        d.text((px - tw(d, s, arch(8, 900)) / 2, py - 4), s, font=arch(8, 900), fill=(255, 255, 255))
    d.line([MARGIN + map_w + 7, y, MARGIN + map_w + 7, y + 58], fill=LIGHT, width=2)
    d.text((MARGIN + map_w + 16, y), "WEDNESDAY IN UTC", font=arch(13, 900), fill=INK)
    for i, (t, ev) in enumerate(TIMELINE):
        cx = MARGIN + map_w + 16 + (i % 2) * 282
        cy = y + 19 + (i // 2) * 14
        d.text((cx, cy), t, font=arch(12, 900), fill=COBALT)
        d.text((cx + 44, cy + 1), ev, font=inter(11, 600), fill=INK)
    y += 60
    # ---- mids: 2 cols x 6 rows, figures on a clear right rail
    colw = (CW - 12) // 2
    rowh = 42
    for i, m in enumerate(MIDS):
        cx = MARGIN + (i % 2) * (colw + 12)
        cy = y + (i // 2) * rowh
        d.rectangle([cx, cy, cx + 4, cy + 38], fill=REGION_TICK[m["region"]])
        d.text((cx + 10, cy), f"{m['n']:02d}", font=arch(17, 900), fill=COBALT)
        hx = cx + 44
        figw = tw(d, m["fig"], serifb(16)) + 14
        fx = hx + colw - 44 - figw
        d.rectangle([fx, cy, fx + figw, cy + 21], fill=REGION_TICK[m["region"]])
        d.text((fx + 7, cy + 2), m["fig"], font=serifb(16), fill=(255, 255, 255))
        lines = wrap(d, m["head"], arch(14, 800), colw - 52 - figw - 12)[:2]
        for j, ln in enumerate(lines):
            d.text((hx, cy + j * 15), ln, font=arch(14, 800), fill=INK)
        dl = wrap(d, m["deck"], inter(11, 400), colw - 52)[:1]
        if dl: d.text((hx, cy + 30), dl[0], font=inter(11, 400), fill=(70, 74, 82))
        d.line([cx, cy + rowh - 2, cx + colw, cy + rowh - 2], fill=LIGHT)
    y += 6 * rowh + 2
    # ---- ALSO: black header band, three real columns
    d.rectangle([MARGIN, y, W - MARGIN, y + 22], fill=INK)
    d.text((MARGIN + 10, y + 4), "ALSO WEDNESDAY", font=arch(14, 900), fill=(255, 255, 255))
    d.text((MARGIN + 168, y + 5), "— the rest of the day, one line each, numbered to the map's edge", font=inter(11, 400), fill=(196, 205, 230))
    y += 26
    acolw = (CW - 24) // 3
    for i, (n, region, text) in enumerate(ALSO):
        cx = MARGIN + (i % 3) * (acolw + 12)
        cy = y + (i // 3) * 18
        d.rectangle([cx, cy + 2, cx + 3, cy + 14], fill=REGION_TICK[region])
        d.text((cx + 8, cy), f"{n:02d}", font=arch(13, 900), fill=COBALT)
        for j, ln in enumerate(wrap(d, text, inter(10, 500), acolw - 40)[:2]):
            d.text((cx + 38, cy + 1 + j * 12), ln, font=inter(10, 500), fill=(40, 44, 52))
    y += 7 * 18 + 4
    # ---- DATE CHECK band with a red rail
    d.rectangle([MARGIN, y, W - MARGIN, y + 48], fill=(238, 233, 220), outline=INK, width=1)
    d.rectangle([MARGIN, y, MARGIN + 6, y + 48], fill=RED)
    d.text((MARGIN + 14, y + 5), "DATE CHECK — NOT WEDNESDAY, NOT PRINTED AS ITS NEWS:", font=arch(13, 900), fill=RED)
    items = "  ·  ".join(f"{s} ({dd})" for s, dd in DATE_CHECK)
    for j, ln in enumerate(wrap(d, items, inter(11, 500), CW - 28)[:2]):
        d.text((MARGIN + 14, y + 22 + j * 14), ln, font=inter(11, 500), fill=(52, 56, 64))
    return img

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    img = build()
    img.save(os.path.join(out_dir, "entry.png"))
    print("wrote entry.png", img.size)

if __name__ == "__main__":
    main()
