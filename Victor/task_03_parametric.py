"""1.3, вариант 4: улитка Паскаля при a > 0 и b > 0."""
import numpy as np

from plotting import plot


def curve(t, a=1, b=2):
    radius = a * np.cos(t) + b
    return radius * np.cos(t), radius * np.sin(t)


def main():
    a, b = 1, 2
    t = np.linspace(0, 2 * np.pi, 721)
    x, y = curve(t, a, b)
    assert np.allclose([x[0], y[0]], [x[-1], y[-1]])
    assert np.allclose(np.hypot(x, y), b + a * np.cos(t))
    points = curve(np.array([0, np.pi / 2, np.pi, 3 * np.pi / 2]), a, b)

    # Масштаб координат одинаковый по обеим осям.
    half_x = 2.6 * 867 / 471
    print(plot("03_parametric", [("a = 1, b = 2", x, y, "#265b8e")],
               (1 - half_x, 1 + half_x), (-2.6, 2.6), nodes=points))
    print("При a = 1, b = 2 радиус r(t) меняется от 1 до 3.")


if __name__ == "__main__":
    main()
