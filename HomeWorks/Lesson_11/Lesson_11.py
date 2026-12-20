import numpy as np
import matplotlib.pyplot as plt


def least_squares_linear(x, y):
    n = len(x)
    sum_x = np.sum(x)
    sum_y = np.sum(y)
    sum_xx = np.sum(x * x)
    sum_xy = np.sum(x * y)
    a = (n * sum_xy - sum_x * sum_y) / (n * sum_xx - sum_x ** 2)
    b = (sum_y - a * sum_x) / n
    return a, b


def weighted_least_squares(x, y, w):
    W = np.sum(w)
    Wx = np.sum(w * x)
    Wy = np.sum(w * y)
    Wxx = np.sum(w * x * x)
    Wxy = np.sum(w * x * y)
    a = (W * Wxy - Wx * Wy) / (W * Wxx - Wx ** 2)
    b = (Wy - a * Wx) / W
    return a, b


def metrics(y_true, y_pred):
    ss_res = np.sum((y_true - y_pred) ** 2)
    ss_tot = np.sum((y_true - np.mean(y_true)) ** 2)
    r2 = 1 - ss_res / ss_tot
    rmse = np.sqrt(ss_res / len(y_true))
    return r2, rmse


def task_1():
    print("Задача 1")

    rng = np.random.default_rng(3)
    n = 25
    x = rng.uniform(0, 10, n)

    noise = np.zeros(n)
    noise[:10] = rng.normal(0, 0.5, 10)
    noise[10:] = rng.normal(0, 3.0, 15)
    y = 4.0 * x - 1.0 + noise

    w = np.ones(n)
    w[:10] = 1.0 / (0.5 ** 2)  # 4.0
    w[10:] = 1.0 / (3.0 ** 2)  # 0.111...

    a_ols, b_ols = least_squares_linear(x, y)
    y_pred_ols = a_ols * x + b_ols
    r2_ols, rmse_ols = metrics(y, y_pred_ols)

    a_wls, b_wls = weighted_least_squares(x, y, w)
    y_pred_wls = a_wls * x + b_wls
    r2_wls, rmse_wls = metrics(y, y_pred_wls)

    print(f"{'Метод':<18} | {'a':<8} | {'b':<8} | {'R²':<8} | {'RMSE'}")

    print(f"{'Обычный МНК':<18} | {a_ols:<8.4f} | {b_ols:<8.4f} | {r2_ols:<8.4f} | {rmse_ols:.4f}")
    print(f"{'Взвешенный МНК':<18} | {a_wls:<8.4f} | {b_wls:<8.4f} | {r2_wls:<8.4f} | {rmse_wls:.4f}")
    print(f"{'Истина':<18} | {4.0:<8.1f} | {-1.0:<8.1f} | {'—':<8} | {'—'}")


    fig, axes = plt.subplots(1, 2, figsize=(13, 5))

    # Точки и прямые
    axes[0].scatter(x[:10], y[:10], color='blue', label='Точные (σ=0.5)')
    axes[0].scatter(x[10:], y[10:], color='red', marker='s', label='Шумные (σ=3.0)')
    axes[0].plot(x, y_pred_ols, 'g-', label='Обычный МНК')
    axes[0].plot(x, y_pred_wls, 'm--', label='Взвешенный МНК')
    axes[0].plot(x, 4 * x - 1, 'k:', label='Истина')
    axes[0].legend(fontsize=8);
    axes[0].grid(True, alpha=0.3)
    axes[0].set_title("Задача 1: Прямые")

    # Остатки
    axes[1].scatter(x[:10], (y - y_pred_ols)[:10], color='blue', label='OLS: точные')
    axes[1].scatter(x[10:], (y - y_pred_ols)[10:], color='red', marker='s', label='OLS: шумные')
    axes[1].scatter(x[:10], (y - y_pred_wls)[:10], color='green', marker='^', label='WLS: точные')
    axes[1].scatter(x[10:], (y - y_pred_wls)[10:], color='orange', marker='v', label='WLS: шумные')
    axes[1].axhline(0, color='black', ls='--')
    axes[1].legend(fontsize=7);
    axes[1].grid(True, alpha=0.3)
    axes[1].set_title("Остатки")

    plt.tight_layout()
    plt.savefig("task1_wls.png", dpi=150)
    plt.show()


def task_2():
    print("Задача 2.")

    rng = np.random.default_rng(4)
    n = 50
    x = rng.uniform(-3, 3, n)
    y = x ** 3 - 2 * x ** 2 + x + 5 + rng.normal(0, 2, n)

    print(f"{'Степень':<8} | {'R²':<8} | {'RMSE':<8}")

    models = {}
    for deg in [1, 2, 3, 4, 5]:
        coef = np.polyfit(x, y, deg)
        y_pred = np.polyval(coef, x)
        r2, rmse = metrics(y, y_pred)
        models[deg] = (coef, y_pred)
        print(f"{deg:<8} | {r2:<8.4f} | {rmse:<8.4f}")


    x_dense = np.linspace(-3, 3, 200)
    plt.figure(figsize=(9, 5))
    plt.scatter(x, y, alpha=0.5, color='gray', label='Данные')
    colors = ['blue', 'green', 'red', 'orange', 'purple']
    for deg, color in zip([1, 2, 3, 4, 5], colors):
        coef = models[deg][0]
        plt.plot(x_dense, np.polyval(coef, x_dense), color=color, label=f'deg={deg}')
    plt.legend();
    plt.grid(True);
    plt.title("Задача 2: Полиномы разных степеней")
    plt.savefig("task2_poly.png", dpi=150);
    plt.show()


    fig, axes = plt.subplots(1, 3, figsize=(15, 4))
    for ax, deg in zip(axes, [1, 3, 5]):
        residuals = y - models[deg][1]
        ax.scatter(models[deg][1], residuals, alpha=0.6)
        ax.axhline(0, color='black', ls='--')
        ax.set_title(f"Остатки deg={deg}")
        ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("task2_residuals.png", dpi=150);
    plt.show()


def task_3():
    print("Задача 3")

    rng = np.random.default_rng(5)
    n = 100
    x1 = rng.uniform(0, 5, n)
    x2 = rng.uniform(0, 5, n)
    y = 2.0 * x1 + 3.0 * x2 + 4.0 + rng.normal(0, 1.0, n)

    X = np.column_stack([np.ones(n), x1, x2])

    beta = np.linalg.solve(X.T @ X, X.T @ y)

    beta_np, _, _, _ = np.linalg.lstsq(X, y, rcond=None)

    true_beta = [4.0, 2.0, 3.0]
    names = ['β0', 'β1', 'β2']

    print(f"{'Коэфф':<6} | {'МНК':<10} | {'NumPy':<10} | {'Истина':<8} | {'Ошибка'}")

    for name, b, bnp, bt in zip(names, beta, beta_np, true_beta):
        print(f"{name:<6} | {b:<10.4f} | {bnp:<10.4f} | {bt:<8.1f} | {abs(b - bt):.4f}")

    y_pred = X @ beta
    r2, rmse = metrics(y, y_pred)
    print(f"\nR² = {r2:.4f}, RMSE = {rmse:.4f}")

    plt.figure(figsize=(7, 5))
    plt.scatter(y_pred, y, alpha=0.6, color='steelblue')
    plt.plot([y.min(), y.max()], [y.min(), y.max()], 'r--', label='y = ŷ')
    plt.xlabel("Прогноз ŷ");
    plt.ylabel("Наблюдение y")
    plt.title("Задача 3: Прогноз vs Наблюдение")
    plt.legend();
    plt.grid(True)
    plt.savefig("task3_scatter.png", dpi=150);
    plt.show()


    plt.figure(figsize=(7, 4))
    plt.scatter(y_pred, y - y_pred, alpha=0.6, color='crimson')
    plt.axhline(0, color='black', ls='--')
    plt.xlabel("ŷ");
    plt.ylabel("Остаток")
    plt.title("Остатки")
    plt.grid(True)
    plt.savefig("task3_residuals.png", dpi=150);
    plt.show()


if __name__ == "__main__":
    task_1()
    task_2()
    task_3()