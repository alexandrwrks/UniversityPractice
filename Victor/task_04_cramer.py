"""2.1, вариант 6: правило Крамера."""
from fractions import Fraction

import numpy as np

A = np.array([[5, 4, 7, 9],
     [-1, 4, 4, 1],
     [-1, 4, 0, 2],
     [-8, 1, 4, 7]])
B = np.array([116, 51, 24, -6])


def solve_cramer(a, b):
    # Для целочисленных матриц этого варианта определители малы и округляются точно.
    determinant = round(np.linalg.det(a))
    if determinant == 0:
        raise ValueError("Правило Крамера требует ненулевого определителя.")
    replaced = []
    for column in range(a.shape[1]):
        matrix = a.copy()
        matrix[:, column] = b
        replaced.append(round(np.linalg.det(matrix)))
    solution = [Fraction(value, determinant) for value in replaced]
    return determinant, replaced, solution


def main():
    determinant, minors, solution = solve_cramer(A, B)
    assert list(A @ solution) == list(B)
    assert np.allclose(np.linalg.solve(A, B), [float(value) for value in solution])
    print("Δ =", determinant)
    print("Δ₁…Δ₄ =", minors)
    print("x =", ", ".join(map(str, solution)))
    print("Ax =", list(map(int, A @ solution)))


if __name__ == "__main__":
    main()
