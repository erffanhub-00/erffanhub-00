#!/usr/bin/env python3
"""Covers: cheat-terminal, net-tester, website posts."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path.home() / "workspace/erffan-hub-brand-assets"
CREAM, PAPER, INK, MUTED = "#EEE9DF", "#FFFDF5", "#111111", "#5a544a"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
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


def chip(d, text):
    f = ImageFont.truetype(BOLD, 30)
    tw = d.textlength(text, font=f)
    d.rounded_rectangle([101, 101, 101 + tw + 44, 165], radius=32, fill=INK)
    d.rounded_rectangle([96, 96, 96 + tw + 44, 160], radius=32, fill=PAPER,
                        outline=INK, width=5)
    d.text((118, 110), text, font=f, fill=INK)


def icon_card(d):
    d.rounded_rectangle([110, 314, 350, 524], radius=28, fill=INK)
    d.rounded_rectangle([96, 300, 336, 510], radius=28, fill="#0B2E2A",
                        outline=INK, width=7)


def cheat():
    img, d = base("#E3C6FF")
    chip(d, "#Tools")
    icon_card(d)
    d.text((216, 360), ">_", font=ImageFont.truetype(MONO, 96), fill="#8DFFB0",
           anchor="ma")
    fa(d, (1080, 210), "چیت‌شیت توی ترمینال", 60)
    fa(d, (1080, 320), "دستورها، بدون ترک کردن ترمینال", 36, MUTED, False)
    img.save(OUT / "cheat-terminal-cover.png")
    print("cheat-terminal-cover.png")


def net():
    img, d = base("#B8E8E8")
    chip(d, "#Tools")
    icon_card(d)
    for i, h in enumerate([50, 90, 130, 170]):
        x = 140 + i * 48
        d.rounded_rectangle([x, 470 - h, x + 32, 470], radius=8,
                            fill="#8DFFB0", outline=INK, width=4)
    fa(d, (1080, 210), "شبکه‌ات رو تست کن", 64)
    fa(d, (1080, 320), "پینگ، سرعت و سلامت اتصال، یکجا", 36, MUTED, False)
    img.save(OUT / "net-tester-cover.png")
    print("net-tester-cover.png")


def site():
    img, d = base("#FADD7C")
    chip(d, "#Showcase")
    icon_card(d)
    d.text((216, 375), "EH", font=ImageFont.truetype(MONO, 92), fill="#8DFFB0",
           anchor="ma")
    fa(d, (1080, 210), "سایت من", 72)
    fa(d, (1080, 320), "همه پروژه‌ها و گیست‌ها، یکجا", 36, MUTED, False)
    img.save(OUT / "website-cover.png")
    print("website-cover.png")


if __name__ == "__main__":
    cheat(); net(); site()
