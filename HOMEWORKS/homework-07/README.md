# Домашнее задание 3.12.2026.
*Вспомогательные функции и методы*

---
## Задание №1
```
def bisection(f, a, b, eps, max_iter=1000):
    """Метод половинного деления."""
    log = []
    k = 0
    while (b - a) / 2 >= eps and k < max_iter:
        k += 1
        c = (a + b) / 2
        log.append((k, a, b, c, f(c), b - a))
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c
    return c, log

def newton(f, df, x0, eps, max_iter=100):
    """Метод Ньютона. Возвращает корень и журнал итераций."""
    log = []
    x = x0
    for k in range(1, max_iter + 1):
        fx = f(x)
        dfx = df(x)
        
        # Защита от деления на ноль (или очень близкое к нулю)
        if abs(dfx) < 1e-12:
            log.append((k, x, fx, dfx, "Производная ~ 0!"))
            break
            
        dx = fx / dfx
        x_new = x - dx
        log.append((k, x, fx, dfx, x_new))
        
        if abs(x_new - x) < eps or abs(f(x_new)) < eps:
            return x_new, log
        x = x_new
        
    return x, log

def secant(f, x0, x1, eps, max_iter=100):
    """Метод секущих. Возвращает корень и журнал итераций."""
    log = []
    for k in range(1, max_iter + 1):
        fx0 = f(x0)
        fx1 = f(x1)
        
        if abs(fx1 - fx0) < 1e-12:
            log.append((k, x0, x1, "Деление на 0!", 0))
            break
            
        x2 = x1 - fx1 * (x1 - x0) / (fx1 - fx0)
        log.append((k, x0, x1, x2, f(x2)))
        
        if abs(x2 - x1) < eps or abs(f(x2)) < eps:
            return x2, log
            
        x0, x1 = x1, x2
        
    return x1, log


# ============================================================
# Задача 1. f(x) = x^3 - 2x - 5
# ============================================================
print("=" * 70)
print("ЗАДАЧА 1. f(x) = x^3 - 2x - 5")
print("=" * 70)

f1 = lambda x: x**3 - 2*x - 5
df1 = lambda x: 3*x**2 - 2
eps = 1e-10

# 1. График на [-1, 3]
x_vals = [-1 + i*0.1 for i in range(41)]
y_vals = [f1(x) for x in x_vals]
plt.figure()
plt.plot(x_vals, y_vals)
plt.axhline(0, color='black', linewidth=0.5)
plt.grid(True)
plt.title("Задача 1: f(x) = x^3 - 2x - 5")
plt.savefig("task1_plot.png")
plt.close()
print("График сохранён в task1_plot.png. Смена знака: f(2) =", f1(2), ", f(3) =", f1(3))

# 2. Методы
root_bis, log_bis = bisection(f1, 2, 3, eps)
root_new, log_new = newton(f1, df1, 2, eps)
root_sec, log_sec = secant(f1, 2, 3, eps)

# 3. Журналы
print("\n--- Журнал Ньютона ---")
print(f"{'k':<3} | {'x_k':<12} | {'f(x_k)':<12} | {'f\'(x_k)':<12} | {'x_{k+1}':<12}")
for k, x, fx, dfx, x_new in log_new:
    print(f"{k:<3} | {x:<12.6e} | {fx:<12.4e} | {dfx:<12.4e} | {x_new:<12.6e}")

print("\n--- Журнал Секущих ---")
print(f"{'k':<3} | {'x_{k-1}':<12} | {'x_k':<12} | {'x_{k+1}':<12} | {'f(x_{k+1})':<12}")
for k, x0, x1, x2, fx2 in log_sec:
    print(f"{k:<3} | {x0:<12.6e} | {x1:<12.6e} | {x2:<12.6e} | {fx2:<12.4e}")

# 4. Таблица
print("\n--- Итоговая таблица (Задача 1) ---")
print(f"{'Метод':<12} | {'Корень':<18} | {'Итераций':<8}")
print("-" * 45)
print(f"{'Бисекция':<12} | {root_bis:<18.12f} | {len(log_bis):<8}")
print(f"{'Секущие':<12} | {root_sec:<18.12f} | {len(log_sec):<8}")
print(f"{'Ньютон':<12} | {root_new:<18.12f} | {len(log_new):<8}")

print("\n[Вывод]")
print(f"Ньютон быстрее бисекции примерно в {len(log_bis) / len(log_new):.1f} раз.")
print(f"Корни до 10^-10 совпадают: {abs(root_bis - root_new) < 1e-9 and abs(root_bis - root_sec) < 1e-9}")

```
---
## Задание №2
```
# ============================================================
# Задача 2. f(x) = x^3 - 2x + 2
# ============================================================
print("\n" + "=" * 70)
print("ЗАДАЧА 2. f(x) = x^3 - 2x + 2")
print("=" * 70)

f2 = lambda x: x**3 - 2*x + 2
df2 = lambda x: 3*x**2 - 2
eps2 = 1e-10

# 1. График на [-3, 3]
x_vals = [-3 + i*0.1 for i in range(61)]
y_vals = [f2(x) for x in x_vals]
plt.figure()
plt.plot(x_vals, y_vals)
plt.axhline(0, color='black', linewidth=0.5)
plt.grid(True)
plt.title("Задача 2: f(x) = x^3 - 2x + 2")
plt.savefig("task2_plot.png")
plt.close()
print("График сохранён в task2_plot.png")

# 2. Ньютон с x0 = 0
print("\n--- Ньютон с x0 = 0 ---")
root_n0, log_n0 = newton(f2, df2, 0, eps2)
print(f"{'k':<3} | {'x_k':<10} | {'f(x_k)':<10} | {'f\'(x_k)':<10} | {'x_{k+1}':<10}")
for k, x, fx, dfx, x_new in log_n0:
    print(f"{k:<3} | {x:<10.4f} | {fx:<10.4f} | {dfx:<10.4f} | {x_new}")
if len(log_n0) >= 100:
    print("ВНИМАНИЕ: Метод зациклился (достигнут max_iter).")

# 3. Ньютон с x0 = -2
root_n2, log_n2 = newton(f2, df2, -2, eps2)

# 4. Секущие с x0 = -2, x1 = -1
root_s2, log_s2 = secant(f2, -2, -1, eps2)

# 5. Бисекция на [-2, -1]
root_b2, log_b2 = bisection(f2, -2, -1, eps2)

# 6. Таблица
print("\n--- Итоговая таблица (Задача 2) ---")
print(f"{'Метод':<12} | {'Старт':<10} | {'Корень':<18} | {'Итераций':<8}")
print("-" * 55)
print(f"{'Ньютон':<12} | {'0':<10} | {'расходится':<18} | {'>100':<8}")
print(f"{'Ньютон':<12} | {'-2':<10} | {root_n2:<18.12f} | {len(log_n2):<8}")
print(f"{'Секущие':<12} | {'-2, -1':<10} | {root_s2:<18.12f} | {len(log_s2):<8}")
print(f"{'Бисекция':<12} | {'[-2,-1]':<10} | {root_b2:<18.12f} | {len(log_b2):<8}")

print("\n[Вывод]")
print("Ньютон с x0 = 0 не сходится, так как x_k перескакивает между 0 и 1.")
print("Производная f'(x_k) в этих точках не равна нулю (f'(0) = -2, f'(1) = 1),")
print("однако шаг f(x_k)/f'(x_k) перекидывает точку на противоположную сторону корня.")

```
---
## Задание №3
```
# ============================================================
# Задача 3. f(x) = cos(x) - kx
# ============================================================
print("\n" + "=" * 70)
print("ЗАДАЧА 3. f(x) = cos(x) - kx")
print("=" * 70)

def make_f(k):
    return lambda x: math.cos(x) - k*x

def make_df(k):
    return lambda x: -math.sin(x) - k

# 1. k = 0.5, тремя методами
k = 0.5
f3 = make_f(k)
df3 = make_df(k)
eps3 = 1e-10

root_b3, log_b3 = bisection(f3, 0, 2, eps3)
root_n3, log_n3 = newton(f3, df3, 0.5, eps3)
root_s3, log_s3 = secant(f3, 0, 2, eps3)

print(f"\n--- k = {k}, три метода ---")
print(f"{'Метод':<12} | {'Корень':<18} | {'Итераций':<8}")
print("-" * 45)
print(f"{'Бисекция':<12} | {root_b3:<18.12f} | {len(log_b3):<8}")
print(f"{'Секущие':<12} | {root_s3:<18.12f} | {len(log_s3):<8}")
print(f"{'Ньютон':<12} | {root_n3:<18.12f} | {len(log_n3):<8}")

# 2. k = 1, 2, 5 (только Ньютон)
print("\n--- Зависимость от k (только Ньютон, eps = 1e-10) ---")
print(f"{'k':<5} | {'Корень':<18} | {'Итераций':<8}")
print("-" * 38)
for k_val in [0.5, 1, 2, 5]:
    fk = make_f(k_val)
    dfk = make_df(k_val)
    r, lg = newton(fk, dfk, 0.5, eps3)
    print(f"{k_val:<5} | {r:<18.12f} | {len(lg):<8}")

# 3. k = 0.5, разные eps
print("\n--- Зависимость от точности (k = 0.5) ---")
print(f"{'eps':<8} | {'Итераций':<8} | {'Факт. ошибка'}")
print("-" * 40)
true_root = root_n3 # берем точный корень из первого пункта
for e_val in [1e-4, 1e-8, 1e-12]:
    r, lg = newton(f3, df3, 0.5, e_val)
    err = abs(r - true_root)
    print(f"{e_val:<8.0e} | {len(lg):<8} | {err:.2e}")

print("\n[Вывод]")
print("С ростом k (увеличением наклона f(x) = cos(x) - kx) метод Ньютона сходится за")
print("меньшее число итераций, так как производная становится больше по модулю.")
print("Рост точности на 2 порядка (1e-4 -> 1e-6) требует всего ~1 итерации, что")
print("подтверждает квадратичную сходимость метода.")

```
---
# Вывод кода
---

![](screens/result1.png)
![](screens/result2.png)
![](screens/result3.png)
![](screens/result4.png)
![](screens/result5.png)

---
# Графики
---
*Задание №1*
![](screens/task1_plot.png)


*Задание №2*
![](screens/task2_plot.png)
