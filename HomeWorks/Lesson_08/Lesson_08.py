import numpy as np

def gauss_solve(A, b, verbose=True, eps=1e-12, pivoting=True):
    A = [row[:] for row in A]  # копия
    b = b[:]
    n = len(A)

    def print_augmented(A, b, title=""):
        if not verbose: return
        if title: print(f"\n{title}")
        for i in range(n):
            row = " ".join(f"{A[i][j]:9.4f}" for j in range(n))
            print(f"[ {row} | {b[i]:9.4f} ]")

    print_augmented(A, b, "Исходная расширенная матрица [A | b]")

    for k in range(n):
        if pivoting:
            pivot = max(range(k, n), key=lambda i: abs(A[i][k]))
            if abs(A[pivot][k]) < eps:
                raise ValueError("Матрица вырождена или близка к вырожденной")
            if pivot != k:
                A[k], A[pivot] = A[pivot], A[k]
                b[k], b[pivot] = b[pivot], b[k]
                if verbose:
                    print(f"\nШаг {k + 1}: меняем строки {k + 1} и {pivot + 1}")
                    print_augmented(A, b)
        else:
            if abs(A[k][k]) < eps:
                raise ValueError("Нулевой ведущий элемент. Требуется pivoting.")

        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]
            if abs(factor) < eps:
                continue
            for j in range(k, n):
                A[i][j] -= factor * A[k][j]
            b[i] -= factor * b[k]
            if verbose:
                print(f"\nШаг {k + 1}: R{i + 1} = R{i + 1} − ({factor:.4f}) · R{k + 1}")
                print_augmented(A, b)

    x = [0.0] * n
    if verbose:
        print("\nОбратная подстановка:")
    for i in range(n - 1, -1, -1):
        s = sum(A[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (b[i] - s) / A[i][i]
        if verbose:
            print(f"x{i + 1} = ({b[i]:.4f} − {s:.4f}) / {A[i][i]:.4f} = {x[i]:.4f}")
    return np.array(x)


def task_1():
    print("---ЗАДАЧА 1---")

    A = [[2, 4, -2], [1, 3, 1], [3, 5, -3]]
    b = [2, 7, 1]

    det = np.linalg.det(A)
    print(f"Определитель det(A) = {det:.2f} (матрица невырождена)")

    print("\n--- 3. Метод Гаусса БЕЗ pivoting ---")
    try:
        x_no = gauss_solve(A, b, verbose=True, pivoting=False)
        print("\nРешение без pivoting:", x_no)
    except ValueError as e:
        print(f"Ошибка: {e}")
        x_no = None

    print("\n--- 4. Метод Гаусса С pivoting ---")
    x_piv = gauss_solve(A, b, verbose=True, pivoting=True)
    print("\nРешение с pivoting:", x_piv)

    x_np = np.linalg.solve(np.array(A), np.array(b))
    print("\nПроверка NumPy:", x_np)
    print("Совпадает (без):", np.allclose(x_no, x_np) if x_no is not None else False)
    print("Совпадает (с):  ", np.allclose(x_piv, x_np))


def task_2():
    print("---ЗАДАЧА 2---")

    A_sys = [[10, 2, 1], [1, 8, 2], [2, 1, 12]]
    b_sys = [13, 11, 15]

    A_bad = [[1, 2, 10], [2, 8, 1], [12, 1, 2]]
    b_bad = [13, 11, 15]

    print("\n1. Проверка преобладания:")
    for name, A in [("Система A", A_sys), ("Система B", A_bad)]:
        print(f"  {name}:")
        for r in range(3):
            diag = abs(A[r][r])
            off = sum(abs(A[r][c]) for c in range(3) if c != r)
            print(f"    стр. {r + 1}: |{diag}| {'>' if diag > off else '<'} {off}")

    print("\n2. det и cond:")
    print(f"  A: det={np.linalg.det(A_sys):.2f}, cond={np.linalg.cond(A_sys):.2f}")
    print(f"  B: det={np.linalg.det(A_bad):.2f}, cond={np.linalg.cond(A_bad):.2f}")

    print("\n3. Решение Системы A (без pivoting):")
    x_A = gauss_solve(A_sys, b_sys, verbose=False, pivoting=False)
    print("  Ответ:", x_A)

    print("\n4. Решение Системы B (без pivoting):")
    try:
        x_B_no = gauss_solve(A_bad, b_bad, verbose=True, pivoting=False)
        print("\n  Ответ:", x_B_no)
    except ValueError as e:
        print(f"  Ошибка: {e}")
        x_B_no = None

    # 5. Система B с pivoting
    print("\n5. Решение Системы B (с pivoting):")
    x_B_piv = gauss_solve(A_bad, b_bad, verbose=False, pivoting=True)
    print("  Ответ:", x_B_piv)

    x_B_np = np.linalg.solve(np.array(A_bad), np.array(b_bad))
    print("\n  Проверка NumPy:", x_B_np)


if __name__ == "__main__":
    task_1()
    task_2()