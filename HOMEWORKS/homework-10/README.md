# Домашнее задание 20.12.2026.
*Итерационный метод Якоби для решения СЛАУ*

---
## Задание №1
```
# ── Функции интерполяции ────────────────────────────────────
def linear_interp(x_nodes, y_nodes, x):
    x = np.asarray(x, dtype=float)
    result = np.empty_like(x)
    for k, xv in enumerate(x):
        idx = np.searchsorted(x_nodes, xv) - 1
        idx = np.clip(idx, 0, len(x_nodes) - 2)
        x0, x1 = x_nodes[idx], x_nodes[idx + 1]
        y0, y1 = y_nodes[idx], y_nodes[idx + 1]
        result[k] = y0 + (y1 - y0) * (xv - x0) / (x1 - x0)
    return result

def lagrange(x_nodes, y_nodes, x):
    x = np.asarray(x, dtype=float)
    x_nodes = np.asarray(x_nodes, dtype=float)
    y_nodes = np.asarray(y_nodes, dtype=float)
    n = len(x_nodes)
    result = np.zeros_like(x)
    for i in range(n):
        L = np.ones_like(x)
        for j in range(n):
            if i != j:
                L *= (x - x_nodes[j]) / (x_nodes[i] - x_nodes[j])
        result += y_nodes[i] * L
    return result

# ------------ЗАДАЧА №1. Восстановление e^x------------

print("=" * 70)
print("ЗАДАЧА 1. Интерполяция e^x")
print("=" * 70)

x_nodes = np.array([0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0])
y_nodes = np.array([1.000, 1.649, 2.718, 4.482, 7.389, 12.182, 20.086])

x_test = np.array([0.25, 0.75, 1.25, 1.75, 2.25, 2.75])
y_exact = np.exp(x_test)

y_lin = linear_interp(x_nodes, y_nodes, x_test)
y_lag = lagrange(x_nodes, y_nodes, x_test)

print(f"{'x':>6} | {'e^x':>10} | {'Линейная':>10} | {'Ош.лин':>10} | "
      f"{'Лагранж':>10} | {'Ош.лаг':>10}")
print("-" * 70)
for i, xv in enumerate(x_test):
    print(f"{xv:>6.2f} | {y_exact[i]:>10.4f} | {y_lin[i]:>10.4f} | "
          f"{abs(y_lin[i]-y_exact[i]):>10.2e} | {y_lag[i]:>10.4f} | "
          f"{abs(y_lag[i]-y_exact[i]):>10.2e}")

print(f"\nМакс. ошибка линейной:  {np.max(np.abs(y_lin - y_exact)):.3e}")
print(f"Макс. ошибка Лагранжа:  {np.max(np.abs(y_lag - y_exact)):.3e}")
print(f"Отношение (во сколько раз Лагранж точнее): "
      f"{np.max(np.abs(y_lin - y_exact)) / np.max(np.abs(y_lag - y_exact)):.1f}")

x_dense = np.linspace(0, 3, 300)
plt.figure(figsize=(9, 5))
plt.plot(x_dense, np.exp(x_dense), 'k-', lw=2, label='e^x (эталон)')
plt.plot(x_nodes, y_nodes, 'ko', ms=7, label='узлы')
plt.plot(x_dense, lagrange(x_nodes, y_nodes, x_dense), 'b--', label='Лагранж')
plt.plot(x_dense, linear_interp(x_nodes, y_nodes, x_dense), 'r:', lw=1.5, label='Линейная')
plt.xlabel('x'); plt.ylabel('y')
plt.title('Задача 1: интерполяция e^x')
plt.legend(); plt.grid(alpha=0.3)
plt.tight_layout(); plt.show()

```
---
## Задание №2
```
# ------------ ЗАДАЧА №2. Функция |x| с изломом ---------
print("\n" + "=" * 70)
print("ЗАДАЧА 2. Интерполяция |x| на [-2, 2]")
print("=" * 70)

x_nodes2 = np.array([-2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2], dtype=float)
y_nodes2 = np.abs(x_nodes2)

x_test2 = np.array([-1.75, -0.75, -0.25, 0.25, 0.75, 1.75])
y_exact2 = np.abs(x_test2)

y_lin2 = linear_interp(x_nodes2, y_nodes2, x_test2)
y_lag2 = lagrange(x_nodes2, y_nodes2, x_test2)

print(f"{'x':>6} | {'|x|':>8} | {'Линейная':>10} | {'Ош.лин':>10} | "
      f"{'Лагранж':>10} | {'Ош.лаг':>10}")
print("-" * 70)
for i, xv in enumerate(x_test2):
    print(f"{xv:>6.2f} | {y_exact2[i]:>8.3f} | {y_lin2[i]:>10.4f} | "
          f"{abs(y_lin2[i]-y_exact2[i]):>10.2e} | {y_lag2[i]:>10.4f} | "
          f"{abs(y_lag2[i]-y_exact2[i]):>10.2e}")

x_dense2 = np.linspace(-2, 2, 400)
plt.figure(figsize=(9, 5))
plt.plot(x_dense2, np.abs(x_dense2), 'k-', lw=2, label='|x| (эталон)')
plt.plot(x_nodes2, y_nodes2, 'ko', ms=7, label='узлы')
plt.plot(x_dense2, lagrange(x_nodes2, y_nodes2, x_dense2), 'b--', label='Лагранж')
plt.plot(x_dense2, linear_interp(x_nodes2, y_nodes2, x_dense2), 'r:', lw=1.5, label='Линейная')
plt.xlabel('x'); plt.ylabel('y')
plt.title('Задача 2: интерполяция |x| (излом в нуле)')
plt.legend(); plt.grid(alpha=0.3)
plt.tight_layout(); plt.show()

```
---
## Задание №3
```
print("\n" + "=" * 70)
print("ЗАДАЧА 3. Восстановление пропущенного значения")
print("=" * 70)

hours = np.array([0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22], dtype=float)
temps = np.array([15.2, 14.1, 13.5, 14.8, 17.2, 20.5, 23.1,
                  24.0, 23.2, 20.1, 17.5, 15.8])

mask = hours != 12
h11 = hours[mask]
t11 = temps[mask]

val12_lin = linear_interp(h11, t11, np.array([12.0]))[0]
val12_lag = lagrange(h11, t11, np.array([12.0]))[0]
true12 = 23.1

print(f"\nВосстановление при x=12 (истина = {true12}):")
print(f"{'Метод':>12} | {'Значение':>10} | {'Абс.ош.':>10} | {'Отн.ош., %':>12}")
print("-" * 55)
for name, val in [("Линейная", val12_lin), ("Лагранж", val12_lag)]:
    err = abs(val - true12)
    rel = err / true12 * 100
    print(f"{name:>12} | {val:>10.4f} | {err:>10.4f} | {rel:>12.3f}")

x_dense3 = np.linspace(0, 22, 500)
plt.figure(figsize=(10, 5))
plt.plot(h11, t11, 'ko', ms=7, label='узлы (без x=12)')
plt.plot(x_dense3, lagrange(h11, t11, x_dense3), 'b--', label='Лагранж')
plt.plot(x_dense3, linear_interp(h11, t11, x_dense3), 'r:', lw=1.5, label='Линейная')
plt.plot(12, true12, 'g*', ms=15, label='истина (12, 23.1)')
plt.plot(12, val12_lin, 'r^', ms=10, label=f'лин.: {val12_lin:.2f}')
plt.plot(12, val12_lag, 'bv', ms=10, label=f'лагр.: {val12_lag:.2f}')
plt.xlabel('Час'); plt.ylabel('t, °C')
plt.title('Задача 3: восстановление температуры при x=12')
plt.legend(); plt.grid(alpha=0.3)
plt.tight_layout(); plt.show()

print("\nВосстановление в точках 3, 7, 13, 19:")
x_extra = np.array([3, 7, 13, 19], dtype=float)
lin_extra = linear_interp(h11, t11, x_extra)
lag_extra = lagrange(h11, t11, x_extra)
print(f"{'x':>4} | {'Линейная':>10} | {'Лагранж':>10} | {'Разница':>10}")
print("-" * 45)
for i, xv in enumerate(x_extra):
    print(f"{xv:>4.0f} | {lin_extra[i]:>10.2f} | {lag_extra[i]:>10.2f} | "
          f"{abs(lin_extra[i]-lag_extra[i]):>10.2f}")

```
---
# Отчет вывода по заданиям
---

## Графики:

![](screens/plot1.png)
![](screens/plot2.png)
![](screens/plot3.png)
![](screens/plot4.png)
![](screens/plot5.png)

---
## Вывод терминала:

![](screens/terminal1.png)
![](screens/terminal2.png)