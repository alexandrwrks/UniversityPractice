from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

SIZE = (1000, 620)
INK = "#263444"


def font(size):
    for name in ("arial.ttf", "DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default(size=size)


def output(name):
    folder = Path("outputs")
    folder.mkdir(exist_ok=True)
    return folder / (name + ".png")


def plot(name, curves, xlim, ylim, xlabel="x", ylabel="y", *, nodes=None,
         fill=None, open_points=(), guides=()):
    image = Image.new("RGB", SIZE, "white")
    draw = ImageDraw.Draw(image)
    left, top, right, bottom = 93, 34, 960, 505
    axis_font = font(22)
    xmin, xmax = xlim
    ymin, ymax = ylim

    def pixels(x, y):
        return (left + (x-xmin)/(xmax-xmin)*(right-left),
                bottom - (y-ymin)/(ymax-ymin)*(bottom-top))

    if fill is not None:
        xs, ys = fill
        area = [(xs[0], 0), *zip(xs, ys), (xs[-1], 0)]
        draw.polygon([pixels(x, y) for x, y in area], fill="#e1eff8")
    for x in np.linspace(*xlim, 7):
        px, _ = pixels(x, ymin)
        draw.line((px, top, px, bottom), fill="#e3e7ec")
        draw.text((px, bottom+10), f"{x:.3g}", font=axis_font, fill=INK, anchor="mt")
    for y in np.linspace(*ylim, 7):
        _, py = pixels(xmin, y)
        draw.line((left, py, right, py), fill="#e3e7ec")
        draw.text((left-9, py), f"{y:.3g}", font=axis_font, fill=INK, anchor="rm")
    if xmin <= 0 <= xmax:
        draw.line([pixels(0, ymin), pixels(0, ymax)], fill="#8793a0", width=2)
    if ymin <= 0 <= ymax:
        draw.line([pixels(xmin, 0), pixels(xmax, 0)], fill="#8793a0", width=2)
    for x in guides:
        px, _ = pixels(x, ymin)
        for py in range(top, bottom, 14):
            draw.line((px, py, px, min(py + 8, bottom)), fill="#b14b36", width=2)

    for label, xs, ys, color in curves:
        draw.line([pixels(x, y) for x, y in zip(xs, ys)], fill=color, width=4)
    if nodes is not None:
        for x, y in zip(*nodes):
            px, py = pixels(x, y)
            draw.ellipse((px-5, py-5, px+5, py+5), fill=INK, outline="white")
    for x, y in open_points:
        px, py = pixels(x, y)
        draw.ellipse((px-7, py-7, px+7, py+7), fill="white", outline="#265b8e", width=3)
    draw.rectangle((left, top, right, bottom), outline="#8192a3", width=1)
    draw.text((right, bottom+40), xlabel, font=axis_font, fill=INK, anchor="rt")
    draw.text((left, 6), ylabel, font=axis_font, fill=INK, anchor="lt")
    legend_x = left
    for label, _, _, color in curves:
        if label:
            draw.line((legend_x, 585, legend_x+28, 585), fill=color, width=4)
            draw.text((legend_x+35, 585), label, font=axis_font, fill=INK, anchor="lm")
            legend_x += 62 + int(draw.textlength(label, font=axis_font))
    path = output(name)
    image.save(path)
    return path
