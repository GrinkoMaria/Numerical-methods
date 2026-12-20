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

def task_1():
    print("Задача 1")

    rng = np.random.default_rng(0)
    n = 30
    x = rng.uniform(0, 10, n)
    y = 3.0 * x + 2.0 + rng.normal(0, 1.5, n)

    y_with_outlier = y.copy()
    y_with_outlier[15] += 20.0

    a1, b1 = least_squares_linear(x, y_with_outlier)
    y_pred1 = a1 * x +b1
    ss_res1 = np.sum((y_with_outlier - y_pred1) ** 2)
    ss_tot1 = np.sum((y_with_outlier - np.mean(y_with_outlier)) ** 2)
    r2_1 = 1 - ss_res1 / ss_tot1
    rmse_1 = np.sqrt(ss_res1 / n)

    mask = np.ones(n, dtype=bool)
    mask[15] = False
    x_clean = x[mask]
    y_clean = y_with_outlier[mask]

    a2, b2 = least_squares_linear(x_clean, y_clean)
    y_pred2 = a2 * x_clean + b2
    ss_res2 = np.sum((y_clean - y_pred2) ** 2)
    ss_tot2 = np.sum((y_clean - np.mean(y_clean)) ** 2)
    r2_2 = 1 - ss_res2 / ss_tot2
    rmse_2 = np.sqrt(ss_res2 / len(x_clean))

    print(f"{'Случай':<15} | {'a':<8} | {'b':<8} | {'R²':<8} | {'RMSE':<8}")
    print("-" * 55)
    print(f"{'С выбросом':<15} | {a1:<8.4f} | {b1:<8.4f} | {r2_1:<8.4f} | {rmse_1:<8.4f}")
    print(f"{'Без выброса':<15} | {a2:<8.4f} | {b2:<8.4f} | {r2_2:<8.4f} | {rmse_2:<8.4f}")
    print(f"{'Истина':<15} | {3.0:<8.1f} | {2.0:<8.1f} | {'—':<8} | {1.5:<8.1f}")

    residuals1 = y_with_outlier - y_pred1
    residuals2 = y_clean - y_pred2

    fig, axes = plt.subplots(1, 2, figsize=(12, 4))
    axes[0].scatter(y_pred1, residuals1, color='crimson')
    axes[0].axhline(0, color='black', ls='--')
    axes[0].set_title("Остатки (с выбросом)")
    axes[0].set_xlabel("ŷ");
    axes[0].set_ylabel("y - ŷ")
    axes[0].grid(True, alpha=0.3)

    axes[1].scatter(y_pred2, residuals2, color='steelblue')
    axes[1].axhline(0, color='black', ls='--')
    axes[1].set_title("Остатки (без выброса)")
    axes[1].set_xlabel("ŷ");
    axes[1].set_ylabel("y - ŷ")
    axes[1].grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig("task1.png", dpi=150, bbox_inches="tight")
    plt.show()

def task_2():
    print("Задача 2")

    rng = np.random.default_rng(1)
    n = 40
    x = rng.uniform(-5, 5, n)
    y = 0.5 * x ** 2 + 1.0 * x + 3.0 + rng.normal(0, 1.0, n)

    def fit_and_metrics(deg):
        coef = np.polyfit(x, y, deg)
        y_pred = np.polyval(coef, x)
        ss_res = np.sum((y - y_pred) ** 2)
        ss_tot = np.sum((y - np.mean(y)) ** 2)
        r2 = 1 - ss_res / ss_tot
        rmse = np.sqrt(ss_res / len(x))
        return coef, y_pred, r2, rmse

    c1, yp1, r2_1, rmse_1 = fit_and_metrics(1)
    c2, yp2, r2_2, rmse_2 = fit_and_metrics(2)
    c3, yp3, r2_3, rmse_3 = fit_and_metrics(3)

    print(f"{'Модель':<18} | {'R²':<8} | {'RMSE':<8} | {'Коэффициенты'}")
    print(f"{'Линейная':<18} | {r2_1:<8.4f} | {rmse_1:<8.4f} | {np.round(c1, 3)}")
    print(f"{'Квадратичная':<18} | {r2_2:<8.4f} | {rmse_2:<8.4f} | {np.round(c2, 3)}")
    print(f"{'Кубическая':<18} | {r2_3:<8.4f} | {rmse_3:<8.4f} | {np.round(c3, 3)}")
    print(f"{'Истина':<18} | {'—':<8} | {1.0:<8.1f} | [0.5, 1.0, 3.0]")

    residuals_lin = y - yp1
    residuals_quad = y - yp2

    fig, axes = plt.subplots(2, 2, figsize=(13, 10))

    axes[0, 0].scatter(x, y, alpha=0.6, color='steelblue', label='Данные')
    axes[0, 0].plot(np.sort(x), np.polyval(c1, np.sort(x)), 'r-', lw=2, label='Линейная')
    axes[0, 0].set_title(f"Линейная модель (R²={r2_1:.3f})")
    axes[0, 0].legend();
    axes[0, 0].grid(True, alpha=0.3)

    axes[0, 1].scatter(x, y, alpha=0.6, color='steelblue', label='Данные')
    axes[0, 1].plot(np.sort(x), np.polyval(c2, np.sort(x)), 'g-', lw=2, label='Квадратичная')
    axes[0, 1].set_title(f"Квадратичная модель (R²={r2_2:.3f})")
    axes[0, 1].legend();
    axes[0, 1].grid(True, alpha=0.3)

    axes[1, 0].scatter(x, y, alpha=0.6, color='steelblue', label='Данные')
    axes[1, 0].plot(np.sort(x), np.polyval(c3, np.sort(x)), 'm-', lw=2, label='Кубическая')
    axes[1, 0].set_title(f"Кубическая модель (R²={r2_3:.3f})")
    axes[1, 0].legend();
    axes[1, 0].grid(True, alpha=0.3)

    axes[1, 1].scatter(yp1, y - yp1, alpha=0.6, color='red', label='Линейная')
    axes[1, 1].scatter(yp2, y - yp2, alpha=0.6, color='green', label='Квадратичная')
    axes[1, 1].axhline(0, color='black', ls='--')
    axes[1, 1].set_title("Остатки: линейная vs квадратичная")
    axes[1, 1].set_xlabel("ŷ");
    axes[1, 1].set_ylabel("y - ŷ")
    axes[1, 1].legend();
    axes[1, 1].grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig("task2_models.png", dpi=150, bbox_inches="tight")
    plt.show()

if __name__ == "__main__":
    task_1()
    task_2()