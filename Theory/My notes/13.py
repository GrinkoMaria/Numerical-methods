import numpy as np

def rect_left(f, a, b, n):
    h = (b - a) / n
    x = np.linspace(a, b, n + 1)
    return h * np.sum(f(x[:-1]))

def rect_right(f, a, b, n):
    h = (b - a) / n
    x = np.linspace(a, b, n + 1)
    return h * np.sum(f(x[1:]))

def rect_mid(f, a, b, n):
    h = (b - a) / n
    x_mid = np.linspace(a + h / 2, b - h / 2, n)
    return h * np.sum(f(x_mid))


def ticket_13():
    print("Билет 13")

    f = lambda x: x**2
    a, b = 0.0, 1.0
    exact = 1.0 / 3.0
    n = 4
    h = (b - a) / n

    print(f"Интеграл: I = ∫_0^1 x² dx = 1/3 ≈ {exact:.6f}")
    print(f"n = {n}, h = {h}\n")

    I_left = rect_left(f, a, b, n)
    I_right = rect_right(f, a, b, n)
    I_mid = rect_mid(f, a, b, n)

  
    methods = [
        ("Левых", I_left),
        ("Правых", I_right),
        ("Средних", I_mid)
    ]

    print(f"{'Метод':<12} | {'Значение':<12} | {'Абс. ошибка':<14} | {'Отн. ошибка (%)'}")
    
    for name, val in methods:
        abs_err = abs(val - exact)
        rel_err = abs_err / exact * 100
        print(f"{name:<12} | {val:<12.6f} | {abs_err:<14.6e} | {rel_err:.4f}%")

    print("\n3. Влияние n на точность:")
    print(f"{'n':<5} | {'h':<8} | {'Ошибка лев.':<12} | {'Ошибка сред.':<12} | {'Отн. умен. (лев)':<16} | {'Отн. умен. (сред)'}")


    prev_el = None
    prev_em = None
    for nn in [4, 8, 16, 32]:
        hh = (b - a) / nn
        il = rect_left(f, a, b, nn)
        im = rect_mid(f, a, b, nn)
        el = abs(il - exact)
        em = abs(im - exact)

        ratio_l = f"{prev_el / el:.1f}x" if prev_el else "-"
        ratio_m = f"{prev_em / em:.1f}x" if prev_em else "-"
        print(f"{nn:<5} | {hh:<8.4f} | {el:<12.2e} | {em:<12.2e} | {ratio_l:<16} | {ratio_m}")

        prev_el, prev_em = el, em


    print("Вывод:")
    print("Метод средних прямоугольников даёт наименьшую погрешность при том же n,")
    print("так как формула использует середину отрезка и имеет порядок O(h²),")
    print("в то время как левые/правые — O(h). При увеличении n вдвое ошибка")
    print("левых/правых уменьшается примерно в 2 раза, а средних — в 4 раза.")

if __name__ == "__main__":
    ticket_13()