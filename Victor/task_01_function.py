"""1.1, вариант 18: f(x) = sqrt(x) * sin(x)."""
import numpy as np

from plotting import plot


def function(x):
    return np.sqrt(x) * np.sin(x)


def main():
    x = np.linspace(0, 4 * np.pi, 721)
    zeros = np.arange(5) * np.pi
    y = function(x)
    envelope = np.sqrt(x)
    assert np.allclose(function(zeros), 0)
    assert np.all(np.abs(y) <= envelope + 1e-12)

    curves = [
        ("f(x)", x, y, "#265b8e"),
        ("Огибающие", x, envelope, "#8793a0"),
        ("", x, -envelope, "#8793a0"),
    ]
    print(plot("01_function", curves, (0, 4 * np.pi), (-4, 4),
               nodes=(zeros, np.zeros_like(zeros))))
    print("Область определения: x >= 0. Нули: x = k*pi, k = 0, 1, ...")


if __name__ == "__main__":
    main()
