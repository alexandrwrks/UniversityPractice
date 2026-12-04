"""5, вариант 12: y = (sin(x/2) - cos(x/2))^2, x0 = pi/2."""
from math import cos, isclose, pi, sin


def function(x):
    return (sin(x/2) - cos(x/2))**2


def first(x):
    return -cos(x)


def second(x):
    return sin(x)


def main():
    point = pi / 2
    h = 1e-4
    value = function(point)
    difference_1 = (function(point + h) - function(point - h)) / (2*h)
    difference_2 = (function(point + h) - 2*value + function(point - h)) / h**2
    assert isclose(function(0.7), 1 - sin(0.7))
    assert isclose(difference_1, first(point), abs_tol=1e-9)
    assert isclose(difference_2, second(point), abs_tol=1e-8)
    print("y = 1 - sin(x); y' = -cos(x); y'' = sin(x).")
    print("y(pi/2) = 0; y'(pi/2) = 0; y''(pi/2) = 1.")


if __name__ == "__main__":
    main()
