# ---------------------------------------------------------------------------
# ЗАДАНИЕ №1. Сравнить скорость сходимости при разной степени доминирования
# ---------------------------------------------------------------------------

import numpy as np
import matplotlib.pyplot as plt

def jacobi(A, b, x0=None, eps=1e-10, max_iter=1000, verbose=False):
    """
    Метод Якоби для решения Ax = b.
    Возвращает: (x, journal, status)
    x — найденное приближение
    journal — список записей {iter, residual, step}
    status — 'ok' | 'max_iter' | 'diverged'
    """
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)
    n = len(b)

    if x0 is None:
        x = np.zeros(n)
    else:
        x = np.array(x0, dtype=float)

    diag = np.diag(A)
    if np.any(np.abs(diag) < 1e-15):
        raise ValueError("На диагонали есть нули — метод Якоби неприменим")

    journal = []
    prev_residual = None

    for k in range(1, max_iter + 1):
        # ── Итерация Якоби ──────────────────────────────────
        x_new = (b - A @ x + diag * x) / diag

        # ── Контрольные величины ────────────────────────────
        residual = np.linalg.norm(A @ x_new - b)
        step = np.linalg.norm(x_new - x)

        journal.append({
            "iter": k,
            "residual": residual,
            "step": step,
        })

        if verbose:
            print(f"iter {k:3d}: residual = {residual:.3e}, "
                  f"step = {step:.3e}")

        # ── Проверка расходимости ───────────────────────────
        if prev_residual is not None and residual > 1e6 * prev_residual:
            return x_new, journal, "diverged"
        prev_residual = residual

        # ── Условия остановки ───────────────────────────────
        if step < eps or residual < eps:
            return x_new, journal, "ok"

        x = x_new

    return x, journal, "max_iter"


def plot_convergence(journal, x_exact=None, A=None, b=None):
    """Строит графики невязки и шага по итерациям."""
    iters = [r["iter"] for r in journal]
    residuals = [r["residual"] for r in journal]
    steps = [r["step"] for r in journal]

    fig, axes = plt.subplots(1, 2, figsize=(13, 5))

    axes[0].semilogy(iters, residuals, 'o-', color='steelblue', lw=2)
    axes[0].set_xlabel("Итерация")
    axes[0].set_ylabel(r"$\|Ax^{(k)} - b\|$")
    axes[0].set_title("Невязка")
    axes[0].grid(True, alpha=0.3)

    axes[1].semilogy(iters, steps, 's-', color='crimson', lw=2)
    axes[1].set_xlabel("Итерация")
    axes[1].set_ylabel(r"$\|x^{(k+1)} - x^{(k)}\|$")
    axes[1].set_title("Шаг")
    axes[1].grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()


def plot_residuals_together(journals, labels):
    """Пункт 3: невязки трёх систем на одном графике."""
    colors = ['steelblue', 'crimson', 'seagreen']
    plt.figure(figsize=(8, 5))
    for journal, label, color in zip(journals, labels, colors):
        iters = [r["iter"] for r in journal]
        residuals = [r["residual"] for r in journal]
        plt.semilogy(iters, residuals, 'o-', color=color, lw=2, label=label)
    plt.xlabel("Итерация")
    plt.ylabel(r"$\|Ax^{(k)} - b\|$")
    plt.title("Невязка для трёх систем (разная степень доминирования)")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.show()


# ── Задача 1: три системы 3×3 с одной правой частью ─────────
b = np.array([6, 25, -11], dtype=float)

A1 = np.array([
    [ 10, -1,  2],
    [ -1, 11, -1],
    [  2, -1, 10],
], dtype=float)

A2 = np.array([
    [ 5, -1,  2],
    [-1,  6, -1],
    [ 2, -1,  5],
], dtype=float)

A3 = np.array([
    [ 3, -1,  2],
    [-1,  4, -1],
    [ 2, -1,  3],
], dtype=float)

matrices = [A1, A2, A3]
names = ["A1", "A2", "A3"]

# ── Пункт 1: проверка строгого диагонального преобладания ───
print("=" * 70)
print("ПУНКТ 1. Проверка строгого диагонального преобладания")
print("=" * 70)
print(f"{'Матрица':<10}{'Строка':<8}{'|a_ii|':<10}{'Σ ост.':<10}{'Доминирует?'}")
for name, A in zip(names, matrices):
    for i in range(len(A)):
        diag = abs(A[i, i])
        off = np.sum(np.abs(A[i])) - diag
        dom = "ДА" if diag > off else "НЕТ"
        print(f"{name:<10}{i+1:<8}{diag:<10.1f}{off:<10.1f}{dom}")
    print()

# ── Пункт 2: запуск Якоби на каждой системе ────────────────
print("=" * 70)
print("ПУНКТ 2. Запуск метода Якоби (eps = 1e-10)")
print("=" * 70)

eps = 1e-10
journals = []
results = []

for name, A in zip(names, matrices):
    x, journal, status = jacobi(A, b, eps=eps, max_iter=10000)
    journals.append(journal)
    results.append((name, x, journal, status))
    print(f"{name}: итераций = {len(journal):5d}, статус = {status}, "
          f"невязка = {np.linalg.norm(A @ x - b):.3e}")

# ── Пункт 3: график невязок для трёх систем ────────────────
plot_residuals_together(journals, names)

# ── Пункт 4: оценка ρ(B_J) и влияние доминирования ─────────
print()
print("=" * 70)
print("ПУНКТ 4. Спектральный радиус ρ(B_J), B_J = I - D^{-1} A")
print("=" * 70)

rhos = []
for name, A in zip(names, matrices):
    D = np.diag(np.diag(A))
    D_inv = np.linalg.inv(D)
    B_J = np.eye(len(A)) - D_inv @ A
    eigvals = np.linalg.eigvals(B_J)
    rho = np.max(np.abs(eigvals))
    rhos.append(rho)
    print(f"{name}: ρ(B_J) = {rho:.6f}, |λ|_max = {rho:.6f}, "
          f"спектр = {np.round(eigvals, 4)}")

# ── Пункт 5: сравнение с теоретической оценкой ─────────────
print()
print("=" * 70)
print("ПУНКТ 5. Теоретическая оценка k ≈ log(eps) / log(ρ)")
print("=" * 70)

print(f"{'Матрица':<10}{'ρ(B_J)':<12}{'k факт':<10}{'k теор':<10}")
for name, journal, rho in zip(names, journals, rhos):
    if rho > 0 and rho < 1:
        k_theor = np.log(eps) / np.log(rho)
    else:
        k_theor = float('inf')
    print(f"{name:<10}{rho:<12.6f}{len(journal):<10}{k_theor:<10.2f}")

# ── Вывод о связи ρ и скорости сходимости ──────────────────
print()
print("=" * 70)
print("ВЫВОД")
print("=" * 70)
print("Чем сильнее диагональное преобладание, тем меньше ρ(B_J) и тем")
print("быстрее сходится метод Якоби. Для A1 доминирование строгое и")
print("наибольшее — ρ минимален, итераций меньше всего. Для A3")
print("доминирование слабое (строка 1: |3| < 3 — нестрогое), ρ близок")
print("к 1, сходимость самая медленная. Теоретическая оценка")
print("k ≈ log(eps)/log(ρ) по порядку величины согласуется с фактическим")
print("числом итераций и подтверждает: скорость ∝ −log ρ.")