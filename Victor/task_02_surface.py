"""1.2, вариант 10: z = exp(x*x + y) / (x + y)."""
import numpy as np
from PIL import Image, ImageDraw

from plotting import INK, SIZE, font, output


def surface(x, y):
    return np.exp(x * x + y) / (x + y)


def main():
    image = Image.new("RGB", SIZE, "white")
    draw = ImageDraw.Draw(image)
    points = np.linspace(-1.2, 1.2, 61)
    x, y = np.meshgrid(points, points)
    valid = np.abs(x + y) >= 0.35
    z = np.full_like(x, np.nan)
    z[valid] = surface(x[valid], y[valid])
    scale = np.nanmax(np.abs(z))

    def project(x, y, z):
        return 500 + 248 * x + 106 * y, 297 + 50 * x - 75 * y - 120 * z / scale

    colors = ("#265b8e", "#b56338")
    for sign, color in zip((-1, 1), colors):
        for X, Y, Z in ((x, y, z), (x.T, y.T, z.T)):
            for xx, yy, zz in zip(X[::3], Y[::3], Z[::3]):
                keep = np.isfinite(zz) & (sign * (xx + yy) > 0)
                if np.count_nonzero(keep) > 1:
                    draw.line([project(a, b, c) for a, b, c in
                               zip(xx[keep], yy[keep], zz[keep])], fill=color, width=2)

    origin = project(0, 0, 0)
    for endpoint, label in (((1.35, 0, 0), "x"), ((0, 1.35, 0), "y"), ((0, 0, scale), "z")):
        end = project(*endpoint)
        draw.line([origin, end], fill=INK, width=2)
        draw.text(end, label, fill=INK, font=font(22))
    draw.text((124, 568), "x + y < 0", fill=colors[0], font=font(24))
    draw.text((700, 568), "x + y > 0", fill=colors[1], font=font(24))
    assert np.all(np.sign(z[valid]) == np.sign((x + y)[valid]))
    image.save(output("02_surface"))
    print("Область определения: x + y != 0.")
    print("z(1, 1) =", surface(1, 1), "; z(-1, -1) =", surface(-1, -1))


if __name__ == "__main__":
    main()
