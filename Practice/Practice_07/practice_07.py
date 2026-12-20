import math
import numpy as np
import matplotlib.pyplot as plt

def newton(f, df, x0, eps=1e-12, max_iter=100):
    x = x0
    journal = []
    for k in range(1, max_iter + 1):
        fx = f(x)
        dfx = df(x)
        if dfx == 0:
            return x, journal, "zero_derivative"
        x_new = x - fx / dfx
        journal.append({"k": k, "x": x, "fx": fx, "dfx": dfx, "step": abs(x_new - x)})
        if abs(x_new - x) < eps or abs(fx) < eps:
            return x_new, journal, "ok"
        x = x_new
    return x, journal, "max_iter"

def secant(f, x0, x1, eps=1e-12, max_iter=100):
    x_prev, x_curr = x0, x1
    f_prev, f_curr = f(x_prev), f(x_curr)
    journal = []
    for k in range(1, max_iter + 1):
        if f_curr - f_prev == 0:
            return x_curr, journal, "zero_denominator"
        x_new = x_curr - f_curr * (x_curr - x_prev) / (f_curr - f_prev)
        journal.append({"k": k, "x": x_curr, "fx": f_curr, "step": abs(x_new - x_curr)})
        if abs(x_new - x_curr) < eps or abs(f_curr) < eps:
            return x_new, journal, "ok"
        x_prev, f_prev = x_curr, f_curr
        x_curr = x_new
        f_curr = f(x_curr)
    return x_curr, journal, "max_iter"

def bisection(f, a, b, eps=1e-12, max_iter=200):
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        return None, [], "no_sign_change"
    for k in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        if fc == 0 or (b - a) < eps:
            return c, k, "ok"
        if fa * fc < 0:
            b = c
        else:
            a = c
            fa = fc
    return c, k, "max_iter"

def task1():
    print("---Задача 1---")
    f = lambda x: x**3 - 2*x + 2
    df = lambda x: 3*x**2 - 2

    x = np.linspace(-3, 3, 100)
    plt.plot(x, f(x), label="x^3 - 2x + 2")
    plt.axhline(0, color='black'); plt.axvline(0, color='black')
    plt.grid(True); plt.legend()
    plt.savefig("task1_plot.png")

    print(f"Ньютон: {newton(f, df, 0)}")
    print(f"Секущие: {secant(f, -2, -1)}")
    print(f"Бисекция: {bisection(f,-2, -1)}")
    plt.show()

def task2():
    print("---Задача2---")

    fe = lambda x: math.exp(x) - math.e * x
    dfe = lambda x: math.exp(x) - math.e
    print(f"Ньютон: {newton(fe, dfe, 0.5)}")

    f3 = lambda x: math.exp - 3*x
    df3 = lambda x: math.exp - 3

    print(f"Ньютон(0.5): {newton(f3, df3, 0.5)}")
    print(f"Ньютон(1.5): {newton(f3, df3, 1.5)}")

    f5 = lambda x: math.exp(x) - 5*x
    df5 = lambda x: math.exp - 5

    print(f"Ньютон(3.0): {newton(f5, df5, 3.0)}")
    print(f"Ньютон(0.1): {newton(f5, df5, 0.1)}")

    k_vals = np.arange(math.e + 0.1, 10, 0.2)
    left = []
    right = []
    for k in k_vals:
        fk = lambda x: math.exp(x) - k * x
        dfk = lambda x: math.exp(x) - k
        r1 = newton(fk, dfk, 0.1)
        r2 = newton(fk, dfk, 5.0)

        left.append(r1)
        right.append(r2)

        plt.clf()
        plt.plot(k_vals, left, 'b-', label="left koren")
        plt.plot(k_vals, right, 'r-', label="right koren")
        plt.grid(True); plt.legend()
        plt.savefig("task2_plot.png")
        plt.show

if __name__ == "__main__":
    #task1()
    task2()
