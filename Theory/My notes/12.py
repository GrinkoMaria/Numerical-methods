import math
import numpy as np

def forward_diff(y, i, h):
    return (y[i + 1] - y[i]) / h

def backward_diff(y, i, h):
    return (y[i] - y[i - 1]) / h

def central_diff(y, i, h):
    return (y[i + 1] - y[i - 1]) / (2 * h)


def ticket_12():
    print("Билет 12.")

    x = np.array([0.0, 0.1, 0.2, 0.3, 0.4])
    y = np.array([0.0, 0.0998334, 0.1986693, 0.2955202, 0.3894183])
    h = 0.1

    i = 2
    exact = math.cos(0.2)

    print(f"Точка: x = {x[i]:.1f}, шаг h = {h}")
    print(f"Точное значение f'(0.2) = cos(0.2) ≈ {exact:.6f}\n")

    d_forward = forward_diff(y, i, h)
    d_backward = backward_diff(y, i, h)
    d_central = central_diff(y, i, h)

    err_f = abs(d_forward - exact)
    err_b = abs(d_backward - exact)
    err_c = abs(d_central - exact)

    print(f"{'Формула':<22} | {'Значение':<12} | {'Абс. ошибка':<12} | {'Отн. ошибка (%)'}")
    print("-" * 68)
    print(f"{'Вперёд (O(h))':<22} | {d_forward:<12.6f} | {err_f:<12.6e} | {err_f/exact*100:.4f}%")
    print(f"{'Назад (O(h))':<22} | {d_backward:<12.6f} | {err_b:<12.6e} | {err_b/exact*100:.4f}%")
    print(f"{'Центральная (O(h^2))':<22} | {d_central:<12.6f} | {err_c:<12.6e} | {err_c/exact*100:.4f}%")

    print("\n3. Влияние шага h на центральную разность:")
    f = lambda t: math.sin(t)
    h_values = [1e-1, 1e-2, 1e-3, 1e-5, 1e-8, 1e-12]

    print(f"{'h':<10} | {'Приближение':<16} | {'Абс. ошибка'}")
    print("-" * 46)
    for hh in h_values:
        approx = (f(0.2 + hh) - f(0.2 - hh)) / (2 * hh)
        err = abs(approx - exact)
        print(f"{hh:<10.0e} | {approx:<16.10f} | {err:.2e}")


    print("Вывод:")
    print("Центральная разность точнее односторонних: её ошибка O(h²),")
    print("а у формул вперёд/назад O(h). При h=0.1 ошибка центральной")
    print("разности на порядок меньше. Но при слишком малом h (1e-12)")
    print("начинает доминировать ошибка округления O(ε/h), и точность")
    print("снова падает. Оптимальный h — компромисс между усечением")
    print("и округлением.")


if __name__ == "__main__":
    ticket_12()