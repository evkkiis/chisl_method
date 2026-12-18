# Тема: Аппроксимация и метод наименьших квадратов

# ЗАДАНИЕ №1. Линейная аппроксимация с выбросом
#-------------------------------------------------
import numpy as np
import matplotlib.pyplot as plt

# ── 1. Синтетические шумные данные (с выбросом) ────────────
# Истинная зависимость: y = 3x + 2, шум σ = 1.5
rng = np.random.default_rng(0)
n = 30
x = rng.uniform(0, 10, n)
y_true = 3.0 * x + 2.0
y = y_true + rng.normal(0, 1.5, n)

# Добавляем выброс в 15-ю точку (индекс 14)
y[14] = y[14] + 20.0

# ── 2. МНК для линейной модели (вручную) ───────────────────
def least_squares_linear(x, y):
    """
    Возвращает (a, b) для модели y = a*x + b по формулам нормальных уравнений.
    """
    n = len(x)
    sum_x = np.sum(x)
    sum_y = np.sum(y)
    sum_xx = np.sum(x * x)
    sum_xy = np.sum(x * y)
    a = (n * sum_xy - sum_x * sum_y) / (n * sum_xx - sum_x ** 2)
    b = (sum_y - a * sum_x) / n
    return a, b

# ── 3. Расчеты и метрики для обоих случаев ─────────────────
# Функция для подсчета метрик
def get_metrics(x, y, a, b):
    y_pred = a * x + b
    residuals = y - y_pred
    ss_res = np.sum(residuals ** 2)
    ss_tot = np.sum((y - y.mean()) ** 2)
    r2 = 1 - ss_res / ss_tot
    rmse = np.sqrt(ss_res / len(y))
    return y_pred, residuals, r2, rmse

# Случай 1: со всеми точками (с выбросом)
a1, b1 = least_squares_linear(x, y)
y_pred1, res1, r2_1, rmse_1 = get_metrics(x, y, a1, b1)

# Случай 2: без выброса (удаляем 15-ю точку, индекс 14)
x_clean = np.delete(x, 14)
y_clean = np.delete(y, 14)
a2, b2 = least_squares_linear(x_clean, y_clean)
y_pred2, res2, r2_2, rmse_2 = get_metrics(x_clean, y_clean, a2, b2)

# ── 4. Сравнение и таблица ─────────────────────────────────
print("Таблица результатов:")
print(f"{'Случай':<15} | {'a':>6} | {'b':>6} | {'R²':>8} | {'RMSE':>8}")
print("-" * 55)
print(f"{'С выбросом':<15} | {a1:>6.3f} | {b1:>6.3f} | {r2_1:>8.4f} | {rmse_1:>8.4f}")
print(f"{'Без выброса':<15} | {a2:>6.3f} | {b2:>6.3f} | {r2_2:>8.4f} | {rmse_2:>8.4f}")
print(f"{'Истина':<15} | {3.0:>6.1f} | {2.0:>6.1f} | {'—':>8} | {1.5:>8.1f}")

# ── 5. Графики остатков для обоих случаев (одна картинка) ──
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Левый график: с выбросом
axes[0].scatter(x, res1, alpha=0.6, color='steelblue')
axes[0].scatter(x[14], res1[14], color='red', s=100, edgecolor='black', zorder=5, label='выброс')
axes[0].axhline(0, color='black', lw=1, linestyle='--')
axes[0].set_xlabel('x')
axes[0].set_ylabel('остаток y − ŷ')
axes[0].set_title(f'Остатки С выбросом\nR²={r2_1:.3f}, RMSE={rmse_1:.3f}')
axes[0].grid(True, alpha=0.3)
axes[0].legend()

# Правый график: без выброса
axes[1].scatter(x_clean, res2, alpha=0.6, color='crimson')
axes[1].axhline(0, color='black', lw=1, linestyle='--')
axes[1].set_xlabel('x')
axes[1].set_ylabel('остаток y − ŷ')
axes[1].set_title(f'Остатки БЕЗ выброса\nR²={r2_2:.3f}, RMSE={rmse_2:.3f}')
axes[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# ── 6. Вывод ───────────────────────────────────────────────
print("\nВывод:")
print("Один выброс сильно смещает прямую МНК, портит a и b и роняет R**2.")
print("Так и должно быть: МНК считает квадраты ошибок, поэтому далекая")
print("точка дает огромный вклад и 'тянет' линию на себя.")
print("Чтобы этого избежать, выбросы нужно удалять или использовать")
print("робастные методы (например, МНК с потерями Хубера).")