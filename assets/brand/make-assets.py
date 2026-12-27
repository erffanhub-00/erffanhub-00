#!/usr/bin/env python3
"""Erffan Hub cover/banner set in the site's jellykit standard.

Cream #EEE9DF, 2px-equivalent black borders (scaled up for images),
hard offset shadows, pale yellow #FADD7C, pastel shelf tiles. The loved
pixel-art subjects stay exactly as they are, framed as site cards.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HOME = Path.home()
OUT = HOME / "workspace/erffan-hub-brand-assets"
MEDIA = HOME / "workspace/imagine_media"
CHANNEL = MEDIA / "media-generation-erffan-hub-channel-pixel-0-9f9aa1b9-1818-44d7-97a2-066eaf86bc87.webp"
GROUP = MEDIA / "media-generation-erffan-hub-group-pixel-0-62308950-09e8-4b1e-b3bb-a05aa43ac2ec.webp"
BOT = MEDIA / "media-generation-erffan-hub-bot-pixel-0-edcd7f73-63cf-4037-aa4f-ea57a138a2cf.webp"

CREAM = "#EEE9DF"
PAPER = "#FFFDF5"
INK = "#111111"
YELLOW = "#FADD7C"
MUTED = "#5a544a"
PASTELS = ["#B8C6FF", "#E3C6FF", "#B8E6B8", "#FFE3B8", "#FADD7C"]
SHELVES = ["#Learn", "#CheatSheet", "#Tools", "#Help", "#Showcase"]

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
FA_BLACK = "/usr/share/fonts/truetype/noto/NotoKufiArabic-Black.ttf"
FA_BOLD = "/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def card(base, box, fill=PAPER, radius=28, border=7, shadow=14):
    x0, y0, x1, y1 = box
    d = ImageDraw.Draw(base)
    d.rounded_rectangle([x0 + shadow, y0 + shadow, x1 + shadow, y1 + shadow],
                        radius=radius, fill=INK)
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=INK, width=border)
    return d


def paste_cover(base, src, box, radius=22):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    img = Image.open(src).convert("RGB")
    scale = max(w / img.width, h / img.height)
    img = img.resize((round(img.width * scale), round(img.height * scale)),
                     Image.LANCZOS)
    left = (img.width - w) // 2
    top = (img.height - h) // 2
    img = img.crop((left, top, left + w, top + h))
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, w, h], radius=radius, fill=255)
    base.paste(img, (x0, y0), mask)


def dots(d, x, y, r=13, gap=44):
    for i, c in enumerate(PASTELS):
        cx = x + i * gap
        d.ellipse([cx - r, y - r, cx + r, y + r], fill=c, outline=INK, width=4)


def chip(d, x, y, text, fill, size=30):
    f = font(BOLD, size)
    tw = d.textlength(text, font=f)
    pad_x, h = 22, size + 26
    d.rounded_rectangle([x + 5, y + 5, x + tw + pad_x * 2 + 5, y + h + 5],
                        radius=h // 2, fill=INK)
    d.rounded_rectangle([x, y, x + tw + pad_x * 2, y + h],
                        radius=h // 2, fill=fill, outline=INK, width=4)
    d.text((x + pad_x, y + 11), text, font=f, fill=INK)
    return x + tw + pad_x * 2 + 16


def profile(src, name):
    img = Image.new("RGB", (1024, 1024), CREAM)
    d = ImageDraw.Draw(img)
    dots(d, 92, 78)
    dots(d, 92, 946)
    card(img, [86, 118, 924, 906], radius=42, border=9, shadow=18)
    paste_cover(img, src, [104, 136, 906, 888], radius=34)
    img.save(OUT / name)
    print(name, img.size)


def banner(name, w, h, title_size, sub, mono_line=None):
    img = Image.new("RGB", (w, h), CREAM)
    d = ImageDraw.Draw(img)
    margin = round(h * 0.11)
    # pixel subject card on the right
    card_w = round(h * 0.78)
    x1 = w - margin - 16
    x0 = x1 - card_w
    card(img, [x0, margin, x1, h - margin], radius=30, border=7, shadow=14)
    paste_cover(img, CHANNEL, [x0 + 14, margin + 14, x1 - 14, h - margin - 14], radius=22)
    # title block on the left
    tx = margin
    ty = margin + 6
    if mono_line:
        chip(d, tx, ty, mono_line, PAPER, size=round(h * 0.052))
        ty += round(h * 0.16)
    d.text((tx, ty), "ERFFAN HUB", font=font(BOLD, title_size), fill=INK)
    ty += title_size + round(h * 0.045)
    d.text((tx, ty), sub, font=font(FA_BOLD, round(h * 0.085)), fill=MUTED,
           direction="rtl", language="fa")
    ty += round(h * 0.17)
    cx = tx
    for shelf, color in zip(SHELVES, PASTELS):
        cx = chip(d, cx, ty, shelf, color, size=round(h * 0.048))
        if cx > x0 - 180:
            break
    img.save(OUT / name)
    print(name, img.size)


def post_cover():
    w, h = 1200, 630
    img = Image.new("RGB", (w, h), CREAM)
    d = ImageDraw.Draw(img)
    card(img, [56, 56, 1144, 560], fill=YELLOW, radius=34, border=8, shadow=16)
    chip(d, 96, 96, "#Showcase", PAPER, size=32)
    d.text((1104, 210), "عنوان پست اینجا", font=font(FA_BLACK, 84), fill=INK,
           anchor="ra", direction="rtl", language="fa")
    d.text((1104, 330), "یک خط توضیح کوتاه و روشن", font=font(FA_BOLD, 40),
           fill=MUTED, anchor="ra", direction="rtl", language="fa")
    d.text((96, 452), "ERFFAN HUB", font=font(BOLD, 44), fill=INK)
    dots(d, 880, 478, r=14, gap=48)
    img.save(OUT / "post-cover-template.png")
    print("post-cover-template.png", img.size)


if __name__ == "__main__":
    profile(CHANNEL, "profile-channel.png")
    profile(GROUP, "profile-group.png")
    profile(BOT, "profile-bot.png")
    profile(CHANNEL, "x-profile.png")
    banner("x-banner.png", 1500, 500, 92, "منبع همه‌چیز برای سازنده‌های خودآموز")
    banner("github-banner.png", 1600, 420, 84,
           "منبع همه‌چیز برای سازنده‌های خودآموز", mono_line="~/erffan-hub $ whoami")
    post_cover()
