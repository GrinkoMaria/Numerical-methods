import numpy as np

def least_squares_linear(x, y):
    n = len(x)
    sum_x = np.sum(x)
    sum_y = np.sum(y)
    sum_xx = np.sum(x * x)
    sum_xy = np.sum(x * y)
    a = (n * sum_xy - sum_x * sum_y) / (n * sum_xx - sum_x ** 2)
    b = (sum_y - a * sum_x) / n
    return a, b


def ticket_11():
    print("Билет 11.")
    
    x = np.array([0.0, 1.0, 2.0, 3.0, 4.0])
    y = np.array([1.0, 3.0, 4.0, 6.0, 7.0])
    n = len(x)
    
    sum_x = np.sum(x)
    sum_y = np.sum(y)
    sum_xx = np.sum(x**2)
    sum_xy = np.sum(x * y)
    
    print("1. Нормальная система A^T A * beta = A^T y:")
    print(f"   n = {n}")
    print(f"   Σx = {sum_x:.1f}, Σy = {sum_y:.1f}, Σx² = {sum_xx:.1f}, Σxy = {sum_xy:.1f}")
    print(f"   Система:")
    print(f"   [{n}       {sum_x}] [a]   [{sum_y}]")
    print(f"   [{sum_x}  {sum_xx}] [b] = [{sum_xy}]")
    print()
    

    a_lec, b_lec = least_squares_linear(x, y)
    
    X = np.column_stack([np.ones(n), x])
    beta, _, _, _ = np.linalg.lstsq(X, y, rcond=None)
    a_mat, b_mat = beta[1], beta[0]
    
    print("2. Коэффициенты (y ≈ a*x + b):")
    print(f"   Вручную (из лекции):  a = {a_lec:.4f}, b = {b_lec:.4f}")
    print(f"   Через lstsq:          a = {a_mat:.4f}, b = {b_mat:.4f}")
    print(f"   Совпадают:            {np.allclose([a_lec, b_lec], [a_mat, b_mat])}\n")
    

    y_pred = a_mat * x + b_mat
    residuals = y - y_pred
    sse = np.sum(residuals ** 2)
    rmse = np.sqrt(sse / n)
    
    print("3. Остатки e_i = y_i - (a*x_i + b):")
    print(f"   {'x':<5} | {'y':<5} | {'ŷ':<8} | {'e_i':<8}")
    print("   " + "-" * 32)
    for xi, yi, ypi, ri in zip(x, y, y_pred, residuals):
        print(f"   {xi:<5.1f} | {yi:<5.1f} | {ypi:<8.4f} | {ri:<8.4f}")
    print(f"\n   SSE = Σe_i² = {sse:.4f}")
    print(f"   RMSE = sqrt(SSE/n) = {rmse:.4f}")
    
    y_true_test = 4.0
    y_pred_test = a_mat * 2.0 + b_mat
    abs_err = abs(y_pred_test - y_true_test)
    rel_err = abs_err / abs(y_true_test) * 100
    print(f"\n   Прогноз при x=2: ŷ={y_pred_test:.4f}, y={y_true_test:.1f}")
    print(f"   Абс. ошибка: {abs_err:.4f}, отн.: {rel_err:.2f}%")
    
    ATA = X.T @ X
    cond_ATA = np.linalg.cond(ATA)
    cond_X = np.linalg.cond(X)
    print(f"\n4. Обусловленность:")
    print(f"   cond(A^T A) = {cond_ATA:.2f}")
    print(f"   cond(X)     = {cond_X:.2f}")
    print(f"   cond(A^T A) ≈ cond(X)² = {cond_X**2:.2f} (подтверждение)")
    
    x_scaled = x * 10
    X_scaled = np.column_stack([np.ones(n), x_scaled])
    cond_scaled = np.linalg.cond(X_scaled.T @ X_scaled)
    print(f"\n   Влияние масштаба x (x*10):")
    print(f"   cond(A^T A) после масштабирования = {cond_scaled:.2f}")
    print("   (Резкий рост показывает, что МНК чувствителен к масштабу)")
    

    print("Вывод:")
    print("Нормальная система решена точно (вручную и через lstsq совпали).")
    print(f"SSE = {sse:.4f}, RMSE = {rmse:.4f} — модель хорошо описывает данные.")
    print(f"Число обусловленности cond(A^T A) ≈ {cond_ATA:.1f} — умеренное.")
    print("При увеличении масштаба x обусловленность резко растёт, поэтому")
    print("перед МНК данные желательно центрировать/нормировать, а для решения")
    print("использовать QR/SVD (lstsq), а не явное обращение A^T A.")

if __name__ == "__main__":
    ticket_11()