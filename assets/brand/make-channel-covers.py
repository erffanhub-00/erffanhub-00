#!/usr/bin/env python3
"""Welcome + cheat-sheet post covers, each made for its post."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HOME = Path.home()
OUT = HOME / "workspace/erffan-hub-brand-assets"
MEDIA = HOME / "workspace/imagine_media"
CHANNEL = MEDIA / "media-generation-erffan-hub-channel-pixel-0-9f9aa1b9-1818-44d7-97a2-066eaf86bc87.webp"
CREAM, PAPER, INK, YELLOW, MUTED = "#EEE9DF", "#FFFDF5", "#111111", "#FADD7C", "#5a544a"
PASTELS = ["#B8C6FF", "#E3C6FF", "#B8E6B8", "#FFE3B8", "#FADD7C"]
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


def chip(d, x, y, text, fill):
    f = ImageFont.truetype(BOLD, 32)
    tw = d.textlength(text, font=f)
    d.rounded_rectangle([x + 5, y + 5, x + tw + 49, y + 73], radius=34, fill=INK)
    d.rounded_rectangle([x, y, x + tw + 44, y + 68], radius=34, fill=fill,
                        outline=INK, width=5)
    d.text((x + 22, y + 14), text, font=f, fill=INK)
    return x + tw + 60


def fa(d, xy, text, size, fill=INK, black=True):
    d.text(xy, text, font=ImageFont.truetype(FA_BLACK if black else FA_BOLD, size),
           fill=fill, anchor="ra", direction="rtl", language="fa")


def welcome():
    img, d = base(PAPER)
    # title block top-right, nothing overlaps anything
    d.text((1080, 110), "ERFFAN HUB", font=ImageFont.truetype(BOLD, 72),
           fill=INK, anchor="ra")
    fa(d, (1080, 205), "خوش اومدی", 56)
    fa(d, (1080, 300), "منبع همه‌چیز برای سازنده‌های خودآموز", 36, MUTED, False)
    # no chips on this cover: clean title block only
    # pixel monitor card left
    d.rounded_rectangle([104, 140, 404, 500], radius=28, fill=INK)
    d.rounded_rectangle([88, 124, 388, 484], radius=28, fill="#0B2E2A",
                        outline=INK, width=7)
    mon = Image.open(CHANNEL).convert("RGB").resize((284, 344), Image.LANCZOS)
    mask = Image.new("L", (284, 344), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, 284, 344], radius=20, fill=255)
    img.paste(mon, (96, 132), mask)
    img.save(OUT / "welcome-cover.png")
    print("welcome-cover.png")


def cheat():
    img, d = base("#E3C6FF")
    chip(d, 96, 96, "#CheatSheet", PAPER)
    fa(d, (1080, 190), "دستورها رو حفظ نکن", 72)
    fa(d, (1080, 300), "حرفه‌ای اونیه که سریع پیداشون می‌کنه", 38, MUTED, False)
    x = 96
    for label in ["Git", "Linux", "PowerShell", "Docker"]:
        f = ImageFont.truetype(MONO, 36)
        tw = d.textlength(label, font=f)
        d.rounded_rectangle([x + 6, 436, x + tw + 54, 512], radius=22, fill=INK)
        d.rounded_rectangle([x, 430, x + tw + 48, 506], radius=22, fill=PAPER,
                            outline=INK, width=5)
        d.text((x + 24, 447), label, font=f, fill=INK)
        x += tw + 72
    img.save(OUT / "cheatsheet-cover.png")
    print("cheatsheet-cover.png")


if __name__ == "__main__":
    welcome()
    cheat()
