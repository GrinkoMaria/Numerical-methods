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
    print("Задача 1.")

    x_nodes = np.array([0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0])
    y_nodes = np.array([1.000, 1.649, 2.718, 4.482, 7.389, 12.182, 20.086])
    x_test = [0.25, 0.75, 1.25, 1.75, 2.25, 2.75]

    print(
        f"{'x':<6} | {'e^x (эталон)':<14} | {'Линейная':<10} | {'Ошибка лин':<10} | {'Лагранж':<10} | {'Ошибка Лагр'}")
    print("-" * 80)

    errs_lin, errs_lag = [], []
    for x in x_test:
        true_val = np.exp(x)
        lin = linear_interp(x_nodes, y_nodes, x)
        lag = lagrange(x_nodes, y_nodes, x)
        e_lin = abs(lin - true_val)
        e_lag = abs(lag - true_val)
        errs_lin.append(e_lin);
        errs_lag.append(e_lag)
        print(f"{x:<6.2f} | {true_val:<14.6f} | {lin:<10.6f} | {e_lin:<10.2e} | {lag:<10.6f} | {e_lag:.2e}")


    x_dense = np.linspace(0, 3, 200)
    plt.figure(figsize=(8, 5))
    plt.plot(x_dense, np.exp(x_dense), 'k--', label='e^x')
    plt.plot(x_dense, [linear_interp(x_nodes, y_nodes, xi) for xi in x_dense], 'b-', label='Линейная')
    plt.plot(x_dense, [lagrange(x_nodes, y_nodes, xi) for xi in x_dense], 'r-', label='Лагранж')
    plt.plot(x_nodes, y_nodes, 'ko', label='Узлы')
    plt.legend();
    plt.grid(True);
    plt.title("Задача 1")
    plt.savefig("task1_hw.png", dpi=150);
    plt.show()


def task_2():
    print("Задача 2")

    x_nodes = np.linspace(-2, 2, 9)
    y_nodes = np.abs(x_nodes)
    x_test = [-1.75, -0.75, -0.25, 0.25, 0.75, 1.75]

    print(f"{'x':<7} | {'|x|':<6} | {'Линейная':<10} | {'Ошибка лин':<10} | {'Лагранж':<10} | {'Ошибка Лагр'}")


    for x in x_test:
        true_val = abs(x)
        lin = linear_interp(x_nodes, y_nodes, x)
        lag = lagrange(x_nodes, y_nodes, x)
        print(
            f"{x:<7.2f} | {true_val:<6.2f} | {lin:<10.4f} | {abs(lin - true_val):<10.2e} | {lag:<10.4f} | {abs(lag - true_val):.2e}")

    x_dense = np.linspace(-2, 2, 400)
    plt.figure(figsize=(8, 5))
    plt.plot(x_dense, np.abs(x_dense), 'k--', label='|x|')
    plt.plot(x_dense, [linear_interp(x_nodes, y_nodes, xi) for xi in x_dense], 'b-', label='Линейная')
    plt.plot(x_dense, [lagrange(x_nodes, y_nodes, xi) for xi in x_dense], 'r-', label='Лагранж')
    plt.plot(x_nodes, y_nodes, 'ko', label='Узлы')
    plt.legend();
    plt.grid(True);
    plt.title("Задача 2: |x|")
    plt.savefig("task2_hw.png", dpi=150);
    plt.show()


def task_3():
    print("Задача 3")

    hours_all = np.array([0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22], dtype=float)
    temps_all = np.array([15.2, 14.1, 13.5, 14.8, 17.2, 20.5, 23.1, 24.0, 23.2, 20.1, 17.5, 15.8])

    mask = hours_all != 12.0
    x_nodes = hours_all[mask]
    y_nodes = temps_all[mask]

    lin_12 = linear_interp(x_nodes, y_nodes, 12.0)
    lag_12 = lagrange(x_nodes, y_nodes, 12.0)
    true_12 = 23.1

    print(f"{'Метод':<12} | {'Значение':<10} | {'Абс. ошибка':<12} | {'Отн. ошибка (%)'}")
    print(
        f"{'Линейная':<12} | {lin_12:<10.1f} | {abs(lin_12 - true_12):<12.2f} | {abs(lin_12 - true_12) / true_12 * 100:.2f}%")
    print(
        f"{'Лагранж':<12} | {lag_12:<10.1f} | {abs(lag_12 - true_12):<12.2f} | {abs(lag_12 - true_12) / true_12 * 100:.2f}%")

    print("\nВосстановление в точках 3, 7, 13, 19:")
    for x in [3, 7, 13, 19]:
        print(
            f"x={x:<3} | Линейная: {linear_interp(x_nodes, y_nodes, x):.2f} | Лагранж: {lagrange(x_nodes, y_nodes, x):.2f}")

    x_dense = np.linspace(0, 22, 400)
    plt.figure(figsize=(10, 5))
    plt.plot(x_dense, [linear_interp(x_nodes, y_nodes, xi) for xi in x_dense], 'b-', label='Линейная')
    plt.plot(x_dense, [lagrange(x_nodes, y_nodes, xi) for xi in x_dense], 'r-', label='Лагранж')
    plt.plot(x_nodes, y_nodes, 'ko', label='Узлы (без 12)')
    plt.plot(12, true_12, 'g*', markersize=12, label='Настоящая точка (12, 23.1)')
    plt.legend();
    plt.grid(True);
    plt.title("Задача 3: Температура")
    plt.savefig("task3_hw.png", dpi=150);
    plt.show()


if __name__ == "__main__":
    #task_1()
    #task_2()
    task_3()