"""3, вариант 9: R = A - B @ (C @ D - B @ A)."""
from itertools import combinations

import numpy as np

X1, X2 = 21.98, 87.25
N, M = 5, 3
SEED = 9


def calculate():
    rng = np.random.default_rng(SEED)
    a = rng.integers(-3, 4, (5, 5))
    b = rng.integers(-3, 4, (5, 5))
    c = rng.integers(-3, 4, (5, 6))
    d = rng.integers(-3, 4, (6, 5))
    result = a - b @ (c @ d - b @ a)
    assert np.array_equal(result, a - b @ c @ d + b @ b @ a)
    return (a, b, c, d), result


def main():
    operands, result = calculate()
    for name, matrix in zip("ABCD", operands):
        print(f"{name} =\n{matrix}")
    print("R =\n", result)
    print("R + x1 =\n", result + X1)
    print("R - x2 =\n", result - X2)
    rank = np.linalg.matrix_rank(result)
    determinant = round(np.linalg.det(result))
    inverse = np.linalg.inv(result)
    inverse_error = np.max(np.abs(result @ inverse - np.eye(len(result))))
    assert rank == 5 and determinant != 0 and inverse_error < 1e-10
    print("rank R =", rank, "det R =", determinant)
    print("R^(-1) =\n", inverse)
    print("Невязка R @ inverse - I:", inverse_error)
    eigenvalues, eigenvectors = np.linalg.eig(result)
    residual = np.max(np.abs(result @ eigenvectors - eigenvectors * eigenvalues))
    assert residual < 1e-9
    print("Собственные значения:", eigenvalues)
    print("Собственные векторы (столбцы):\n", eigenvectors)
    print("Невязка собственных пар:", residual)
    u, v = result[N - 1], result[:, M - 1]
    for name, q in (("u", u), ("v", v)):
        print(name, q, "норма", np.linalg.norm(q), "сумма", q.sum(),
              "положительных", np.count_nonzero(q > 0), "отрицательных", np.count_nonzero(q < 0))
    dot = int(u @ v)
    cosine = np.clip(dot / (np.linalg.norm(u) * np.linalg.norm(v)), -1, 1)
    sine = np.sqrt(1 - cosine * cosine)
    print("u @ v =", dot, "cos =", cosine, "sin =", sine)
    wedge = {(i + 1, j + 1): int(u[i] * v[j] - u[j] * v[i])
             for i, j in combinations(range(len(u)), 2)}
    assert sum(value**2 for value in wedge.values()) == int(u @ u) * int(v @ v) - dot**2
    print("Координаты внешнего произведения:", wedge)
    print("Покоординатное произведение:", u * v)


if __name__ == "__main__":
    main()
