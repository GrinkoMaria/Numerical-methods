import numpy as np
import matplotlib.pyplot as plt

def linear_interp(x_nodes, y_nodes, x):
    for i in range(len(x_nodes) - 1):
        if x_nodes[i] <= x <= x_nodes[i + 1]:
            t = (x - x_nodes[i]) / (x_nodes[i + 1] - x_nodes[i])
            return y_nodes[i] + t * (y_nodes[i + 1] - y_nodes[i])
    raise ValueError(f"x={x} вне диапазона [{x_nodes[0]}, {x_nodes[-1]}]")

def lagrange(x_nodes, y_nodes, x):
    n = len(x_nodes)
    result = 0.0
    for i in range(n):
        L_i = 1.0
        for j in range(n):
            if i != j:
                L_i *= (x - x_nodes[j]) / (x_nodes[i] - x_nodes[j])
        result += y_nodes[i] * L_i
    return result

def task_1():
    print("Задача 1")

    x_table = np.array([0.0, 1.0, 2.0, 3.0, 4.0])
    y_table = np.array([1.0, 2.718, 7.389, 20.086, 54.598])
    x_test = [0.5, 1.5, 2.5, 3.5]

    print(f"{'x':<6} | {'e^x (эталон)':<14} | {'Линейная':<12} | {'Ошибка':<10} | {'Лагранж':<12} | {'Ошибка'}")

    for x in x_test:
        true_val = np.exp(x)
        lin = linear_interp(x_table, y_table, x)
        lag = lagrange(x_table, y_table, x)
        err_lin = abs(lin - true_val)
        err_lag = abs(lag - true_val)

        print(f"{x:<6.1f} | {true_val:<14.6f} | {lin:<12.6f} | {err_lin:<10.2e} | {lag:<12.6f} | {err_lag:.2e}")

    x_dense = np.linspace(0, 4 , 200)
    y_dense_true = np.exp(x_dense)
    y_dense_lin = [linear_interp(x_table, y_table, xi) for xi in x_dense]
    y_dense_lag = [lagrange(x_table, y_table, xi) for xi in x_dense]

    plt.figure(figsize =(10, 6))
    plt.plot(x_dense, y_dense_true, 'k--', label='k^x')
    plt.plot(x_dense, y_dense_lin, 'b--', label='Линейный')
    plt.plot(x_dense, y_dense_lag, 'r--', label='Лагранж')
    plt.plot(x_table, y_table, 'ko', label='Узлы')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.title("Задача 1: Интерполяция e^x")
    plt.savefig("task1_interp.png", dpi=150, bbox_inches="tight")
    plt.show()

def task_2():
    print("Задача 2")

    f = lambda x: 1.0 / (1.0 + 25.0 * x ** 2)

    n_list = [4, 8, 12, 16]
    max_errors = []

    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    axes = axes.ravel()

    for idx, n in enumerate(n_list):
        x_nodes = np.linspace(-1, 1, n + 1)
        y_nodes = f(x_nodes)

        x_dense = np.linspace(-1, 1, 500)
        y_true = f(x_dense)
        y_lag = [lagrange(x_nodes, y_nodes, xi) for xi in x_dense]

        max_err = np.max(np.abs(np.array(y_lag) - y_true))
        max_errors.append(max_err)

        ax = axes[idx]
        ax.plot(x_dense, y_true, 'k--', label='f(x)')
        ax.plot(x_dense, y_lag, 'r-', label='Лагранж')
        ax.plot(x_nodes, y_nodes, 'ko', markersize=4, label='Узлы')
        ax.set_title(f"n = {n} (max err = {max_err:.2e})")
        ax.legend(fontsize=8)
        ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig("task2_runge.png", dpi=150, bbox_inches="tight")
    plt.show()

    print(f"{'n':<4} | {'Узлов':<6} | {'Макс. ошибка'}")
    print("-" * 30)
    for n, err in zip(n_list, max_errors):
        print(f"{n:<4} | {n + 1:<6} | {err:.4e}")

if __name__ == "__main__":
    #task_1()
    task_2()