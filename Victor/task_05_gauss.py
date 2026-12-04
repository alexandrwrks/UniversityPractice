"""2.2, вариант 5: исключение Гаусса с точными дробями."""
from fractions import Fraction

A = [[0, -7, 2, 4, -4, -5],
     [0, 1, 6, -16, 5, 1],
     [-9, 6, 3, -3, -4, -6],
     [17, -9, -4, 17, 5, -1],
     [9, -11, 1, 5, -2, 1],
     [-5, 5, 16, -13, 13, 5]]
B = [-35, -18, -18, 15, -25, 27]


def solve_gauss(a, b):
    augmented = [list(map(Fraction, [*row, rhs])) for row, rhs in zip(a,b)]
    size = len(augmented)
    for column in range(size):
        pivot = max(range(column,size), key=lambda row: abs(augmented[row][column]))
        if augmented[pivot][column] == 0:
            raise ValueError("Нулевой ведущий элемент: единственное решение не гарантировано.")
        augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
        for row in range(column+1,size):
            factor = augmented[row][column] / augmented[column][column]
            for j in range(column,size+1):
                augmented[row][j] -= factor*augmented[column][j]
    result = [Fraction(0)]*size
    for i in reversed(range(size)):
        row = augmented[i]
        result[i] = (row[-1]-sum(row[j]*result[j] for j in range(i+1,size)))/row[i]
    return augmented, result


def main():
    triangular, solution = solve_gauss(A, B)
    assert [sum(a*x for a,x in zip(row,solution)) for row in A] == B
    print("Ступенчатая расширенная матрица:")
    for row in triangular:
        print("  ".join(map(str,row)))
    print("x =", ", ".join(map(str,solution)))
    print("Ax = b =", B)


if __name__ == "__main__":
    main()
