import math
import matplotlib.pyplot as plt

def bisection(f, a, b, eps=1e-9, max_iter=200):
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError(
            f"Нет смены знака на [{a}, {b}]: f(a)={fa}, f(b)={fb}"
        )

    journal = []

    for k in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        length = b - a

        journal.append({
            "iter": k,
            "a": a,
            "b": b,
            "c": c,
            "f(c)": fc,
            "length": length,
        })

        if fc == 0:
            return c, journal, "f_zero"
        if length < eps:
            return c, journal, "ok"

        if fa * fc < 0:
            b = c
            fb = fc
        else:
            a = c
            fa = fc

    return c, journal, "max_iter"

def task_1():
    print("--- Задача 1 ---")
    f = lambda x: x ** 3 - 2 * x - 5

    print(f"f(2) = {f(2)}, f(3) = {f(3)}\n")

    root, journal, status = bisection(f, 2, 3, eps=1e-6)

    print(f"{'k':>3} | {'a':>8} | {'b':>8} | {'c':>8} | {'f(c)':>10} | {'b-a':>10}")
    print("-" * 60)

    for row in journal:
        print(f"{row['iter']:>3} | {row['a']:>8.5f} | {row['b']:>8.5f} | "
              f"{row['c']:>8.5f} | {row['f(c)']:>10.2e} | {row['length']:>10.2e}")

    print(f"\nСтатус: {status}")
    print(f"Корень: {root:.6f}")
    print(f"Проверка: |f(root)| = {abs(f(root)):.2e} < 1e-6\n")

    for row in journal:
        if row['length'] < 1e-6:
            print(f"-> Длина интервала стала < 1e-6 на итерации {row['iter']}")
            break

def task_2():
    print("\n--- Задача 2 ---")
    f = lambda x: x ** 3 - 4 * x
    eps = 1e-8

    print("Таблица значений (шаг 0.5):")
    for x in [-3.0, -2.5, -2.0, -1.5, -1.0, -0.5, 0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0]:
        print(f"x={x:>5.1f} | f(x)={f(x):>6.2f}")

    intervals = [(-3, -1), (-1, 1), (1, 3)]
    analytic = [-2, 0, 2]

    print(f"\n{'Интервал':<10} | {'Корень (числ)':<14} | {'Корень (аналит)':<16} | {'|Δ|':<10} | {'Итераций'}")
    print("-" * 75)

    for (a, b), r_an in zip(intervals, analytic):
        root, journal, status = bisection(f, a, b, eps)
        print(f"[{a}, {b}]\t   | {root:>14.6f} | {r_an:>16.1f} | {abs(root - r_an):>10.2e} | {len(journal)}")

def task_3():
    print("\n--- Задача 3 ---")
    f = lambda x: math.exp(x) - 3 * x
    epsilons = [1e-2, 1e-4, 1e-6, 1e-8, 1e-10]
    iters = []

    print(f"{'eps':<8} | {'Итераций':<10} | {'Длина интервала':<18} | {'|f(корень)|'}")
    print("-" * 65)

    for eps in epsilons:
        root, journal, status = bisection(f, 0, 1, eps)
        iters.append(len(journal))
        final_len = journal[-1]['length']
        print(f"{eps:<8.0e} | {len(journal):<10} | {final_len:<18.2e} | {abs(f(root)):.2e}")

    theory = [math.log2(1 / e) for e in epsilons]
    plt.plot(epsilons, iters, 'bo-', label='Фактически')
    plt.plot(epsilons, theory, 'r--', label='Теория (log2)')
    plt.xscale('log')
    plt.xlabel("Точность eps")
    plt.ylabel("Итерации")
    plt.title("Зависимость итераций от точности")
    plt.legend()
    plt.grid(True)
    plt.gca().invert_xaxis()
    plt.show()


if __name__ == "__main__":
    task_1()
    task_2()
    task_3()