"""Thay tên nhân vật Scuti "Phat" -> "Khai" trong ảnh manga / ảnh chụp màn hình.

Mỗi mục: (file, hộp chữ "Phat" x0, y_top, x1, y_bottom (pixel), font). Phủ màu nền, vẽ "Khai"
cùng chiều cao chữ hoa, giữ nguyên dấu câu xung quanh.
  python tools/rename_in_images.py [--dry OUT_DIR]
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

H = Path(__file__).resolve().parent.parent
F = "C:/Windows/Fonts/"
JOBS = [
    ("comic/v2-page-4.png", 238, 197, 268, 208, "arialbd.ttf"),
    ("images/page-4.jpg", 283, 235, 318, 248, "arialbd.ttf"),
    ("images/comics-revise.jpg", 472, 196, 486, 202, "arialbd.ttf"),
    ("images/comics-settings.jpg", 676, 586, 708, 598, "segoeui.ttf"),
    ("images/comics-revise.jpg", 322, 570, 347, 579, "segoeui.ttf"),
    ("images/comics-revise.jpg", 463, 570, 487, 579, "segoeui.ttf"),
    ("images/task-result.jpg", 443, 940, 482, 954, "segoeui.ttf"),
]
SMALL_LABEL = ("images/comics-revise.jpg", 440, 195, 500, 215)  # nhãn "Phat:" nhỏ trong ảnh trang 4


def fit(font, cap):
    size = 6
    while True:
        bb = ImageFont.truetype(F + font, size + 1).getbbox("K")
        if bb[3] - bb[1] > cap: return ImageFont.truetype(F + font, size)
        size += 1


def replace(im, x0, y0, x1, y1, font, text="Khai"):
    a = np.asarray(im).astype(int)
    pad = a[y0 - 3:y1 + 4, x0 - 2:x1 + 3].reshape(-1, 3)
    lum = pad.mean(axis=1)
    bg = tuple(int(v) for v in np.median(pad[lum > np.percentile(lum, 60)], axis=0))
    ink = tuple(int(v) for v in pad[lum.argmin()])
    ImageDraw.Draw(im).rectangle([x0 - 1, y0 - 2, x1, y1 + 2], fill=bg)
    # vẽ chữ to rồi thu về đúng hộp của chữ cũ (giữ khoảng cách với chữ xung quanh)
    fnt = fit(font, 4 * (y1 - y0 + 1))
    bb = fnt.getbbox(text)
    m = Image.new("L", (bb[2] + 4, bb[3] + 4), 0)
    ImageDraw.Draw(m).text((0, 0), text, font=fnt, fill=255)
    m = m.crop(m.getbbox()).resize((x1 - x0 + 1, y1 - y0 + 1), Image.LANCZOS)
    im.paste(Image.new("RGB", m.size, ink), (x0, y0), m)


def run(dry):
    cache = {}
    for f, x0, y0, x1, y1, font in JOBS:
        im = cache.setdefault(f, Image.open(H / f).convert("RGB"))
        replace(im, x0, y0, x1, y1, font)
    # nhãn nhỏ: tự tìm hộp chữ tối trong vùng
    f, X0, Y0, X1, Y1 = SMALL_LABEL
    im = cache.setdefault(f, Image.open(H / f).convert("RGB"))
    a = np.asarray(im.convert("L"))[Y0:Y1, X0:X1] < 110
    ys, xs = np.where(a)
    print("small label box", X0 + xs.min(), Y0 + ys.min(), X0 + xs.max(), Y0 + ys.max())
    if not dry:
        for f, im in cache.items():
            p = H / f
            im.save(p, quality=93) if p.suffix == ".jpg" else im.save(p)
    return cache


if __name__ == "__main__":
    dry = "--dry" in sys.argv
    c = run(dry)
    if dry:
        out = Path(sys.argv[-1])
        for f, im in c.items(): im.save(out / (Path(f).stem + ".png"))
