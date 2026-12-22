import math
import numpy as np


def rect_mid(f, a, b, n):
    h = (b - a) / n
    x_mid = np.linspace(a + h / 2, b - h / 2, n)
    return h * np.sum(f(x_mid))

def trapezoid(f, a, b, n):
    h = (b - a) / n
    x = np.linspace(a, b, n + 1)
    y = f(x)
    return h * (0.5 * y[0] + np.sum(y[1:-1]) + 0.5 * y[-1])


def ticket_15():
    print("БИЛЕТ 15. Квадратуры и МНК (квадратичная аппроксимация)")



    print("\nЧАСТЬ А. Квадратуры для I = ∫_0^1 e^x dx = e - 1 ≈ 1.7182818")
    f = lambda x: np.exp(x)
    a, b = 0.0, 1.0
    exact = math.e - 1.0
    n = 4

    I_mid = rect_mid(f, a, b, n)
    I_trap = trapezoid(f, a, b, n)

    err_mid = abs(I_mid - exact)
    err_trap = abs(I_trap - exact)

    print(f"{'Метод':<25} | {'Значение':<14} | {'Абс. ошибка'}")

    print(f"{'Средние прямоугольники':<25} | {I_mid:<14.7f} | {err_mid:.7e}")
    print(f"{'Трапеции':<25} | {I_trap:<14.7f} | {err_trap:.7e}")




    print("\nЧАСТЬ B. Квадратичная аппроксимация y ≈ c0 + c1*x + c2*x^2")
    x = np.array([0.0, 1.0, 2.0, 3.0])
    y = np.array([2.0, 3.0, 6.0, 11.0])

    X = np.column_stack([np.ones_like(x), x, x**2])

    ATA = X.T @ X
    ATy = X.T @ y

    print("\nНормальная система A^T A * c = A^T y (3x3):")
    print("A^T A =\n", ATA)
    print("A^T y =", ATy)

    c = np.linalg.solve(ATA, ATy)

    c_lstsq, _, _, _ = np.linalg.lstsq(X, y, rcond=None)

    print(f"\nКоэффициенты (solve):  c0={c[0]:.4f}, c1={c[1]:.4f}, c2={c[2]:.4f}")
    print(f"Коэффициенты (lstsq):  c0={c_lstsq[0]:.4f}, c1={c_lstsq[1]:.4f}, c2={c_lstsq[2]:.4f}")
    print(f"Совпадают: {np.allclose(c, c_lstsq)}")


    y_pred = X @ c
    residuals = y - y_pred
    sse = np.sum(residuals ** 2)
    rmse = np.sqrt(sse / len(y))

    print(f"\nОстатки e_i = y_i - ŷ_i:")
    for xi, yi, ypi, ri in zip(x, y, y_pred, residuals):
        print(f"  x={xi:.0f}: y={yi:.1f}, ŷ={ypi:.4f}, e={ri:.4f}")
    print(f"\nSSE = {sse:.6e}, RMSE = {rmse:.6e}")


    cond_ATA = np.linalg.cond(ATA)
    print(f"cond(A^T A) = {cond_ATA:.2f}")


    x_test = 1.5
    y_test_pred = c[0] + c[1]*x_test + c[2]*x_test**2
    print(f"Прогноз при x=1.5: ŷ = {y_test_pred:.4f}")


    print("Вывод:")
    print("Часть А: средние прямоугольники точнее трапеций при том же n=4")
    print("(обе имеют порядок O(h^2), но у средних меньше константа ошибки).")
    print("Часть Б: квадратичная модель точно проходит через все 4 точки (SSE≈0),")
    print("т.к. 3 параметра для 4 данных дают степень 2 и адекватны.")
    print("Рост степени полинома снижает смещение, но повышает чувствительность")
    print("МНК к выбросам и ухудшает cond(A^T A).")


if __name__ == "__main__":
    ticket_15()