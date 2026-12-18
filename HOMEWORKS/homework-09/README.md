# Домашнее задание 3.12.2026.
*Итерационные методы и метод Якоби*

---
## Задание №1
```
# Интерполяция по табличным данным

def check_dom(A):
    """Проверка строгого диагонального преобладания."""
    ok = True
    for i in range(len(A)):
        if abs(A[i,i]) <= np.sum(np.abs(A[i])) - abs(A[i,i]):
            ok = False
    return ok

def jacobi(A, b, eps=1e-8, max_iter=1000, x0=None):
    n = len(b)
    x = np.zeros(n) if x0 is None else np.array(x0, float)
    D = np.diag(A); R = A - np.diag(D)
    hist = [(0, np.linalg.norm(A@x - b), np.nan)]
    for k in range(1, max_iter+1):
        xn = (b - R@x) / D
        step = np.linalg.norm(xn - x)
        res = np.linalg.norm(A@xn - b)
        hist.append((k, res, step))
        x = xn
        if res < eps and step < eps:
            return x, hist, True, k
    return x, hist, False, max_iter

def plot_hist(hist, title=""):
    it = [h[0] for h in hist]; res = [h[1] for h in hist]
    st = [h[2] for h in hist]
    fig, ax = plt.subplots(1, 2, figsize=(11,4))
    ax[0].semilogy(it, res); ax[0].set_title(f"{title}: невязка"); ax[0].grid(alpha=.3)
    ax[1].semilogy(it[1:], st[1:]); ax[1].set_title(f"{title}: шаг"); ax[1].grid(alpha=.3)
    plt.tight_layout(); plt.show()

# ---------- Задача №1 ----------
def poisson(n):
    h = 1/(n+1)
    A = np.diag([2/h**2]*n) + np.diag([-1/h**2]*(n-1),1) + np.diag([-1/h**2]*(n-1),-1)
    return A, np.ones(n), h

for n in (20, 50):
    A, b, h = poisson(n)
    x, hist, conv, it = jacobi(A, b, eps=1e-8, max_iter=500000)
    xi = np.arange(1, n+1)*h
    u_ex = xi*(1-xi)/2
    err = np.max(np.abs(x - u_ex))
    print(f"n={n}: итераций={it}, сошёлся={conv}, макс.ошибка={err:.3e}")
    if n == 20:
        plt.figure(figsize=(7,4))
        plt.plot(xi, u_ex, 'k-', label='точное')
        plt.plot(xi, x, 'ro', ms=4, label='Якоби')
        plt.legend(); plt.grid(alpha=.3); plt.show()
    plot_hist(hist, f"n={n}")

```
---
## Задание №2
```
# ---------- Задача №2 ----------
A = np.array([[1,2,-3,1],[4,-1,1,2],[2,3,1,-1],[1,-2,3,5]], float)
b = np.array([5,0,10,3], float)

print("\nДоминирование до:", check_dom(A))
x, hist, conv, it = jacobi(A, b, eps=1e-10, max_iter=500)
print(f"Эксп.1 (как есть): сошёлся={conv}, итераций={it}")
plot_hist(hist, "Эксп.1 (как есть)")

perm = [1,0,3,2]
Ap, bp = A[perm], b[perm]
print("Доминирование после:", check_dom(Ap))
x, hist, conv, it = jacobi(Ap, bp, eps=1e-10, max_iter=500)
print(f"Эксп.2 (перестановка): сошёлся={conv}, итераций={it}")
plot_hist(hist, "Эксп.2 (перестановка)")

rng = np.random.default_rng(0)
for name, x0 in [("нули", np.zeros(4)), ("единицы", np.ones(4)),
                 ("случайный", rng.normal(size=4))]:
    _, _, conv, it = jacobi(Ap, bp, eps=1e-10, max_iter=500, x0=x0)
    print(f"x0={name}: итераций={it}, сошёлся={conv}")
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

![](screens/terminal.png)