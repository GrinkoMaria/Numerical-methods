import math
import numpy as np

def trapezoid(f, a, b, n):
    h = (b - a) / n
    x = np.linspace(a, b, n + 1)
    y = f(x)
    return h * (0.5 * y[0] + np.sum(y[1:-1]) + 0.5 * y[-1])


def ticket_14():
    print("Билет 14.")


    f = lambda x: np.exp(x)
    a, b = 0.0, 1.0
    exact = math.e - 1.0  # e - 1 ≈ 1.7182818

    print(f"Интеграл: I = ∫_0^1 e^x dx = e - 1 ≈ {exact:.7f}\n")

    I4 = trapezoid(f, a, b, 4)
    I8 = trapezoid(f, a, b, 8)

    E4 = abs(I4 - exact)
    E8 = abs(I8 - exact)

    print(f"{'n':<5} | {'Приближение':<14} | {'Абс. ошибка'}")
    print("-" * 40)
    print(f"{4:<5} | {I4:<14.7f} | {E4:.7e}")
    print(f"{8:<5} | {I8:<14.7f} | {E8:.7e}")

    ratio = E4 / E8
    print(f"\n2. Отношение ошибок E4 / E8 = {ratio:.4f} (теория для O(h²): ≈ 4)\n")

    I_runge = I8 + (I8 - I4) / 3.0
    err_runge = abs(I_runge - exact)

    print(f"3. Уточнение по Рунге:")
    print(f"   I ≈ I8 + (I8 - I4)/3 = {I_runge:.7f}")
    print(f"   Абсолютная ошибка уточнённого значения: {err_runge:.2e}")

    print("\n4. Сравнение ошибок:")
    print(f"   Ошибка n=8:         {E8:.2e}")
    print(f"   Ошибка после Рунге: {err_runge:.2e}")
    print(f"   Улучшение примерно в {E8/err_runge:.1f} раз\n")

    print("Вывод:")
    print("Отношение E4/E8 ≈ 4 подтверждает порядок O(h²) метода трапеций.")
    print("Правило Рунге (I ≈ I8 + (I8-I4)/3) даёт результат, на порядок точнее,")
    print("и не требует новых вычислений функции. Метод устойчив: с ростом n")
    print("ошибка убывает, как h², но слишком большое n может усилить")
    print("накопление ошибок округления.")

if __name__ == "__main__":
    ticket_14()