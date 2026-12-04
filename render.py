#!/usr/bin/env python3
"""Render entry.png for news-image-20261203 v4 — 'The World in One Day'.

Draws a 1024x1024 broadsheet: 40 dated, sourced Dec 3 stories across
13 regions, 13 drawn scene cards, a numbers strip, a UTC day timeline
and a DATE CHECK strip. Pure PIL drawing; the shipped main.py is stdlib-only
and only copies this pre-rendered image.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 232)
INK = (25, 25, 25)
GREY = (96, 92, 84)
RED = (166, 30, 30)
NAVY = (30, 58, 95)
TEAL = (15, 107, 92)
GOLD = (176, 126, 30)
LIGHT = (238, 232, 216)
RULE = (180, 172, 152)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def f(path, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, path), size)


SERIF_B = lambda s: f("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: f("DejaVuSans-Bold.ttf", s)
SANS = lambda s: f("DejaVuSans.ttf", s)

REGION_COLOR = {
    "NORTH AMERICA": (30, 58, 95), "EUROPE": (107, 79, 161),
    "UKRAINE": (107, 79, 161),
    "MIDDLE EAST": (166, 106, 0), "EAST ASIA": (176, 42, 42),
    "SOUTH ASIA": (15, 107, 92), "WEST AFRICA": (138, 90, 0),
    "AFRICA": (74, 124, 47), "LATIN AMERICA": (194, 85, 27),
    "OCEANIA": (14, 124, 134), "SPACE": (58, 58, 110),
    "TECH": (85, 85, 85), "SPORT": (47, 107, 47), "CULTURE": (142, 47, 107),
}

CONF_COLOR = {"CONFIRMED": (30, 122, 52), "REPORTED": (176, 126, 30),
              "OFFICIAL": (30, 58, 95)}


def wrap(draw, text, font, max_w):
    """Greedy word wrap; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, font, max_w, fill, leading=None, max_lines=None):
    lines = wrap(draw, text, font, max_w)
    if max_lines:
        lines = lines[:max_lines]
    lh = leading or int(font.size * 1.22)
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


def pill(draw, x, y, text, font, bg, fg=(255, 255, 255), pad_x=6, pad_y=2):
    w = int(draw.textlength(text, font=font)) + 2 * pad_x
    h = font.size + 2 * pad_y
    draw.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=bg)
    draw.text((x + pad_x, y + pad_y - 1), text, font=font, fill=fg)
    return w


def fit_text(draw, text, font, max_w):
    """Clip text with an ellipsis so it never overflows max_w."""
    if draw.textlength(text, font=font) <= max_w:
        return text
    while text and draw.textlength(text + "…", font=font) > max_w:
        text = text[:-1]
    return text + "…"


# ---------------------------------------------------------------- scenes
def scene_sky(d, x, y, w, h, top, bot):
    for i in range(h):
        t = i / max(1, h - 1)
        c = tuple(int(top[k] + (bot[k] - top[k]) * t) for k in range(3))
        d.line([(x, y + i), (x + w, y + i)], fill=c)


def scene_kyiv(d, x, y, w, h):
    scene_sky(d, x, y, w, h, (38, 44, 66), (120, 96, 80))
    d.ellipse([x + w - 26, y + 8, x + w - 8, y + 26], fill=(232, 200, 120))
    for bx, bh, bw in [(0, 52, 16), (18, 66, 14), (34, 44, 18), (54, 72, 14),
                       (70, 50, 16), (88, 62, 14)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(28, 28, 34))
        for wy in range(y + h - bh + 6, y + h - 4, 10):
            d.rectangle([x + bx + 3, wy, x + bx + 6, wy + 5], fill=(240, 200, 90))
    # smoke + blast
    d.ellipse([x + 30, y + 6, x + 52, y + 30], fill=(90, 84, 78))
    d.ellipse([x + 44, y + 16, x + 68, y + 42], fill=(120, 112, 100))
    d.polygon([(x + 58, y + 34), (x + 66, y + 52), (x + 74, y + 34),
               (x + 82, y + 52), (x + 74, y + 62), (x + 58, y + 62)],
              fill=(235, 120, 30))
    d.rectangle([x, y + h - 4, x + w, y + h], fill=(20, 20, 24))


def scene_kim(d, x, y, w, h):
    scene_sky(d, x, y, w, h, (150, 40, 40), (210, 120, 80))
    d.ellipse([x + 8, y + 6, x + 30, y + 28], fill=(240, 210, 130))
    # great-wall battlements
    d.polygon([(x, y + h - 34), (x + 22, y + h - 52), (x + 48, y + h - 40),
               (x + 72, y + h - 56), (x + 104, y + h - 38), (x + w, y + h - 44),
               (x + w, y + h), (x, y + h)], fill=(120, 70, 50))
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(96, 52, 38))
    for fx in (14, 44, 74):
        d.polygon([(x + fx, y + 34), (x + fx + 26, y + 40), (x + fx, y + 46)],
                  fill=(200, 30, 30))
        d.line([(x + fx, y + 34), (x + fx, y + 62)], fill=(60, 30, 20), width=2)
    # train
    d.rounded_rectangle([x + 30, y + h - 26, x + 96, y + h - 6], radius=6,
                        fill=(30, 90, 60))
    for wx in range(x + 36, x + 92, 12):
        d.rectangle([wx, y + h - 22, wx + 7, y + h - 14], fill=(220, 235, 220))
    d.ellipse([x + 38, y + h - 8, x + 46, y + h], fill=(20, 20, 20))
    d.ellipse([x + 80, y + h - 8, x + 88, y + h], fill=(20, 20, 20))


def scene_boat(d, x, y, w, h):
    scene_sky(d, x, y, w, h, (70, 110, 150), (190, 210, 225))
    for wy, col in [(h - 26, (40, 90, 130)), (h - 18, (60, 120, 160)),
                    (h - 10, (40, 90, 130))]:
        for k in range(0, w, 26):
            d.arc([x + k - 8, y + wy, x + k + 18, y + wy + 14], 180, 360, fill=col, width=3)
    d.polygon([(x + 18, y + h - 40), (x + 88, y + h - 40), (x + 80, y + h - 26),
               (x + 26, y + h - 26)], fill=(120, 70, 40))
    d.rectangle([x + 48, y + h - 58, x + 52, y + h - 40], fill=(90, 60, 30))
    d.polygon([(x + 52, y + h - 58), (x + 70, y + h - 52), (x + 52, y + h - 46)],
              fill=(200, 40, 40))
    for px in (30, 44, 60, 74):
        d.ellipse([x + px, y + h - 50, x + px + 7, y + h - 43], fill=(40, 40, 40))
    d.ellipse([x + w - 26, y + 10, x + w - 8, y + 28], outline=(220, 60, 40), width=4)
    d.ellipse([x + w - 21, y + 15, x + w - 13, y + 23], outline=(220, 60, 40), width=2)


def scene_tanker(d, x, y, w, h):
    scene_sky(d, x, y, w, h, (90, 120, 150), (200, 215, 225))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(50, 100, 140))
    for k in range(0, w, 22):
        d.arc([x + k - 6, y + h - 22, x + k + 16, y + h - 8], 180, 360,
              fill=(220, 235, 245), width=2)
    d.rectangle([x + 12, y + h - 52, x + 88, y + h - 30], fill=(150, 50, 40))
    d.rectangle([x + 66, y + h - 66, x + 88, y + h - 52], fill=(220, 220, 210))
    d.rectangle([x + 18, y + h - 60, x + 22, y + h - 52], fill=(80, 80, 80))
    d.ellipse([x + 82, y + 8, x + 100, y + 20], fill=(60, 60, 70))
    d.rectangle([x + 84, y + 18, x + 86, y + 26], fill=(60, 60, 70))
    d.line([(x + 76, y + 14), (x + 106, y + 14)], fill=(60, 60, 70), width=2)
    d.ellipse([x + 92, y + 30, x + 96, y + 34], fill=(240, 200, 60))


def scene_capitol(d, x, y, w, h):
    scene_sky(d, x, y, w, h, (210, 215, 225), (240, 238, 228))
    d.rectangle([x + 8, y + h - 30, x + w - 8, y + h - 14], fill=(235, 232, 222))
    d.rectangle([x + 14, y + h - 52, x + w - 14, y + h - 30], fill=(245, 242, 232))
    d.ellipse([x + w // 2 - 18, y + h - 74, x + w // 2 + 18, y + h - 42],
              fill=(245, 242, 232))
    d.rectangle([x + w // 2 - 2, y + h - 84, x + w // 2 + 2, y + h - 72],
                fill=(120, 110, 90))
    for cx in range(x + 22, x + w - 18, 12):
        d.rectangle([cx, y + h - 50, cx + 5, y + h - 30], fill=(200, 195, 180))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(90, 120, 70))
    d.text((x + 8, y + 6), "419–4", font=SANS_B(15), fill=RED)


def scene_parliament(d, x, y, w, h):
    scene_sky(d, x, y, w, h, (200, 150, 90), (240, 200, 130))
    d.ellipse([x + w - 28, y + 6, x + w - 8, y + 26], fill=(245, 220, 140))
    d.rectangle([x + 6, y + h - 40, x + w - 6, y + h - 16], fill=(190, 90, 50))
    d.polygon([(x + 10, y + h - 40), (x + w // 2, y + h - 66),
               (x + w - 10, y + h - 40)], fill=(150, 60, 40))
    for cx in range(x + 16, x + w - 12, 14):
        d.rectangle([cx, y + h - 36, cx + 6, y + h - 16], fill=(250, 240, 220))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(120, 90, 60))
    d.rectangle([x + w // 2 - 12, y + 8, x + w // 2 + 12, y + 30], fill=(255, 255, 255),
                outline=(30, 58, 95), width=2)
    d.text((x + w // 2 - 8, y + 11), "363", font=SANS_B(10), fill=NAVY)
    d.text((x + w // 2 - 8, y + 21), "166", font=SANS_B(9), fill=RED)


def scene_rocket(d, x, y, w, h):
    scene_sky(d, x, y, w, h, (16, 22, 48), (40, 60, 110))
    for sx, sy in [(10, 10), (30, 26), (70, 8), (92, 30), (52, 16), (86, 52)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(255, 255, 255))
    cx = x + w // 2
    d.polygon([(cx - 12, y + 18), (cx + 12, y + 18), (cx + 10, y + 58),
               (cx - 10, y + 58)], fill=(225, 225, 230))
    d.polygon([(cx - 12, y + 18), (cx, y + 2), (cx + 12, y + 18)], fill=(200, 40, 40))
    d.ellipse([cx - 6, y + 28, cx + 6, y + 40], fill=(60, 140, 200))
    d.polygon([(cx - 12, y + 48), (cx - 22, y + 66), (cx - 10, y + 60)],
              fill=(200, 40, 40))
    d.polygon([(cx + 12, y + 48), (cx + 22, y + 66), (cx + 10, y + 60)],
              fill=(200, 40, 40))
    d.polygon([(cx - 5, y + 58), (cx + 5, y + 58), (cx + 9, y + h - 6),
               (cx - 9, y + h - 6)], fill=(240, 160, 40))
    d.ellipse([x + 12, y + h - 26, x + 34, y + h - 8], outline=(255, 255, 255), width=2)
    d.ellipse([x + 16, y + h - 22, x + 30, y + h - 12], fill=(120, 160, 200))


def scene_aid(d, x, y, w, h):
    scene_sky(d, x, y, w, h, (210, 180, 120), (240, 215, 170))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(190, 150, 95))
    d.rectangle([x + 14, y + h - 52, x + 62, y + h - 26], fill=(240, 235, 220))
    d.rectangle([x + 62, y + h - 46, x + 82, y + h - 26], fill=(200, 60, 50))
    d.rectangle([x + 66, y + h - 42, x + 76, y + h - 34], fill=(200, 220, 240))
    d.ellipse([x + 24, y + h - 26, x + 34, y + h - 16], fill=(30, 30, 30))
    d.ellipse([x + 64, y + h - 26, x + 74, y + h - 16], fill=(30, 30, 30))
    d.ellipse([x + 84, y + h - 60, x + w - 10, y + h - 40], fill=(255, 255, 255))
    d.ellipse([x + 92, y + h - 52, x + w - 16, y + h - 44], fill=(255, 255, 255))
    d.text((x + 86, y + 6), "✚", font=SANS_B(14), fill=RED)


def scene_airport(d, x, y, w, h):
    scene_sky(d, x, y, w, h, (120, 160, 200), (215, 228, 240))
    d.ellipse([x + 10, y + 8, x + 34, y + 26], fill=(245, 240, 200))
    d.polygon([(x + 52, y + 26), (x + 66, y + 18), (x + 96, y + 22),
               (x + 66, y + 30)], fill=(240, 240, 240))
    d.polygon([(x + 60, y + 24), (x + 70, y + 12), (x + 74, y + 24)],
              fill=(240, 240, 240))
    d.polygon([(x + 60, y + 26), (x + 70, y + 38), (x + 74, y + 26)],
              fill=(220, 220, 220))
    d.rectangle([x + 8, y + h - 34, x + w - 8, y + h - 18], fill=(200, 205, 210))
    d.polygon([(x + 14, y + h - 34), (x + w // 2, y + h - 52),
               (x + w - 14, y + h - 34)], fill=(150, 160, 170))
    for wx in range(x + 18, x + w - 16, 14):
        d.rectangle([wx, y + h - 30, wx + 8, y + h - 22], fill=(120, 180, 220))
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(90, 90, 95))
    d.line([(x + 8, y + h - 9), (x + w - 8, y + h - 9)], fill=(240, 220, 60), width=2)


def scene_storm(d, x, y, w, h):
    scene_sky(d, x, y, w, h, (70, 80, 100), (150, 160, 175))
    d.ellipse([x + 8, y + 6, x + 44, y + 30], fill=(60, 64, 78))
    d.ellipse([x + 30, y + 2, x + 66, y + 26], fill=(80, 84, 98))
    d.ellipse([x + 58, y + 10, x + 92, y + 30], fill=(60, 64, 78))
    for rx in range(x + 14, x + w - 8, 14):
        d.line([(rx, y + 36), (rx - 4, y + 48)], fill=(120, 160, 220), width=2)
    d.polygon([(x + 22, y + 52), (x + 28, y + 66), (x + 20, y + 66)],
              fill=(240, 220, 60))
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(90, 120, 150))
    d.rounded_rectangle([x + 30, y + h - 34, x + 76, y + h - 22], radius=5,
                        fill=(180, 40, 40))
    d.rectangle([x + 38, y + h - 32, x + 52, y + h - 27], fill=(180, 220, 240))
    d.ellipse([x + 36, y + h - 24, x + 44, y + h - 16], fill=(25, 25, 25))
    d.ellipse([x + 62, y + h - 24, x + 70, y + h - 16], fill=(25, 25, 25))


def scene_road(d, x, y, w, h):
    scene_sky(d, x, y, w, h, (200, 190, 160), (235, 225, 200))
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(70, 70, 75))
    for lx in range(x + 6, x + w, 20):
        d.rectangle([lx, y + h - 16, lx + 10, y + h - 13], fill=(240, 220, 80))
    d.ellipse([x + w - 30, y + 6, x + w - 10, y + 26], fill=(240, 200, 90))
    d.rectangle([x + 10, y + h - 56, x + 56, y + h - 32], fill=(200, 200, 205))
    d.ellipse([x + 56, y + h - 52, x + 66, y + h - 32], fill=(200, 200, 205))
    d.ellipse([x + 18, y + h - 34, x + 28, y + h - 24], fill=(25, 25, 25))
    d.ellipse([x + 42, y + h - 34, x + 52, y + h - 24], fill=(25, 25, 25))
    d.polygon([(x + 62, y + h - 44), (x + 84, y + h - 44), (x + 90, y + h - 30),
               (x + 62, y + h - 30)], fill=(200, 60, 50))
    d.rectangle([x + 70, y + h - 42, x + 80, y + h - 36], fill=(200, 220, 240))


def scene_gas(d, x, y, w, h):
    scene_sky(d, x, y, w, h, (60, 70, 90), (140, 150, 165))
    d.rectangle([x, y + h - 24, x + w, y + h], fill=(50, 55, 60))
    d.polygon([(x + 16, y + h - 24), (x + 30, y + h - 62), (x + 44, y + h - 62),
               (x + 58, y + h - 24)], fill=(120, 125, 130))
    for ry in range(y + h - 56, y + h - 26, 8):
        d.line([(x + 20, ry), (x + 54, ry)], fill=(90, 95, 100), width=1)
    d.polygon([(cx, cy) for cx, cy in [
        (x + w // 2, y + 8), (x + w // 2 + 10, y + 26), (x + w // 2 + 5, y + 26),
        (x + w // 2 + 12, y + 40), (x + w // 2, y + 52), (x + w // 2 - 12, y + 40),
        (x + w // 2 - 5, y + 26), (x + w // 2 - 10, y + 26)]],
        fill=(240, 140, 30))
    d.polygon([(x + w // 2 - 4, y + 26), (x + w // 2 + 4, y + 26),
               (x + w // 2, y + 40)], fill=(250, 210, 80))


def scene_satellite(d, x, y, w, h):
    scene_sky(d, x, y, w, h, (10, 14, 34), (30, 44, 80))
    for sx, sy in [(8, 8), (26, 20), (70, 6), (92, 22), (48, 10), (84, 44),
                   (14, 40), (60, 34)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(255, 255, 255))
    d.ellipse([x - 30, y + h - 30, x + 40, y + h + 40], fill=(40, 90, 140))
    d.ellipse([x - 30, y + h - 30, x + 40, y + h + 40], outline=(120, 180, 220), width=2)
    d.ellipse([x + 14, y + h - 18, x + 90, y + h + 34], outline=(200, 200, 220), width=1)
    cx, cy = x + w // 2 + 8, y + 34
    d.rectangle([cx - 18, cy - 8, cx - 4, cy + 8], fill=(40, 90, 180))
    d.rectangle([cx + 4, cy - 8, cx + 18, cy + 8], fill=(40, 90, 180))
    d.rectangle([cx - 4, cy - 6, cx + 4, cy + 6], fill=(220, 220, 225))
    d.polygon([(cx - 2, cy - 14), (cx + 2, cy - 14), (cx, cy - 20)], fill=(240, 200, 60))
    d.polygon([(cx - 14, cy + 14), (cx - 8, cy + 8), (cx - 8, cy + 16)],
              fill=(240, 120, 40))


SCENES = {"kyiv": scene_kyiv, "kim": scene_kim, "boat": scene_boat,
          "tanker": scene_tanker, "capitol": scene_capitol,
          "parliament": scene_parliament, "rocket": scene_rocket,
          "aid": scene_aid, "airport": scene_airport, "storm": scene_storm,
          "road": scene_road, "gas": scene_gas, "satellite": scene_satellite}

# ---------------------------------------------------------------- data
LEADS = [
    ("UKRAINE", "Russian strikes kill 25 across Ukraine; German embassy in Kyiv hit",
     "Reuters · BBC", "2 DEC, toll conf. 3 DEC", "CONFIRMED", "kyiv"),
    ("EAST ASIA", "Kim wraps first state visit to China; Xi–Kim tea, deeper ties vowed",
     "AP · KCNA", "KCNA reported 3 DEC", "CONFIRMED", "kim"),
    ("WEST AFRICA", "Mauritania boat toll put at 224; IOM: 100+ presumed dead",
     "BBC · IOM", "Toll update 3 DEC 00:31 UTC", "CONFIRMED", "boat"),
    ("MIDDLE EAST", "EU boards shadow-fleet tanker Soufia 1 off Oman — first Atalanta boarding",
     "AP · EU NAVFOR", "1 DEC; AP report 3 DEC", "REPORTED", "tanker"),
    ("NORTH AMERICA", "House passes second Epstein files bill 419–4; judge OKs $35M estate deal",
     "AP · Reuters", "3 DEC", "OFFICIAL", "capitol"),
    ("SOUTH ASIA", "Lok Sabha passes Delimitation Bill 363–166; Modi hails landmark bills",
     "studmentor · Pollar", "3 DEC", "OFFICIAL", "parliament"),
]

CHIPS = [
    ("GERMANY'S €6.7BN SPACE SHIELD", "Europe · Reuters · 3 DEC", "rocket"),
    ("SYRIA CLEARED FOR US MILITARY AID", "Middle East · Reuters · 3 DEC", "aid"),
    ("JFK TERMINAL 6 OPENS — $4.2BN", "North America · Pollar · 3 DEC", "airport"),
    ("CALIFORNIA STORM: FLOODS, MUDSLIDES", "North America · voxorb · 3 DEC", "storm"),
    ("GUMLA TANKER CRASH KILLS 11", "South Asia · voxorb · 3 DEC", "road"),
    ("NZ GAS WARNING: $2BN, 10,000 JOBS", "Oceania · news-world · 3 DEC", "gas"),
    ("PENTAGON: CHINA SPACE-WEAPON TEST", "Space · Pollar · 3 DEC", "satellite"),
]

BRIEFS = [
    ("NORTH AMERICA", "Nvidia chief Huang grilled in Congress over China chips", "Reuters"),
    ("MIDDLE EAST", "Israeli troops demolish six settler outposts in West Bank", "Reuters"),
    ("WEST AFRICA", "Senegal asks TikTok to remove migrant-boat content", "Reuters"),
    ("EUROPE", "Russia: Ukraine used Albanian coast in attacks on its vessels off Libya", "Reuters"),
    ("EUROPE", "Nobel Peace Prize body chief denied new term days before ceremony", "Reuters"),
    ("MIDDLE EAST", "Hezbollah supporters protest in Beirut for second night", "Reuters"),
    ("NORTH AMERICA", "Rubio warns Ukraine war spillover carries 'unimaginable' dangers", "Reuters"),
    ("MIDDLE EAST", "UN inquiry: Israel may have committed war crimes in Lebanon", "UN"),
    ("MIDDLE EAST", "Washington Post: Iran used Starlink in attacks on US forces", "WaPo"),
    ("NORTH AMERICA", "Fort Hood gunman: appeals court clears execution; federal judge halts it", "AP"),
    ("AFRICA", "South Africa beat Bangladesh by six wickets in first ODI", "studmentor"),
    ("EUROPE", "Dutch PM: US plan to tighten ASML exports 'extremely unwise'", "simplelife"),
    ("EAST ASIA", "Taiwan: Chen Zhenzhou detained over alleged CCP funding", "simplelife"),
    ("NORTH AMERICA", "Trump urges Congress to pass $1.5TN defence budget", "simplelife"),
    ("LATIN AMERICA", "Tribunal rejects Argentina bid to halt Falklands oil drilling", "theairmedia"),
    ("MIDDLE EAST", "Israeli settlers set fire to churches in West Bank", "theairmedia"),
    ("EUROPE", "OpenAI models solve UK's 'hardest' cybersecurity test", "simplelife"),
    ("NORTH AMERICA", "California sues Kalshi over sports betting", "Bloomberg Law"),
    ("NORTH AMERICA", "Supreme Court weighs AR-15 bans", "Bloomberg Law"),
    ("SPORT", "McLaren sues Gordon Murray over F1 design rights", "archynetys"),
    ("TECH", "Xbox ends duplicate achievements across platforms", "archynetys"),
    ("CULTURE", "Taylor Swift honoured at THR Women in Entertainment gala", "archynetys"),
    ("NORTH AMERICA", "NASA: Kelvin waves lift Southern California sea levels in strong El Niño", "archynetys"),
    ("NORTH AMERICA", "Trump administration proposes ultra-processed food definition, school lunch overhaul", "archynetys"),
    ("EUROPE", "Pope Leo XIV weighs Davos main-speaker role on AI", "Pollar"),
    ("LATIN AMERICA", "Chile judge frees French athletes held over geoglyph photos", "BBC"),
    ("SOUTH ASIA", "Modi bills to expand parliament clear first hurdle", "studmentor"),
]

NUMBERS = [
    ("25", "killed in Ukraine strikes"),
    ("224", "dead in Mauritania boat"),
    ("419–4", "Epstein files bill vote"),
    ("363–166", "Delimitation Bill vote"),
    ("€6.7BN", "Germany space defence"),
    ("$4.2BN", "JFK Terminal 6 opens"),
]

TIMELINE = [
    ("00:31", "Mauritania boat toll put at 224"),
    ("00:35", "NASA: Kelvin waves lift sea levels"),
    ("00:49", "Xbox ends duplicate achievements"),
    ("01:04", "Ultra-processed food plan proposed"),
    ("01:18", "McLaren sues Gordon Murray"),
    ("01:28", "Kyiv strike toll confirmed at 25"),
]

PILLS = [("NORTH AMERICA", 11), ("EUROPE", 7), ("MIDDLE EAST", 7),
         ("EAST ASIA", 2), ("SOUTH ASIA", 3), ("WEST AFRICA", 2),
         ("AFRICA", 1), ("LATIN AMERICA", 2), ("OCEANIA", 1),
         ("SPACE", 1), ("TECH", 1), ("SPORT", 1), ("CULTURE", 1)]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 6], fill=RED)

    # ---- masthead
    d.text((16, 14), "THE WORLD IN ONE DAY", font=SERIF_B(42), fill=INK)
    d.text((W - 16, 16), "THURSDAY", font=SANS_B(19), fill=RED, anchor="ra")
    d.text((W - 16, 40), "3 DECEMBER 2026", font=SANS_B(24), fill=INK, anchor="ra")
    d.line([(16, 70), (W - 16, 70)], fill=RULE, width=2)
    d.text((16, 76), "40 sourced stories  ·  13 regions  ·  13 drawn scenes  ·  Every story dated & sourced",
           font=SANS_B(13), fill=NAVY)
    d.text((W - 16, 76), "ONE DAY · ONE IMAGE", font=SANS_B(12), fill=GREY, anchor="ra")

    # ---- numbers strip
    y = 94
    d.text((16, y), "THE DAY IN NUMBERS", font=SANS_B(12), fill=RED)
    y += 16
    col_w = (W - 32) / 6
    for i, (num, cap) in enumerate(NUMBERS):
        x = 16 + i * col_w
        d.rectangle([x, y, x + col_w - 8, y + 42], fill=LIGHT, outline=RULE)
        d.text((x + (col_w - 8) / 2, y + 3), num, font=SANS_B(19), fill=NAVY,
               anchor="ma")
        draw_wrapped(d, x + 7, y + 24, cap, SANS(10), col_w - 22, GREY,
                     leading=11, max_lines=2)
    # ---- deck
    y = 158
    d.text((16, y), "KYIV COUNTS 25 DEAD  —  KIM LEAVES CHINA  —  224 DEAD OFF MAURITANIA  —  EPSTEIN BILL PASSES 419–4",
           font=SANS_B(14), fill=INK)
    d.line([(16, 178), (W - 16, 178)], fill=INK, width=2)

    # ---- lead stories
    y = 184
    d.text((16, y), "LEAD STORIES", font=SANS_B(13), fill=RED)
    lx = W - 16
    for label in ("CONFIRMED", "REPORTED", "OFFICIAL"):
        wdt = int(d.textlength(label, font=SANS_B(9))) + 12
        lx -= wdt
        pill(d, lx, y - 1, label, SANS_B(9), CONF_COLOR[label])
        lx -= 8
    d.text((lx - 8, y), "HOW SURE:", font=SANS_B(10), fill=GREY, anchor="ra")

    card_w, card_h, gap = 325, 98, 8
    x0, y0 = 16, 202
    for i, (region, head, src, date, conf, scene) in enumerate(LEADS):
        cx = x0 + (i % 3) * (card_w + gap)
        cy = y0 + (i // 3) * (card_h + gap)
        d.rectangle([cx, cy, cx + card_w, cy + card_h], fill=(255, 255, 255),
                    outline=RULE)
        SCENES[scene](d, cx + 1, cy + 1, 102, card_h - 2)
        tx = cx + 112
        d.text((tx, cy + 6), region, font=SANS_B(10),
               fill=REGION_COLOR[region])
        pill(d, cx + card_w - 78, cy + 5, conf, SANS_B(8), CONF_COLOR[conf])
        draw_wrapped(d, tx, cy + 22, head, SANS_B(13), card_w - 122, INK,
                     leading=16, max_lines=3)
        d.text((tx, cy + card_h - 18),
               fit_text(d, f"{src}  ·  {date}", SANS(9), card_w - 122),
               font=SANS(9), fill=GREY)

    # ---- seven more scenes
    y = 408
    d.text((16, y), "SEVEN MORE SCENES FROM THE DAY", font=SANS_B(13), fill=RED)
    d.text((W - 16, y), "13 drawn scenes in all", font=SANS(11), fill=GREY, anchor="ra")
    chip_w, chip_h, cgap = 136, 100, 8
    cx0, cy0 = 12, 424
    for i, (cap, meta, scene) in enumerate(CHIPS):
        cx = cx0 + i * (chip_w + cgap)
        d.rectangle([cx, cy0, cx + chip_w, cy0 + chip_h], fill=(255, 255, 255),
                    outline=RULE)
        SCENES[scene](d, cx + 1, cy0 + 1, chip_w - 2, 58)
        draw_wrapped(d, cx + 6, cy0 + 61, cap, SANS_B(10), chip_w - 12, INK,
                     leading=11, max_lines=2)
        d.text((cx + 6, cy0 + chip_h - 12), meta, font=SANS(8), fill=GREY)

    # ---- briefs grid
    y = 528
    d.text((16, y), "THE DAY'S NEWS — 27 MORE STORIES", font=SANS_B(13), fill=RED)
    d.text((W - 16, y), "ALL DATED 3 DEC 2026", font=SANS_B(10), fill=GREY, anchor="ra")
    row_h, col_w2 = 35, 325
    gx, gy = 16, 546
    for i, (region, head, src) in enumerate(BRIEFS):
        cx = gx + (i % 3) * (col_w2 + gap)
        cy = gy + (i // 3) * row_h
        if i % 3:
            d.line([(cx - 4, cy + 2), (cx - 4, cy + row_h - 6)], fill=RULE, width=1)
        d.text((cx, cy), region, font=SANS_B(9), fill=REGION_COLOR[region])
        d.text((cx + 118, cy), "3 DEC", font=SANS_B(9), fill=GREY)
        d.text((cx + 158, cy), src, font=SANS(9), fill=GREY)
        draw_wrapped(d, cx, cy + 11, head, SANS(11), col_w2 - 6, INK,
                     leading=12, max_lines=2)

    # ---- region pills (two rows)
    y = 868
    d.line([(16, y), (W - 16, y)], fill=RULE, width=1)
    d.text((16, y + 5), "REGIONS:", font=SANS_B(10), fill=GREY)
    px = 78
    py = y + 3
    for name, n in PILLS:
        wdt = pill(d, px, py, f"{name} {n}", SANS_B(9), REGION_COLOR[name])
        px += wdt + 5
        if name == "WEST AFRICA":
            px = 78
            py += 17

    # ---- timeline
    y = 908
    d.text((16, y), "3 DEC — AS THE DAY UNFOLDED (UTC)", font=SANS_B(11), fill=RED)
    tl_y = y + 18
    d.line([(24, tl_y), (W - 24, tl_y)], fill=RULE, width=2)
    tw = (W - 32) / 6
    for i, (t, ev) in enumerate(TIMELINE):
        cx = 16 + i * tw + tw / 2
        d.ellipse([cx - 5, tl_y - 5, cx + 5, tl_y + 5], fill=RED)
        d.text((cx, tl_y + 8), t, font=SANS_B(11), fill=NAVY, anchor="ma")
        draw_wrapped(d, 16 + i * tw + 4, tl_y + 23, ev, SANS(9), tw - 10, INK,
                     leading=11, max_lines=2)

    # ---- date check + footer
    y = 972
    d.rectangle([16, y, W - 16, y + 20], fill=(252, 230, 225), outline=RED)
    d.text((24, y + 5), "DATE CHECK — NOT 3 DEC, EXCLUDED: Buffett died 1 Dec · Aleutian M7.5 quake 30 Nov · Mexico M6.8 30 Nov · Myanmar bus crash 29 Nov · Spain election 30 Nov · Estonia closure 30 Nov",
           font=SANS_B(8), fill=RED)
    d.text((W // 2, y + 25), "Sources: Reuters · AP · BBC · IOM · UN · Bloomberg Law · KCNA · WaPo · Pollar · studmentor · archynetys · simplelife · voxorb · theairmedia · news-world   —   make.fun news-image-20261203",
           font=SANS(9), fill=GREY, anchor="ma")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    size = os.path.getsize(out)
    print("saved", out, size, "bytes")
    if size > 1048576:
        img.convert("P", palette=Image.ADAPTIVE, colors=255).save(out, optimize=True)
        print("quantized to", os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
