"""4.2, вариант 18: интегрирование рациональной дроби."""
from math import isclose, log


def integrand(x):
    return (5*x**3 - 17*x*x + 18*x - 5) / ((x - 1)**3 * (x - 2))


def partial_fractions(x):
    return 2/(x - 1) + 3/(x - 2) - 1/(x - 1)**3


def primitive(x):
    return 2*log(abs(x - 1)) + 3*log(abs(x - 2)) + 1/(2*(x - 1)**2)


def main():
    h = 1e-5
    for x in (0, 0.7, 1.5, 2.5, 4):
        assert isclose(partial_fractions(x), integrand(x), abs_tol=1e-12)
        derivative = (primitive(x + h) - primitive(x - h)) / (2*h)
        assert isclose(derivative, integrand(x), rel_tol=1e-7, abs_tol=1e-7)
    print("F(x) = 2*ln|x-1| + 3*ln|x-2| + 1/(2*(x-1)^2) + C")
    print("Проверены разложение и производная на всех трёх интервалах.")


if __name__ == "__main__":
    main()
