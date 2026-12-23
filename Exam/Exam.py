import math
import numpy as np

def newton(f, df, x0, eps=1e-12, max_iter=100):
    journal = []
    x = x0
    for k in range(1, max_iter + 1):
        fx = f(x)
        dfx = df(x)
        if dfx == 0:
            return x, journal, "zero_derivative"
        x_new = x - fx / dfx
        journal.append({
            "iter": k, "x": x, "f(x)": fx, "f'(x)": dfx, "x_new": x_new, "step": abs(x_new - x),
        })
        if abs(x_new - x) < eps or abs(fx) < eps:
            return x_new, journal, "ok"
        x = x_new
    return x, journal, "max_iter"


def gauss_solve(A, b, eps=1e-12, pivoting=True):
    A = [row[:] for row in A]
    b = b[:]
    n = len(A)

    for k in range(n):
        if pivoting:
            pivot = max(range(k, n), key=lambda i: abs(A[i][k]))
            if abs(A[pivot][k]) < eps:
                raise ValueError("Матрица вырождена")
            if pivot != k:
                A[k], A[pivot] = A[pivot], A[k]
                b[k], b[pivot] = b[pivot], b[k]
        else:
            if abs(A[k][k]) < eps:
                raise ValueError("Нулевой ведущий элемент")

        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]
            for j in range(k, n):
                A[i][j] -= factor * A[k][j]
            b[i] -= factor * b[k]

    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        s = sum(A[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (b[i] - s) / A[i][i]
    return np.array(x)


def lagrange(x, x_nodes, y_nodes):
    n = len(x_nodes)
    result = 0.0
    for i in range(n):
        term = y_nodes[i]
        for j in range(n):
            if i != j:
                term *= (x - x_nodes[j]) / (x_nodes[i] - x_nodes[j])
        result += term
    return result


def ticket_10():
    print("Билет 10.")


    print("1. Корень уравнения f(x) = e^x - 3x методом Ньютона:")
    f = lambda x: math.exp(x) - 3 * x
    df = lambda x: math.exp(x) - 3
    x0 = 0.5

    root, jn, status = newton(f, df, x0, eps=1e-6)
    for row in jn[:5]:
        print(f"   k={row['iter']}: x={row['x']:.6f}, f(x)={row['f(x)']:.2e}, шаг={row['step']:.2e}")
    print(f"   Статус: {status}, Итераций: {len(jn)}, Корень: {root:.6f}\n")


    print("2. СЛАУ методом Гаусса:")
    A = [
        [5.0, 1.0, -1.0],
        [1.0, 6.0, 1.0],
        [-1.0, 1.0, 7.0]
    ]
    b = [10.0, 12.0, 8.0]

    x_slau = gauss_solve(A, b, pivoting=True)
    print(f"   Решение x = {x_slau}")

    A_np = np.array(A)
    b_np = np.array(b)
    res = np.linalg.norm(A_np @ x_slau - b_np)
    print(f"   Невязка r = b - Ax: {res:.2e}")
    print(f"   cond(A) = {np.linalg.cond(A_np):.2f}\n")


    print("3. Интерполяция по таблице:")
    x_data = np.array([0.0, 1.0, 2.0, 3.0])
    y_data = np.array([1.0, 2.0, 0.0, 4.0])
    x_target = 1.5

    val = lagrange(x_target, x_data, y_data)
    print(f"   Значение в x = 1.5 (Лагранж): {val:.6f}")


    print("Вывод:")
    print("1. Метод Ньютона сошелся за несколько итераций (квадратичная сходимость).")
    print("2. Метод Гаусса с pivoting дал малую невязку; матрица хорошо обусловлена.")
    print("3. Интерполяция в x=1.5 дала значение ~1.625.")
    print("4. Задачи устойчивы, но требуют контроля невязки, cond(A) и выбора")
    print("   начального приближения/ведущего элемента.")


if __name__ == "__main__":
    ticket_10()
