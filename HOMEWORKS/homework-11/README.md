# Домашнее задание 20.12.2026.
*Аппроксимация и метод наименьших квадратов*

---
## Задание №1
```
# ── Взвешенный МНК (линейная модель y = a*x + b) ───────────
def least_squares_linear(x, y, w=None):
    """МНК для y = a*x + b. w — веса (по умолчанию единицы)."""
    x = np.asarray(x, float); y = np.asarray(y, float)
    if w is None:
        w = np.ones_like(x)
    else:
        w = np.asarray(w, float)
    Sw   = np.sum(w)
    Swx  = np.sum(w * x)
    Swy  = np.sum(w * y)
    Swxy = np.sum(w * x * y)
    Swxx = np.sum(w * x * x)
    denom = Sw * Swxx - Swx**2
    a = (Sw * Swxy - Swx * Swy) / denom
    b = (Swy - a * Swx) / Sw
    return a, b

def metrics(y, y_hat):
    """R^2 и RMSE"""
    y = np.asarray(y, float); y_hat = np.asarray(y_hat, float)
    ss_res = np.sum((y - y_hat)**2)
    ss_tot = np.sum((y - np.mean(y))**2)
    r2 = 1 - ss_res / ss_tot
    rmse = np.sqrt(np.mean((y - y_hat)**2))
    return r2, rmse

# ---------- ЗАДАЧА №1. Взвешенный МНК ------------
print("=" * 70)
print("ЗАДАЧА 1. Взвешенный МНК")
print("=" * 70)

rng = np.random.default_rng(3)
n = 25
x = rng.uniform(0, 10, n)
sigma = np.array([0.5]*10 + [3.0]*15)
eps = np.concatenate([rng.normal(0, 0.5, 10), rng.normal(0, 3.0, 15)])
y = 4*x - 1 + eps

a_ols, b_ols = least_squares_linear(x, y)
w = 1.0 / sigma**2
a_wls, b_wls = least_squares_linear(x, y, w)

p_ols = np.polyfit(x, y, 1)
p_wls = np.polyfit(x, y, 1, w=1.0/sigma)

print(f"{'Метод':>16} | {'a':>8} | {'b':>8} | {'R^2':>8} | {'RMSE':>8}")
print("-" * 60)
for name, a, b in [("Обычный МНК", a_ols, b_ols),
                   ("Взвешенный МНК", a_wls, b_wls)]:
    r2, rmse = metrics(y, a*x + b)
    print(f"{name:>16} | {a:>8.4f} | {b:>8.4f} | {r2:>8.4f} | {rmse:>8.4f}")
print(f"{'Истина':>16} | {4.0:>8.4f} | {-1.0:>8.4f} | {'—':>8} | {'—':>8}")
print(f"\npolyfit OLS: a={p_ols[0]:.4f}, b={p_ols[1]:.4f}")
print(f"polyfit WLS: a={p_wls[0]:.4f}, b={p_wls[1]:.4f}")

plt.figure(figsize=(9, 5))
plt.scatter(x[:10], y[:10], c='g', marker='o', s=60, label='σ=0.5 (точные)')
plt.scatter(x[10:], y[10:], c='r', marker='s', s=60, label='σ=3.0 (шумные)')
xs = np.linspace(0, 10, 200)
plt.plot(xs, 4*xs - 1, 'k-', lw=2, label='истина')
plt.plot(xs, a_ols*xs + b_ols, 'r--', lw=1.5, label='обычный МНК')
plt.plot(xs, a_wls*xs + b_wls, 'b:', lw=2, label='взвешенный МНК')
plt.xlabel('x'); plt.ylabel('y')
plt.title('Задача 1: МНК vs взвешенный МНК')
plt.legend(); plt.grid(alpha=0.3)
plt.tight_layout(); plt.show()

res_ols = y - (a_ols*x + b_ols)
res_wls = y - (a_wls*x + b_wls)
plt.figure(figsize=(9, 5))
plt.scatter(x[:10], res_ols[:10], c='g', marker='o', s=60,
            label='OLS, σ=0.5')
plt.scatter(x[10:], res_ols[10:], c='r', marker='s', s=60,
            label='OLS, σ=3.0')
plt.scatter(x[:10], res_wls[:10], c='b', marker='^', s=60,
            label='WLS, σ=0.5')
plt.scatter(x[10:], res_wls[10:], c='m', marker='v', s=60,
            label='WLS, σ=3.0')
plt.axhline(0, color='k', lw=0.5)
plt.xlabel('x'); plt.ylabel('Остаток')
plt.title('Задача 1: остатки')
plt.legend(fontsize=8); plt.grid(alpha=0.3)
plt.tight_layout(); plt.show()
```
---
## Задание №2
```

# ------------ ЗАДАЧА №2. Полиномиальная аппроксимация ---------------
print("\n" + "=" * 70)
print("ЗАДАЧА 2. Подбор степени полинома")
print("=" * 70)

rng = np.random.default_rng(4)
n = 50
x2 = rng.uniform(-3, 3, n)
y2 = x2**3 - 2*x2**2 + x2 + 5 + rng.normal(0, 2, n)

print(f"{'Степень':>8} | {'R^2':>8} | {'RMSE':>8} | Коэффициенты")
print("-" * 70)
coeffs = {}
for deg in [1, 2, 3, 4, 5]:
    p = np.polyfit(x2, y2, deg)
    coeffs[deg] = p
    yh = np.polyval(p, x2)
    r2, rmse = metrics(y2, yh)
    print(f"{deg:>8} | {r2:>8.4f} | {rmse:>8.4f} | {np.round(p, 3)}")

plt.figure(figsize=(10, 6))
plt.scatter(x2, y2, c='k', s=20, alpha=0.6, label='данные')
xs2 = np.linspace(-3, 3, 400)
colors = ['r', 'g', 'b', 'orange', 'm']
for deg, c in zip([1, 2, 3, 4, 5], colors):
    plt.plot(xs2, np.polyval(coeffs[deg], xs2), c, lw=1.5,
             label=f'степень {deg}')
plt.xlabel('x'); plt.ylabel('y')
plt.title('Задача 2: полиномы степеней 1–5')
plt.legend(); plt.grid(alpha=0.3)
plt.tight_layout(); plt.show()

fig, axes = plt.subplots(1, 3, figsize=(15, 4))
for ax, deg in zip(axes, [1, 3, 5]):
    res = y2 - np.polyval(coeffs[deg], x2)
    ax.scatter(x2, res, c='k', s=20, alpha=0.6)
    ax.axhline(0, color='r', lw=0.8)
    ax.set_title(f'Остатки, степень {deg}')
    ax.set_xlabel('x'); ax.set_ylabel('y - ŷ')
    ax.grid(alpha=0.3)
plt.tight_layout(); plt.show()

print(f"\nПрогноз при x=4:")
for deg in [3, 5]:
    print(f"  степень {deg}: y(4) = {np.polyval(coeffs[deg], 4):.3f}")
print(f"  истина (без шума): {4**3 - 2*4**2 + 4 + 5:.3f}")
```
---
## Задание №3
```
print("\n" + "=" * 70)
print("ЗАДАЧА 3. Многомерная регрессия")
print("=" * 70)

rng = np.random.default_rng(5)
n = 100
x1 = rng.uniform(0, 5, n)
x2 = rng.uniform(0, 5, n)
y3 = 2*x1 + 3*x2 + 4 + rng.normal(0, 1, n)

X = np.column_stack([np.ones(n), x1, x2])
beta = np.linalg.solve(X.T @ X, X.T @ y3)
beta_np, *_ = np.linalg.lstsq(X, y3, rcond=None)

print(f"{'Коэфф.':>8} | {'МНК':>10} | {'NumPy':>10} | {'Истина':>8} | {'Ошибка':>10}")
print("-" * 60)
true_vals = [4.0, 2.0, 3.0]
for i, name in enumerate(['β0', 'β1', 'β2']):
    print(f"{name:>8} | {beta[i]:>10.4f} | {beta_np[i]:>10.4f} | "
          f"{true_vals[i]:>8.1f} | {abs(beta[i]-true_vals[i]):>10.4f}")

y_hat = X @ beta
r2, rmse = metrics(y3, y_hat)
print(f"\nR^2 = {r2:.4f}, RMSE = {rmse:.4f}")

plt.figure(figsize=(7, 6))
plt.scatter(y_hat, y3, c='b', s=20, alpha=0.6)
lims = [min(y3.min(), y_hat.min()), max(y3.max(), y_hat.max())]
plt.plot(lims, lims, 'r--', lw=1.5, label='y = ŷ')
plt.xlabel('Прогноз ŷ'); plt.ylabel('Наблюдение y')
plt.title(f'Задача 3: y vs ŷ (R²={r2:.4f})')
plt.legend(); plt.grid(alpha=0.3)
plt.tight_layout(); plt.show()

plt.figure(figsize=(7, 5))
plt.scatter(y_hat, y3 - y_hat, c='g', s=20, alpha=0.6)
plt.axhline(0, color='r', lw=0.8)
plt.xlabel('Прогноз ŷ'); plt.ylabel('Остаток y - ŷ')
plt.title('Задача 3: остатки')
plt.grid(alpha=0.3)
plt.tight_layout(); plt.show()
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
![](screens/plot6.png)

---
## Вывод терминала:

![](screens/terminal.png)