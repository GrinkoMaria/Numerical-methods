import numpy as np
import matplotlib.pyplot as plt

def jacobi(A, b, x0=None, eps=1e-10, max_iter=1000):
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)
    n = len(b)

    if x0 is None:
        x = np.zeros(n)
    else:
        x = np.array(x0, dtype=float)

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
    print("---Задача 1---")

    b = np.array([10.0, 10.0, 10.0])
    eps = 1e-8

    matrices = [
        np.array([[10.0, 1.0, 1.0],
                  [1.0, 10.0, 1.0],
                  [1.0, 1.0, 10.0]]),

        np.array([[5.0, 3.0, 1.0],
                  [2.0, 5.0, 2.0],
                  [1.0, 3.0, 5.0]]),

        np.array([[4.0, 3.0, 1.0],
                  [2.0, 4.0, 3.0],
                  [1.0, 3.0, 4.0]])
    ]

    names = ["Матрица 1 (сильная)", "Матрица 2 (средняя)", "Матрица 3 (слабая)"]

    plt.figure(figsize = (8, 5))

    print(f"{'Матрица':<20} | {'Строка':<6} | {'|a_ii|':<8} | {'Сумма':<6} | {'Доминирует'}")
    print("-" * 65)

    for i, (A, name) in enumerate(zip(matrices, names)):
        for r in range(3):
            diag = abs(A[r, r])
            off = np.sum(np.abs(A[r])) - diag

            dom = "Yes" if diag > off else "No"

            print(f"{name:<20} | {r + 1:<6} | {diag:<8.1f} | {off:<6.1f} | {dom}")

        x, journal, status = jacobi(A, b, eps=eps)

        D = np.diag(np.diag(A))
        B = np.eye(3) - np.linalg.inv(D) @ A
        rho = max(abs(np.linalg.eigvals(B)))

        theory_iter = int(np.log(eps) / np.log(rho))  if rho < 1 else float('inf')

        print(f" {name}: Статус={status}, Итераций={len(journal)}, rho={rho:.3f}, Теория примерна равна{theory_iter}\n")

        residuals = [r["residual"] for r in journal]
        plt.semilogy(residuals, label=f"{name} (rho={rho:.2f})")

    plt.xlabel("Итерация")
    plt.ylabel("Невязка")
    plt.title("Скорость сходимости метода")
    plt.grid(True, which="both", alpha=0.3)
    plt.legend()
    plt.savefig("task1.png", dpi=150, bbox_inches="tight")
    plt.show()

def task_2():
    print("---Задача 2---")

    b = np.array([2.0, 2.0])
    eps = 1e-8
    a_values = [1.0, 2.0, 3.0, 4.0, 5.0]

    print(f"{'a':<5} | {'Статус':<10} | {'Итераций':<10} | {'Фин. невязка'}")
    print("-" * 50)

    diverget_a = 3.0
    journal_conv = None
    journal_div = None

    for a in a_values:
        A = np.array([
            [a, 1.0],
            [2.0, a]
        ])

    x, journal, status = jacobi(A, b, eps=eps, max_iter=200)

    fin_res = journal[-1]["residual"]
    print(f"{a:<5.1f} | {status:<10} | {len(journal):<10} | {fin_res:.2e}")

    if journal_conv is None:
        journal_conv = journal
    journal_div = journal

    a_range = np.linspace(0.1, 4.0, 50)
    rhos = []
    for a in a_range:
        rho = np.sqrt(2) / a
        rhos.append(rho)

    plt.figure(figsize=(8, 5))
    plt.plot(a_range, rhos, 'b-', label=r'$\rho(B)$')
    plt.axhline(1.0, color='pink', linestyle='--', label='Порог сходимости (rho=1)')
    plt.axvline(np.sqrt(2), color='red', linestyle=':', label=r'$a=\sqrt{2}$')
    plt.xlabel("Параметр a")
    plt.ylabel(r"Спектральный радиус $\rho$")
    plt.title("Зависимость спектрального радиуса от параметра a")
    plt.grid(True)
    plt.legend()
    plt.savefig("task2_rho.png", dpi=150, bbox_inches="tight")
    plt.show()

    plt.figure(figsize=(8, 5))
    plt.semilogy([r["residual"] for r in journal_conv], 'g-o', label="a=1.0 (сходится)")
    plt.semilogy([r["residual"] for r in journal_div], 'r-s', label="a=3.0 (расходится)")
    plt.xlabel("Итерация")
    plt.ylabel("Невязка (log)")
    plt.title("Невязка для a=1.0 и a=3.0")
    plt.grid(True, which="both", alpha=0.3)
    plt.legend()
    plt.savefig("task2.png", dpi=150, bbox_inches="tight")
    plt.show()

if __name__ == "__main__":
    task_1()
    task_2()