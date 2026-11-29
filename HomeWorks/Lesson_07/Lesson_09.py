import math
import numpy as np
import matplotlib.pyplot as plt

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


def secant(f, x0, x1, eps=1e-12, max_iter=100):
    journal = []
    x_prev, x_curr = x0, x1
    f_prev, f_curr = f(x_prev), f(x_curr)
    for k in range(1, max_iter + 1):
        if f_curr - f_prev == 0:
            return x_curr, journal, "zero_denominator"
        x_new = x_curr - f_curr * (x_curr - x_prev) / (f_curr - f_prev)
        journal.append({
            "iter": k, "x_prev": x_prev, "x_curr": x_curr, "f_curr": f_curr, "x_new": x_new,
            "step": abs(x_new - x_curr),
        })
        if abs(x_new - x_curr) < eps or abs(f_curr) < eps:
            return x_new, journal, "ok"
        x_prev, f_prev = x_curr, f_curr
        x_curr = x_new
        f_curr = f(x_curr)
    return x_curr, journal, "max_iter"


def bisection(f, a, b, eps=1e-12, max_iter=200):
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError("Нет смены знака")
    journal = []
    for k in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        journal.append({"iter": k, "a": a, "b": b, "c": c, "f(c)": fc, "length": b - a})
        if fc == 0 or (b - a) < eps:
            return c, journal, "ok"
        if fa * fc < 0:
            b = c
            fb = fc
        else:
            a = c
            fa = fc
    return c, journal, "max_iter"

def task_1():
    print("\n--- Задача 1 ---")
    f = lambda x: x ** 3 - 2 * x - 5
    df = lambda x: 3 * x ** 2 - 2
    eps = 1e-10

    x_vals = np.linspace(-1, 3, 100)
    plt.figure(figsize=(6, 4))
    plt.plot(x_vals, f(x_vals), label="f(x) = x^3 - 2x - 5")
    plt.axhline(0, color='black', lw=1)
    plt.grid(True)
    plt.legend()
    plt.savefig("task1_plot.png", dpi=150, bbox_inches="tight")
    plt.show()

    root_b, jb, _ = bisection(f, 2, 3, eps)
    root_n, jn, _ = newton(f, df, x0=2, eps=eps)
    root_s, js, _ = secant(f, x0=2, x1=3, eps=eps)

    print("\nЖурнал Ньютона (первые 5 строк):")
    print(f"{'k':>3} | {'x':>10} | {'f(x)':>10} | {'шаг':>10}")
    for row in jn[:5]:
        print(f"{row['iter']:>3} | {row['x']:>10.5f} | {row['f(x)']:>10.2e} | {row['step']:>10.2e}")

    print("\nЖурнал Секущих (первые 5 строк):")
    print(f"{'k':>3} | {'x_curr':>10} | {'f_curr':>10} | {'шаг':>10}")
    for row in js[:5]:
        print(f"{row['iter']:>3} | {row['x_curr']:>10.5f} | {row['f_curr']:>10.2e} | {row['step']:>10.2e}")

    print(f"\n{'Метод':<12} | {'Корень':<15} | {'Итераций':>10}")
    print("-" * 45)
    print(f"{'Бисекция':<12} | {root_b:<15.8f} | {len(jb):>10}")
    print(f"{'Секущие':<12} | {root_s:<15.8f} | {len(js):>10}")
    print(f"{'Ньютон':<12} | {root_n:<15.8f} | {len(jn):>10}")

def task_2():
    print("\n--- Задача 2 ---")
    f = lambda x: x ** 3 - 2 * x + 2
    df = lambda x: 3 * x ** 2 - 2

    x_vals = np.linspace(-3, 3, 100)
    plt.figure(figsize=(6, 4))
    plt.plot(x_vals, f(x_vals), label="f(x) = x^3 - 2x + 2")
    plt.axhline(0, color='black', lw=1)
    plt.grid(True)
    plt.legend()
    plt.savefig("task2_plot.png", dpi=150, bbox_inches="tight")
    plt.show()

    root_n0, jn0, status_n0 = newton(f, df, x0=0)
    print("\nЖурнал Ньютона (x0=0):")
    for row in jn0[:5]:
        print(f"k={row['iter']} | x={row['x']:.4f} | f'(x)={row['f\'(x)']:.4f}")

    root_n, jn, _ = newton(f, df, x0=-2)
    root_s, js, _ = secant(f, x0=-2, x1=-1)
    root_b, jb, _ = bisection(f, -2, -1)

    print(f"\n{'Метод':<12} | {'Старт':<10} | {'Корень':<15} | {'Итераций':>10}")
    print("-" * 55)
    print(f"{'Ньютон':<12} | {'0':<10} | {'не сходится':<15} | {len(jn0):>10}")
    print(f"{'Ньютон':<12} | {'-2':<10} | {root_n:<15.8f} | {len(jn):>10}")
    print(f"{'Секущие':<12} | {'-2, -1':<10} | {root_s:<15.8f} | {len(js):>10}")
    print(f"{'Бисекция':<12} | {'[-2,-1]':<10} | {root_b:<15.8f} | {len(jb):>10}")

def task_3():
    print("\n--- Задача 3 ---")
    eps = 1e-10

    print("\nДля k = 0.5:")
    f05 = lambda x: math.cos(x) - 0.5 * x
    df05 = lambda x: -math.sin(x) - 0.5

    root_b, jb, _ = bisection(f05, 0, 2, eps)
    root_n, jn, _ = newton(f05, df05, x0=0.5, eps=eps)
    root_s, js, _ = secant(f05, x0=0, x1=2, eps=eps)

    print(f"{'Метод':<12} | {'Корень':<15} | {'Итераций':>10}")
    print("-" * 45)
    print(f"{'Бисекция':<12} | {root_b:<15.8f} | {len(jb):>10}")
    print(f"{'Секущие':<12} | {root_s:<15.8f} | {len(js):>10}")
    print(f"{'Ньютон':<12} | {root_n:<15.8f} | {len(jn):>10}")

    print(f"\n{'k':<5} | {'Корень':<15} | {'Итераций':>10}")
    print("-" * 35)
    for k in [0.5, 1, 2, 5]:
        fk = lambda x: math.cos(x) - k * x
        dfk = lambda x: -math.sin(x) - k
        root, journal, status = newton(fk, dfk, x0=1.0, eps=eps)
        if status == "ok":
            print(f"{k:<5} | {root:<15.8f} | {len(journal):>10}")
        else:
            print(f"{k:<5} | {'Ошибка':<15} | {len(journal):>10}")

    print(f"\n{'eps':<8} | {'Итераций':<10} | {'Фактическая ошибка'}")
    print("-" * 50)
    for test_eps in [1e-4, 1e-8, 1e-12]:
        root, journal, _ = newton(f05, df05, x0=0.5, eps=test_eps)
        true_err = abs(root - root_n)  # Ошибка относительно эталона (eps=1e-10)
        print(f"{test_eps:<8.0e} | {len(journal):<10} | {true_err:.2e}")


if __name__ == "__main__":
    task_1()
    task_2()
    task_3()