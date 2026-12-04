"""4.1, вариант 30: integral(x*x * sqrt(9-x*x), x=0..3)."""
import numpy as np

from plotting import plot


def integrand(x):
    return x * x * np.sqrt(np.maximum(0, 9 - x * x))


def simpson(n):
    if n < 2 or n % 2:
        raise ValueError("Число подынтервалов должно быть положительным и чётным.")
    t = np.linspace(0, np.pi / 2, n + 1)
    g = 81 * np.sin(t)**2 * np.cos(t)**2
    step = (np.pi / 2) / n
    return step * (g[0] + g[-1] + 4*g[1:-1:2].sum() + 2*g[2:-1:2].sum()) / 3


def main():
    exact = 81 * np.pi / 16
    result = simpson(2000)
    assert abs(result - exact) < 1e-12
    x = np.linspace(0, 3, 601)
    y = integrand(x)
    print("Точное значение: 81*pi/16 =", exact)
    print("Формула Симпсона после замены x = 3*sin(t):", result)
    print(plot("07_definite", [("f(x)", x, y, "#265b8e")],
               (0, 3), (0, 12), fill=(x, y)))


if __name__ == "__main__":
    main()
