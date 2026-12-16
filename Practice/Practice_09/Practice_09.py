import numpy as np

def gauss_solve(A, b):
    A = [row[:] for row in A]
    b = b[:]
    n = len(A)

    for k in range(n):
        if abs(A[k][k]) < 1e-12:
            return None

        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]
            for j in range(k, n):
                A[i][j] -= factor * A[k][j]
            b[i] -= factor * b[k]

    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        s = sum(A[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (b[i] - s) / A[i][i]

    return x

def task_1():
    print("---Задача 1---")
    A = [
        [2, 1, -1, 3],
        [-3, -1, 2, -1],
        [-2, 1, 2, -1],
        [1, 2, -3, 4]
    ]
    b = [8, -11, -3, 10]

    x = gauss_solve(A, b)
    print("Решение Гаусса:", [round(val, 4) for val in x])

    x_np = np.linalg.solve(np.array(A), np.array(b))
    print("Решение NumPy: ", [round(val, 4) for val in x_np])


def task_2():
    print("\n---Задача 2---")

    cases = [
        ("A (вырожденная)", [[1, 2], [2, 4]], [3, 6]),
        ("B (несовместная)", [[1, 2], [2, 4]], [3, 7]),
        ("C (почти вырожденная)", [[1, 1], [1, 1.0001]], [2, 2.0001])
    ]

    for name, A, b in cases:
        print(f"\nСлучай: {name}")
        det = np.linalg.det(np.array(A, dtype=float))
        print(f"  det(A) = {det:.1e}")

        x = gauss_solve(A, b)

        if x is None:
            print(" деление на ноль")
        else:
            print(f" Решение: {[round(v, 4) for v in x]}")


if __name__ == "__main__":
    task_1()
    task_2()