import numpy as np
import matplotlib.pyplot as plt

def jacobi(A, b, x0=None, eps=1e-10, max_iter=1000):
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)
    n = len(b)

    x = np.zeros(n) if x0 is None else np.array(x0, dtype=float)
    diag = np.diag(A)
    if np.any(np.abs(diag) < 1e-15):
        raise ValueError("На диагонали есть нули — метод Якоби неприменим")

    journal = []
    prev_residual = None

    for k in range(1, max_iter + 1):
        x_new = (b - A @ x + diag * x) / diag
        residual = np.linalg.norm(A @ x_new - b)
        step = np.linalg.norm(x_new - x)
        journal.append({"iter": k, "residual": residual, "step": step})

        if prev_residual is not None and residual > 1e6 * prev_residual:
            return x_new, journal, "diverged"
        prev_residual = residual

        if step < eps or residual < eps:
            return x_new, journal, "ok"
        x = x_new

    return x, journal, "max_iter"

def task_1():
    print("--- Задача 1 ---")
    n = 20
    h = 1.0 / (n + 1)
    A = np.zeros((n, n))
    for i in range(n):
        A[i, i] = 2 / h ** 2
        if i > 0: A[i, i - 1] = -1 / h ** 2
        if i < n - 1: A[i, i + 1] = -1 / h ** 2
    b = np.ones(n)

    x, journal, status = jacobi(A, b, eps=1e-8)
    print(f"n=20 -> Статус: {status}, Итераций: {len(journal)}")

    n50 = 50
    h50 = 1.0 / (n50 + 1)
    A50 = np.zeros((n50, n50))
    for i in range(n50):
        A50[i, i] = 2 / h50 ** 2
        if i > 0: A50[i, i - 1] = -1 / h50 ** 2
        if i < n50 - 1: A50[i, i + 1] = -1 / h50 ** 2
    b50 = np.ones(n50)

    _, journal50, _ = jacobi(A50, b50, eps=1e-8)
    print(f"n=50 -> Итераций: {len(journal50)}")

    plt.plot([r["residual"] for r in journal], 'b-')
    plt.yscale('log')
    plt.title("Задача 1: Сходимость (n=20)")
    plt.xlabel("Итерация");
    plt.ylabel("Невязка")
    plt.savefig("task1_plot.png", dpi=150)
    plt.show()


def task_2():
    print("\n--- Задача 2 ---")
    A = np.array([[1, 2, -3, 1], [4, -1, 1, 2], [2, 3, 1, -1], [1, -2, 3, 5]], dtype=float)
    b = np.array([5, 0, 10, 3], dtype=float)

    _, j1, status1 = jacobi(A, b, eps=1e-10, max_iter=500)
    print(f"Эксп 1 (без перестановки): статус={status1}, итераций={len(j1)}")

    A_perm = A[[1, 0, 3, 2], :]
    b_perm = b[[1, 0, 3, 2]]

    print("\nМатрица после перестановки (1↔2, 3↔4):")
    print(A_perm)

    print("\nПроверка доминирования после перестановки:")
    for r in range(4):
        diag = abs(A_perm[r, r])
        off = sum(abs(A_perm[r, c]) for c in range(4) if c != r)
        print(f"  Строка {r + 1}: |{diag}| vs {off} -> {'OK' if diag > off else 'ПЛОХО'}")

    _, j2, status2 = jacobi(A_perm, b_perm, eps=1e-10, max_iter=500)
    print(f"\nЭксп 2 (с перестановкой): статус={status2}, итераций={len(j2)}")

    print("\nЭксп 3 (разные x0):")
    rng = np.random.default_rng(42)
    for name, x0 in [("Нули", np.zeros(4)), ("Единицы", np.ones(4)), ("Случайный", rng.normal(size=4))]:
        _, j3, status3 = jacobi(A_perm, b_perm, x0=x0, eps=1e-10)
        print(f"  x0={name:<10} -> статус: {status3}, итераций: {len(j3)}")

    # График
    plt.plot([r["residual"] for r in j1], 'r-', label="Без перестановки")
    plt.plot([r["residual"] for r in j2], 'g-', label="С перестановкой")
    plt.yscale('log')
    plt.title("Задача 2: Влияние перестановки строк")
    plt.xlabel("Итерация");
    plt.ylabel("Невязка")
    plt.legend()
    plt.savefig("task2_plot.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    task_1()
    task_2()