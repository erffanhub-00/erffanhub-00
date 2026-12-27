#!/usr/bin/env python3
"""Covers for post-bot, music player and Omarchy guide posts."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HOME = Path.home()
OUT = HOME / "workspace/erffan-hub-brand-assets"
CREAM, PAPER, INK, MUTED = "#EEE9DF", "#FFFDF5", "#111111", "#5a544a"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FA_BLACK = "/usr/share/fonts/truetype/noto/NotoKufiArabic-Black.ttf"
FA_BOLD = "/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf"


def base(fill):
    img = Image.new("RGB", (1200, 630), CREAM)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([72, 72, 1144, 574], radius=36, fill=INK)
    d.rounded_rectangle([56, 56, 1128, 558], radius=36, fill=fill,
                        outline=INK, width=8)
    return img, d


def fa(d, xy, text, size, fill=INK, black=True):
    d.text(xy, text, font=ImageFont.truetype(FA_BLACK if black else FA_BOLD, size),
           fill=fill, anchor="ra", direction="rtl", language="fa")


def shelf_chip(d, text):
    f = ImageFont.truetype(BOLD, 30)
    tw = d.textlength(text, font=f)
    d.rounded_rectangle([101, 101, 101 + tw + 44, 165], radius=32, fill=INK)
    d.rounded_rectangle([96, 96, 96 + tw + 44, 160], radius=32, fill=PAPER,
                        outline=INK, width=5)
    d.text((118, 110), text, font=f, fill=INK)


def icon_card(d, box):
    x0, y0, x1, y1 = box
    d.rounded_rectangle([x0 + 14, y0 + 14, x1 + 14, y1 + 14], radius=28, fill=INK)
    d.rounded_rectangle(box, radius=28, fill="#0B2E2A", outline=INK, width=7)


def post_bot():
    img, d = base("#B8E6B8")
    shelf_chip(d, "#Tools")
    icon_card(d, [96, 300, 336, 510])
    # paper plane
    d.polygon([(140, 420), (300, 350), (240, 490), (200, 440)], fill="#FADD7C",
              outline=INK, width=6)
    d.line([(200, 440), (300, 350)], fill=INK, width=6)
    fa(d, (1080, 210), "پیام‌ساز کانال", 72)
    fa(d, (1080, 320), "پستت رو بساز، پیش‌نمایش ببین، منتشر کن", 36, MUTED, False)
    img.save(OUT / "post-bot-cover.png")
    print("post-bot-cover.png")


def music():
    img, d = base("#FFD6E8")
    shelf_chip(d, "#Tools")
    icon_card(d, [96, 300, 336, 510])
    # music note
    d.ellipse([150, 440, 210, 490], fill="#FADD7C", outline=INK, width=6)
    d.rectangle([202, 340, 214, 462], fill="#FADD7C", outline=INK, width=5)
    d.polygon([(214, 340), (290, 365), (290, 410), (214, 385)], fill="#B8C6FF",
              outline=INK, width=5)
    fa(d, (1080, 210), "پخش‌کننده موزیک", 64)
    fa(d, (1080, 320), "موزیک‌های کانالت، یه پلیر تمیز برای خودت", 36, MUTED, False)
    img.save(OUT / "music-player-cover.png")
    print("music-player-cover.png")


def omarchy():
    img, d = base("#B8C6FF")
    shelf_chip(d, "#Learn")
    icon_card(d, [96, 300, 336, 510])
    d.text((216, 360), ">_", font=ImageFont.truetype(BOLD, 110), fill="#8DFFB0",
           anchor="ma")
    fa(d, (1080, 210), "لینوکس از کجا شروع کنم؟", 54)
    fa(d, (1080, 320), "راهنمای فارسی اومارچی، قدم‌به‌قدم", 36, MUTED, False)
    img.save(OUT / "omarchy-cover.png")
    print("omarchy-cover.png")


if __name__ == "__main__":
    post_bot()
    music()
    omarchy()
