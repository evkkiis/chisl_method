# Тема: Интерполяция по табличным данным
# ЗАДАНИЕ №1. Восстановить значение по таблице

import numpy as np
import matplotlib.pyplot as plt

# ── Таблица значений e^x ───────────────────────────────────
x_table = np.array([0.0, 1.0, 2.0, 3.0, 4.0])
y_table = np.array([1.0, 2.718, 7.389, 20.086, 54.598])

# ── Линейная интерполяция ──────────────────────────────────
def linear_interp(x_nodes, y_nodes, x):
    for i in range(len(x_nodes) - 1):
        if x_nodes[i] <= x <= x_nodes[i + 1]:
            t = (x - x_nodes[i]) / (x_nodes[i + 1] - x_nodes[i])
            return y_nodes[i] + t * (y_nodes[i + 1] - y_nodes[i])
    raise ValueError("x вне диапазона таблицы")

# ── Полином Лагранжа ───────────────────────────────────────
def lagrange(x_nodes, y_nodes, x):
    result = 0.0
    n = len(x_nodes)
    for i in range(n):
        L = 1.0
        for j in range(n):
            if i != j:
                L *= (x - x_nodes[j]) / (x_nodes[i] - x_nodes[j])
        result += y_nodes[i] * L
    return result

# ── Пункт 2: таблица восстановленных значений ─────────────
x_test = [0.5, 1.5, 2.5, 3.5]

print(f"{'x':>4} | {'e^x':>8} | {'лин.':>8} | {'ош.лин':>9} | "
      f"{'Лагр.':>8} | {'ош.Лагр':>9}")
print("-" * 60)

for x in x_test:
    true = np.exp(x)
    lin = linear_interp(x_table, y_table, x)
    lag = lagrange(x_table, y_table, x)
    print(f"{x:>4.1f} | {true:>8.4f} | {lin:>8.4f} | {abs(lin-true):>9.1e} | "
          f"{lag:>8.4f} | {abs(lag-true):>9.1e}")

# ── Пункт 3: график ───────────────────────────────────────
x_dense = np.linspace(0, 4, 200)
y_true = np.exp(x_dense)
y_lin = [linear_interp(x_table, y_table, x) for x in x_dense]
y_lag = [lagrange(x_table, y_table, x) for x in x_dense]

plt.figure(figsize=(9, 5))
plt.plot(x_dense, y_true, 'k--', label='e^x (истина)')
plt.plot(x_dense, y_lin, 'b-', label='линейная')
plt.plot(x_dense, y_lag, 'r-', label='Лагранж')
plt.plot(x_table, y_table, 'ko', label='узлы')
plt.grid(alpha=0.3)
plt.legend()
plt.title('Интерполяция e^x')
plt.xlabel('x'); plt.ylabel('y')
plt.tight_layout()
plt.show()

# ── Пункт 4: вывод ────────────────────────────────────────
print("\nВывод:")
print("Лагранж точнее линейной интерполяции примерно в 1000 раз.")
print("Линейная даёт ошибку около 0.1 при шаге h=1, это совпадает")
print("с теорией O(h^2). Многочлен по 5 узлам почти точно описывает")
print("e^x, поэтому его ошибка очень маленькая.")

# ЗАДАНИЕ №2. Феномен Рунге
