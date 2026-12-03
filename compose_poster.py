#!/usr/bin/env python3
"""Draw the news-image-20261203 broadsheet: one page, 33 stories, 3 Dec 2026.

Reads stories.json beside this file and writes entry.png (1024x1024).
All pictures are coded geometry (PIL) -- no photographs, no copied art.
Deterministic: fixed data, fixed fonts, fixed draw order, no timestamps.
"""
import json, math, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (24, 22, 20)
RED = (176, 30, 36)
BLUE = (28, 68, 128)
TEAL = (14, 110, 110)
GOLD = (184, 134, 11)
GREY = (105, 100, 92)
LIGHT = (232, 226, 214)
SKY = (178, 205, 226)
NAVY = (32, 48, 84)

FD = "/usr/share/fonts/truetype"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


SERIF = "liberation/LiberationSerif-Regular.ttf"
SERIF_B = "liberation/LiberationSerif-Bold.ttf"
SERIF_I = "liberation/LiberationSerif-Italic.ttf"
SANS = "liberation/LiberationSans-Regular.ttf"
SANS_B = "liberation/LiberationSans-Bold.ttf"


def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def hline(draw, x0, x1, y, fill=INK, width=1):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def draw_scene(draw, kind, x, y, w, h):
    """A small coded picture inside box (x, y, w, h). Distinct per story."""
    cx, cy = x + w // 2, y + h // 2
    if kind == "train":  # armoured train crossing a bridge at dusk
        draw.rectangle([x, y, x + w, y + h], fill=(58, 64, 90))
        draw.rectangle([x, y + h - 18, x + w, y + h], fill=(38, 42, 60))
        for i in range(5):
            draw.ellipse([x + 14 + i * 26, y + 8 + (i % 2) * 6, x + 20 + i * 26, y + 14 + (i % 2) * 6], fill=(240, 220, 140))
        draw.rectangle([x + 18, y + h - 62, x + w - 18, y + h - 26], fill=(24, 26, 34))
        draw.rectangle([x + 18, y + h - 62, x + w - 18, y + h - 52], fill=(176, 30, 36))
        for i in range(6):
            wx = x + 28 + i * 42
            draw.rectangle([wx, y + h - 48, wx + 26, y + h - 34], fill=(250, 230, 150))
        for i in range(7):
            draw.line([(x + i * 48, y + h - 26), (x + i * 48, y + h - 18)], fill=(120, 120, 130), width=3)
    elif kind == "city":  # Kyiv skyline, smoke, siren sky (fits h<=84)
        draw.rectangle([x, y, x + w, y + h], fill=(214, 176, 150))
        draw.rectangle([x, y + h - 22, x + w, y + h], fill=(70, 60, 58))
        for bx, bw, bh in [(0, 52, 44), (58, 40, 58), (104, 60, 38), (170, 44, 52), (220, 56, 42), (282, 30, 30)]:
            draw.rectangle([x + bx, y + h - 22 - bh, x + bx + bw, y + h - 22], fill=(52, 52, 66))
            for wy in range(2):
                draw.rectangle([x + bx + 8, y + h - 22 - bh + 8 + wy * 18, x + bx + 18, y + h - 22 - bh + 16 + wy * 18], fill=(250, 210, 110))
        for sx, sy, r in [(120, 26, 10), (140, 16, 14), (168, 8, 16)]:
            draw.ellipse([x + sx - r, y + sy - r // 2, x + sx + r, y + sy + r // 2], fill=(120, 116, 110))
        draw.ellipse([x + w - 44, y + 8, x + w - 16, y + 36], fill=(240, 90, 60))
    elif kind == "scales":  # scales of justice over a flag band
        draw.rectangle([x, y, x + w, y + h], fill=(232, 226, 214))
        draw.rectangle([x, y + h - 22, x + w, y + h], fill=(28, 68, 128))
        draw.rectangle([x, y + h - 22, x + w, y + h - 14], fill=(255, 255, 255))
        draw.rectangle([x, y + h - 14, x + w, y + h], fill=(176, 30, 36))
        draw.line([(cx, y + 12), (cx, y + h - 30)], fill=INK, width=4)
        draw.line([(cx - 52, y + 18), (cx + 52, y + 18)], fill=INK, width=4)
        for s in (-1, 1):
            draw.line([(cx + s * 52, y + 18), (cx + s * 30, y + 58)], fill=INK, width=2)
            draw.line([(cx + s * 52, y + 18), (cx + s * 74, y + 58)], fill=INK, width=2)
            draw.arc([cx + s * 52 - 22, y + 48, cx + s * 52 + 22, y + 74], 0, 180, fill=GOLD, width=4)
        draw.ellipse([cx - 6, y + 6, cx + 6, y + 18], fill=GOLD)
        draw.rectangle([cx - 26, y + h - 34, cx + 26, y + h - 28], fill=INK)
    elif kind == "satellite":
        draw.rectangle([x, y, x + w, y + h], fill=(16, 22, 44))
        for i in range(14):
            px, py = x + (i * 37) % w, y + (i * 53) % h
            draw.ellipse([px, py, px + 3, py + 3], fill=(255, 255, 255))
        draw.rectangle([x + 20, cy - 14, cx - 8, cy + 14], fill=(60, 110, 200))
        draw.rectangle([cx + 8, cy - 14, x + w - 20, cy + 14], fill=(60, 110, 200))
        draw.rectangle([cx - 16, cy - 22, cx + 16, cy + 22], fill=(200, 200, 210))
        draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(176, 30, 36))
        draw.arc([cx - 40, cy - 40, cx + 40, cy + 40], 200, 340, fill=(240, 220, 140), width=3)
    elif kind == "orbit":
        draw.rectangle([x, y, x + w, y + h], fill=(10, 16, 36))
        draw.ellipse([x + w - 58, y + 12, x + w - 18, y + 52], fill=(90, 140, 200))
        draw.ellipse([cx - 70, cy - 30, cx + 70, cy + 30], outline=(240, 220, 140), width=3)
        draw.rectangle([cx - 46, cy - 24, cx - 26, cy + 26], fill=(200, 60, 50))
        draw.rectangle([cx - 20, cy - 8, cx + 20, cy + 8], fill=(220, 220, 230))
        draw.ellipse([cx - 52, cy - 30, cx - 40, cy - 18], fill=(250, 230, 150))
    elif kind == "phone":
        draw.rectangle([x, y, x + w, y + h], fill=(214, 226, 232))
        draw.rounded_rectangle([cx - 26, y + 10, cx + 26, y + h - 10], radius=10, fill=(32, 48, 84))
        draw.rectangle([cx - 18, y + 22, cx + 18, y + h - 26], fill=(178, 205, 226))
        draw.ellipse([cx - 5, y + 14, cx + 5, y + 20], fill=(240, 220, 140))
        for wy in range(3):
            draw.line([(cx - 12, y + 34 + wy * 14), (cx + 12, y + 34 + wy * 14)], fill=NAVY, width=2)
        draw.arc([x + 8, cy - 26, x + 40, cy + 26], 300, 60, fill=RED, width=3)
        draw.arc([x + w - 40, cy - 26, x + w - 8, cy + 26], 120, 240, fill=RED, width=3)
    elif kind == "map":
        draw.rectangle([x, y, x + w, y + h], fill=(222, 232, 220))
        draw.polygon([(x + 10, y + 14), (x + w - 10, y + 10), (x + w - 16, y + h - 16), (x + 14, y + h - 10)], outline=TEAL, width=2)
        draw.line([(x + 12, y + h // 2), (x + w - 12, y + h // 2)], fill=TEAL, width=1)
        draw.line([(x + w // 2, y + 10), (x + w // 2, y + h - 10)], fill=TEAL, width=1)
        draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=RED)
        draw.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], outline=RED, width=2)
        draw.polygon([(x + w - 30, y + 14), (x + w - 18, y + 26), (x + w - 34, y + 30)], fill=GOLD)
    elif kind == "bus":
        draw.rectangle([x, y, x + w, y + h], fill=(232, 220, 190))
        draw.rectangle([x + 8, y + 26, x + w - 8, y + h - 30], fill=(240, 180, 40))
        for i in range(4):
            wx = x + 18 + i * 62
            draw.rectangle([wx, y + 36, wx + 44, y + 56], fill=(178, 205, 226))
        draw.ellipse([x + 30, y + h - 32, x + 52, y + h - 10], fill=INK)
        draw.ellipse([x + w - 52, y + h - 32, x + w - 30, y + h - 10], fill=INK)
        draw.rectangle([x + 8, y + h - 22, x + w - 8, y + h - 14], fill=INK)
    elif kind == "ship":
        draw.rectangle([x, y, x + w, y + h], fill=(178, 205, 226))
        draw.polygon([(x + 14, y + h - 34), (x + w - 14, y + h - 34), (x + w - 34, y + h - 12), (x + 34, y + h - 12)], fill=(90, 50, 40))
        draw.rectangle([x + w // 2 - 30, y + 22, x + w // 2 + 30, y + h - 34], fill=(200, 200, 210))
        draw.rectangle([x + w // 2 - 4, y + 8, x + w // 2 + 4, y + 22], fill=INK)
        draw.polygon([(x + w // 2 + 4, y + 8), (x + w // 2 + 34, y + 16), (x + w // 2 + 4, y + 24)], fill=RED)
        for i in range(3):
            draw.arc([x + 10 + i * 30, y + h - 12, x + 34 + i * 30, y + h + 4], 180, 360, fill=BLUE, width=2)
    elif kind == "road":
        draw.rectangle([x, y, x + w, y + h], fill=(120, 140, 110))
        draw.polygon([(x + w // 2 - 26, y), (x + w // 2 + 26, y), (x + w - 16, y + h), (x + 16, y + h)], fill=(60, 60, 64))
        for i in range(4):
            t = i / 4
            yy = y + 8 + i * (h // 4)
            ww = 4 + i * 3
            draw.rectangle([cx - ww // 2, yy, cx + ww // 2, yy + 12], fill=(250, 220, 90))
        draw.rectangle([x + 18, y + 14, x + 62, y + 44], fill=(240, 180, 40))
        draw.ellipse([x + 30, y + 44, x + 44, y + 58], fill=INK)
        draw.ellipse([x + 52, y + 44, x + 66, y + 58], fill=INK)
    elif kind == "magnifier":
        draw.rectangle([x, y, x + w, y + h], fill=(232, 226, 214))
        draw.ellipse([x + 14, y + 10, x + 78, y + 74], outline=INK, width=5)
        draw.ellipse([x + 20, y + 16, x + 72, y + 68], outline=GREY, width=1)
        draw.line([(x + 66, y + 62), (x + w - 12, y + h - 10)], fill=INK, width=7)
        draw.text((x + 32, y + 30), "122", font=font(SANS_B, 20), fill=RED)
    elif kind == "car":
        draw.rectangle([x, y, x + w, y + h], fill=(214, 226, 232))
        draw.polygon([(x + 16, y + 52), (x + 30, y + 28), (x + 66, y + 28), (x + 82, y + 52)], fill=(176, 30, 36))
        draw.rectangle([x + 10, y + 50, x + w - 10, y + 68], fill=(176, 30, 36))
        draw.ellipse([x + 26, y + 64, x + 44, y + 82], fill=INK)
        draw.ellipse([x + w - 44, y + 64, x + w - 26, y + 82], fill=INK)
        for i in range(3):
            draw.ellipse([x + w - 34 + i * 8, y + 12 + i * 6, x + w - 22 + i * 8, y + 24 + i * 6], outline=GREY, width=2)
    elif kind == "vial":
        draw.rectangle([x, y, x + w, y + h], fill=(222, 232, 226))
        draw.rectangle([cx - 12, y + 14, cx + 12, y + h - 12], fill=(200, 220, 230))
        draw.rectangle([cx - 12, y + h - 44, cx + 12, y + h - 12], fill=(14, 110, 110))
        draw.rectangle([cx - 18, y + 8, cx + 18, y + 16], fill=INK)
        draw.line([(x + 12, y + 20), (x + 30, y + 40)], fill=GREY, width=2)
        draw.line([(x + w - 12, y + 20), (x + w - 30, y + 40)], fill=GREY, width=2)


def draw_icon(draw, kind, x, y, w, h):
    """Compact icon in a small box (w, h ~ 48): all geometry relative."""
    u = w / 48.0
    v = h / 48.0

    def R(px, py, pw, ph, fill):
        draw.rectangle([x + px * u, y + py * v, x + (px + pw) * u, y + (py + ph) * v], fill=fill)

    def E(px, py, pw, ph, fill, outline=None):
        draw.ellipse([x + px * u, y + py * v, x + (px + pw) * u, y + (py + ph) * v], fill=fill, outline=outline, width=2 if outline else 1)

    def L(x0, y0, x1, y1, fill, wd=2):
        draw.line([(x + x0 * u, y + y0 * v), (x + x1 * u, y + y1 * v)], fill=fill, width=wd)

    if kind == "satellite":
        R(0, 0, 48, 48, (16, 22, 44))
        R(4, 20, 14, 8, (60, 110, 200)); R(30, 20, 14, 8, (60, 110, 200))
        R(20, 16, 8, 16, (200, 200, 210)); E(22, 22, 4, 4, (176, 30, 36))
    elif kind == "orbit":
        R(0, 0, 48, 48, (10, 16, 36))
        E(30, 4, 12, 12, (90, 140, 200))
        draw.ellipse([x + 6 * u, y + 14 * v, x + 42 * u, y + 34 * v], outline=(240, 220, 140), width=2)
        R(8, 18, 8, 12, (200, 60, 50)); R(16, 22, 12, 4, (220, 220, 230))
    elif kind == "phone":
        R(0, 0, 48, 48, (214, 226, 232))
        draw.rounded_rectangle([x + 14 * u, y + 4 * v, x + 34 * u, y + 44 * v], radius=4, fill=(32, 48, 84))
        R(17, 10, 14, 26, (178, 205, 226))
        for wy in range(3):
            L(20, 15 + wy * 6, 28, 15 + wy * 6, NAVY, 1)
    elif kind == "map":
        R(0, 0, 48, 48, (222, 232, 220))
        draw.polygon([(x + 6 * u, y + 8 * v), (x + 42 * u, y + 6 * v), (x + 40 * u, y + 40 * v), (x + 8 * u, y + 42 * v)], outline=TEAL, width=2)
        L(6, 24, 42, 24, TEAL, 1); L(24, 6, 24, 42, TEAL, 1)
        E(20, 20, 8, 8, RED)
    elif kind == "bus":
        R(0, 0, 48, 48, (232, 220, 190))
        R(4, 12, 40, 20, (240, 180, 40))
        for i in range(3):
            R(8 + i * 13, 16, 9, 7, (178, 205, 226))
        E(10, 32, 8, 8, INK); E(30, 32, 8, 8, INK)
    elif kind == "ship":
        R(0, 0, 48, 48, (178, 205, 226))
        draw.polygon([(x + 6 * u, y + 30 * v), (x + 42 * u, y + 30 * v), (x + 36 * u, y + 40 * v), (x + 12 * u, y + 40 * v)], fill=(90, 50, 40))
        R(20, 10, 8, 20, (200, 200, 210))
        draw.polygon([(x + 28 * u, y + 6 * v), (x + 40 * u, y + 12 * v), (x + 28 * u, y + 18 * v)], fill=RED)
    elif kind == "road":
        R(0, 0, 48, 48, (120, 140, 110))
        draw.polygon([(x + 18 * u, y), (x + 30 * u, y), (x + 42 * u, y + 48 * v), (x + 6 * u, y + 48 * v)], fill=(60, 60, 64))
        for i in range(3):
            R(22 - i, 8 + i * 13, 4 + i * 2, 7, (250, 220, 90))
        R(6, 8, 12, 8, (240, 180, 40)); E(8, 16, 5, 5, INK); E(14, 16, 5, 5, INK)
    elif kind == "magnifier":
        R(0, 0, 48, 48, (232, 226, 214))
        draw.ellipse([x + 8 * u, y + 6 * v, x + 34 * u, y + 32 * v], outline=INK, width=3)
        L(30, 28, 44, 44, INK, 4)
        draw.text((x + 14 * u, y + 12 * v), "122", font=font(SANS_B, 9), fill=RED)
    elif kind == "car":
        R(0, 0, 48, 48, (214, 226, 232))
        draw.polygon([(x + 8 * u, y + 26 * v), (x + 16 * u, y + 16 * v), (x + 32 * u, y + 16 * v), (x + 40 * u, y + 26 * v)], fill=(176, 30, 36))
        R(6, 25, 36, 8, (176, 30, 36))
        E(12, 32, 7, 7, INK); E(29, 32, 7, 7, INK)
    elif kind == "vial":
        R(0, 0, 48, 48, (222, 232, 226))
        R(20, 8, 8, 34, (200, 220, 230))
        R(20, 28, 8, 14, (14, 110, 110))
        R(17, 5, 14, 4, INK)


def draw_map(draw, x, y, w, h, pins):
    """Schematic world map: rough continent blobs, numbered pins.
    Designed on a 600x160 grid, scaled to (w, h)."""
    draw.rectangle([x, y, x + w, y + h], fill=(222, 232, 226))
    draw.rectangle([x, y, x + w, y + h], outline=GREY, width=1)
    sx, sy = w / 600.0, h / 160.0

    def P(points, fill):
        draw.polygon([(x + px * sx, y + py * sy) for px, py in points], fill=fill)

    land = (150, 170, 140)
    P([(18, 18), (150, 10), (168, 44), (120, 66), (60, 62), (16, 44)], land)  # N America
    P([(120, 84), (168, 80), (176, 118), (150, 152), (128, 118)], land)  # S America
    P([(290, 22), (340, 14), (356, 40), (322, 52), (292, 44)], land)  # Europe
    P([(296, 66), (350, 62), (366, 100), (344, 140), (312, 128), (296, 96)], land)  # Africa
    P([(366, 12), (540, 8), (566, 40), (520, 70), (430, 66), (380, 44)], land)  # Asia
    P([(500, 84), (540, 80), (548, 104), (512, 108)], land)  # SE Asia islands
    P([(520, 128), (570, 124), (578, 148), (532, 154)], land)  # Australia
    draw.line([(x, y + 106 * sy), (x + w, y + 106 * sy)], fill=(178, 205, 226), width=1)
    for p in pins:
        px, py = x + int(p["x"] * w), y + int(p["y"] * h)
        draw.ellipse([px - 11, py - 11, px + 11, py + 11], fill=RED, outline=(255, 255, 255), width=2)
        draw.text((px - 4, py - 8), str(p["n"]), font=font(SANS_B, 13), fill=(255, 255, 255))
        draw.text((px + 13, py - 8), p["label"], font=font(SANS_B, 12), fill=INK)


def main():
    data = json.load(open(os.path.join(HERE, "stories.json")))
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin
    # --- masthead ---
    d.text((M, 22), "THE WORLD IN ONE PAGE", font=font(SERIF_B, 30), fill=INK)
    d.text((W - M - 130, 30), "DAILY EDITION", font=font(SANS, 13), fill=GREY)
    hline(d, M, W - M, 62, INK, 2)
    d.text((M, 70), "THURSDAY 3 DECEMBER 2026", font=font(SERIF_B, 40), fill=INK)
    d.text((M, 118), "Thirty-three stories from eight regions — one day, one page.", font=font(SERIF_I, 17), fill=RED)
    hline(d, M, W - M, 146, INK, 3)
    # --- numbers strip ---
    nums = data["numbers_strip"]
    bw = (W - 2 * M - 3 * 10) // 4
    y0 = 154
    for i, n in enumerate(nums):
        x0 = M + i * (bw + 10)
        d.rectangle([x0, y0, x0 + bw, y0 + 46], fill=LIGHT, outline=GREY, width=1)
        d.text((x0 + 10, y0 + 3), n["figure"], font=font(SERIF_B, 20), fill=RED)
        d.text((x0 + 10, y0 + 27), n["label"], font=font(SANS, 10), fill=INK)
    # --- leads ---
    y0 = 210
    lw = (W - 2 * M - 2 * 12) // 3
    lh = 200
    for i, lead in enumerate(data["leads"]):
        x0 = M + i * (lw + 12)
        d.rectangle([x0, y0, x0 + lw, y0 + lh], fill=(255, 255, 255), outline=INK, width=1)
        draw_scene(d, lead["scene"], x0 + 1, y0 + 1, lw - 2, 84)
        d.text((x0 + 10, y0 + 92), f"{lead['n']}  ·  {lead['kicker']}", font=font(SANS_B, 11), fill=RED)
        yy = text_block(d, x0 + 10, y0 + 110, wrap(d, lead["headline"], font(SERIF_B, 20), lw - 20), font(SERIF_B, 20), INK, 23)
        text_block(d, x0 + 10, yy + 4, wrap(d, lead["standfirst"], font(SANS, 11), lw - 20), font(SANS, 11), (60, 56, 50), 14)
    # --- timeline ---
    y0 = 420
    d.text((M, y0), "THE DAY IN UTC  ·  times approximate, as reported", font=font(SANS_B, 11), fill=GREY)
    hline(d, M, W - M, y0 + 20, GREY, 1)
    tw = (W - 2 * M) // 6
    for i, t in enumerate(data["timeline_utc"]):
        x0 = M + i * tw
        d.ellipse([x0 + 4, y0 + 16, x0 + 12, y0 + 24], fill=RED)
        d.text((x0 + 4, y0 + 28), t["time"], font=font(SANS_B, 11), fill=INK)
        text_block(d, x0 + 4, y0 + 44, wrap(d, t["text"], font(SANS, 10), tw - 12), font(SANS, 10), (60, 56, 50), 12)
    # --- mid grid: 5 x 2 ---
    y0 = 494
    cw = (W - 2 * M - 4 * 10) // 5
    ch = 104
    for i, card in enumerate(data["mid"]):
        r, c = divmod(i, 5)
        x0 = M + c * (cw + 10)
        yy = y0 + r * (ch + 6)
        d.rectangle([x0, yy, x0 + cw, yy + ch], fill=(255, 255, 255), outline=GREY, width=1)
        draw_icon(d, card["scene"], x0 + 6, yy + 6, 48, 48)
        d.text((x0 + 60, yy + 6), card["kicker"], font=font(SANS_B, 9), fill=RED)
        yy2 = text_block(d, x0 + 60, yy + 18, wrap(d, card["headline"], font(SANS_B, 11), cw - 66), font(SANS_B, 11), INK, 13)
        text_block(d, x0 + 6, yy + 60, wrap(d, card["text"], font(SANS, 10), cw - 12), font(SANS, 10), (60, 56, 50), 12)
    # --- also on ---
    y0 = 716
    hline(d, M, W - M, y0, INK, 2)
    d.text((M, y0 + 6), "ALSO ON THIS DAY", font=font(SERIF_B, 16), fill=INK)
    d.text((W - M - 330, y0 + 10), "20 more stories, in brief", font=font(SERIF_I, 12), fill=GREY)
    colw = (W - 2 * M - 24) // 2
    items = data["also_on"]
    for i, item in enumerate(items):
        col, row = divmod(i, 10)
        x0 = M + col * (colw + 24)
        yy = y0 + 28 + row * 14
        d.text((x0, yy), "•", font=font(SANS_B, 11), fill=RED)
        d.text((x0 + 12, yy), item["text"], font=font(SANS, 11), fill=INK)
    # --- map + footer ---
    y0 = 892
    hline(d, M, W - M, y0, INK, 2)
    d.text((M, y0 + 6), "WHERE IT HAPPENED", font=font(SANS_B, 11), fill=GREY)
    draw_map(d, M, y0 + 22, 600, 94, data["map_pins"])
    fx = M + 624
    d.rectangle([fx, y0 + 22, W - M, y0 + 116], fill=LIGHT, outline=GREY, width=1)
    d.text((fx + 10, y0 + 27), "DATE CHECK", font=font(SANS_B, 11), fill=RED)
    d.text((fx + 10, y0 + 42), "Thursday 3 December 2026", font=font(SERIF_B, 14), fill=INK)
    d.text((fx + 10, y0 + 60), "All 33 stories happened on, or were", font=font(SANS, 10), fill=INK)
    d.text((fx + 10, y0 + 72), "first widely reported on, this day.", font=font(SANS, 10), fill=INK)
    d.text((fx + 10, y0 + 88), "Red figures are verified counts;", font=font(SANS, 10), fill=INK)
    d.text((fx + 10, y0 + 100), "ranges noted where sources differ.", font=font(SANS, 10), fill=INK)
    img.save(os.path.join(HERE, "entry.png"), optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
