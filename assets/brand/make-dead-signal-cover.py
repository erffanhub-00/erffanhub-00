#!/usr/bin/env python3
"""DEAD SIGNAL post cover, made for this post in the site standard."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HOME = Path.home()
OUT = HOME / "workspace/erffan-hub-brand-assets/dead-signal-cover.png"
CREAM, PAPER, INK, YELLOW, MUTED = "#EEE9DF", "#FFFDF5", "#111111", "#FADD7C", "#5a544a"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
FA_BLACK = "/usr/share/fonts/truetype/noto/NotoKufiArabic-Black.ttf"
FA_BOLD = "/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf"


def main():
    w, h = 1200, 630
    img = Image.new("RGB", (w, h), CREAM)
    d = ImageDraw.Draw(img)
    # main yellow card
    d.rounded_rectangle([72, 72, 1144, 574], radius=36, fill=INK)
    d.rounded_rectangle([56, 56, 1128, 558], radius=36, fill=YELLOW,
                        outline=INK, width=8)
    # dark game screen card on the left
    d.rounded_rectangle([108, 152, 432, 492], radius=28, fill=INK)
    d.rounded_rectangle([92, 136, 416, 476], radius=28, fill="#0B2E2A",
                        outline=INK, width=7)
    # signal trail + packets + NULL
    trail = [(140, 410), (210, 410), (210, 320), (300, 320), (300, 230), (380, 230)]
    d.line(trail, fill="#3FB950", width=14, joint="curve")
    for x, y in [(210, 320), (300, 230), (380, 230)]:
        d.rounded_rectangle([x - 17, y - 17, x + 17, y + 17], radius=6,
                            fill="#FADD7C", outline=INK, width=4)
    d.ellipse([118, 388, 162, 432], fill="#F85149", outline=INK, width=5)
    d.text((254, 162), "60s", font=ImageFont.truetype(MONO, 54), fill="#8DFFB0",
           anchor="ma")
    # text block right
    d.text((1080, 150), "DEAD SIGNAL", font=ImageFont.truetype(BOLD, 68),
           fill=INK, anchor="ra")
    d.text((1080, 252), "شبکه داره می‌میره",
           font=ImageFont.truetype(FA_BLACK, 52), fill=INK, anchor="ra",
           direction="rtl", language="fa")
    d.text((1080, 330), "۶۰ ثانیه وقت داری؛ پکت جمع کن و فرار کن",
           font=ImageFont.truetype(FA_BOLD, 34), fill=MUTED, anchor="ra",
           direction="rtl", language="fa")
    # showcase chip
    chip = "#Showcase"
    f = ImageFont.truetype(BOLD, 32)
    tw = d.textlength(chip, font=f)
    d.rounded_rectangle([1080 - tw - 39, 425, 1085, 493], radius=34, fill=INK)
    d.rounded_rectangle([1080 - tw - 44, 420, 1080, 488], radius=34,
                        fill=PAPER, outline=INK, width=5)
    d.text((1058, 434), chip, font=f, fill=INK, anchor="ra")
    img.save(OUT)
    print(OUT.name, img.size)


if __name__ == "__main__":
    main()
