# Задача №1. Система 4×4 с выбором ведущего элемента

import numpy as np

def print_augmented(A, b, title=""):
    """Печатает расширенную матрицу [A | b]."""
    if title:
        print(f"\n{title}")
    n = len(A)
    for i in range(n):
        row = " ".join(f"{A[i][j]:9.4f}" for j in range(n))
        print(f"[ {row} | {b[i]:9.4f} ]")

def gauss_solve_no_pivot(A, b, verbose=True, eps=1e-12):
    """
    Решает СЛАУ Ax = b методом Гаусса без выбора ведущего элемента.
    Возвращает вектор решения x.
    """
    A = [row[:] for row in A]
    b = b[:]
    n = len(A)
    if verbose:
        print_augmented(A, b, "Исходная расширенная матрица [A | b] (без выбора ведущего)")

    # ── Прямой ход ──────────────────────────────────────────
    for k in range(n):
        if abs(A[k][k]) < eps:
            raise ValueError("Матрица вырождена (нулевой ведущий элемент)")

        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]
            if abs(factor) < eps:
                continue
            for j in range(k, n):
                A[i][j] -= factor * A[k][j]
            b[i] -= factor * b[k]
            
            if verbose:
                print(f"\nШаг {k+1}: R{i+1} = R{i+1} − ({factor:.4f}) · R{k+1}")
                print_augmented(A, b)

    # ── Обратный ход ────────────────────────────────────────
    x = [0.0] * n
    if verbose:
        print("\nОбратная подстановка:")
    for i in range(n - 1, -1, -1):
        s = sum(A[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (b[i] - s) / A[i][i]
        if verbose:
            print(f"x{i+1} = ({b[i]:.4f} − {s:.4f}) / {A[i][i]:.4f} = {x[i]:.4f}")
            
    return x

def gauss_solve(A, b, verbose=True, eps=1e-12):
    """
    Решает СЛАУ Ax = b методом Гаусса с частичным выбором ведущего элемента.
    Возвращает вектор решения x и количество перестановок строк.
    """
    A = [row[:] for row in A]
    b = b[:]
    n = len(A)
    swaps = 0
    
    if verbose:
        print_augmented(A, b, "Исходная расширенная матрица [A | b] (с выбором ведущего)")

    # ── Прямой ход ──────────────────────────────────────────
    for k in range(n):
        pivot = max(range(k, n), key=lambda i: abs(A[i][k]))
        if abs(A[pivot][k]) < eps:
            raise ValueError("Матрица вырождена или близка к вырожденной")

        if pivot != k:
            A[k], A[pivot] = A[pivot], A[k]
            b[k], b[pivot] = b[pivot], b[k]
            swaps += 1
            if verbose:
                print(f"\nШаг {k+1}: меняем строки {k+1} и {pivot+1}")
                print_augmented(A, b)

        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]
            if abs(factor) < eps:
                continue
            for j in range(k, n):
                A[i][j] -= factor * A[k][j]
            b[i] -= factor * b[k]
            
            if verbose:
                print(f"\nШаг {k+1}: R{i+1} = R{i+1} − ({factor:.4f}) · R{k+1}")
                print_augmented(A, b)

    # ── Обратный ход ────────────────────────────────────────
    x = [0.0] * n
    if verbose:
        print("\nОбратная подстановка:")
    for i in range(n - 1, -1, -1):
        s = sum(A[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (b[i] - s) / A[i][i]
        if verbose:
            print(f"x{i+1} = ({b[i]:.4f} − {s:.4f}) / {A[i][i]:.4f} = {x[i]:.4f}")
            
    return x, swaps

# ── Исходные данные ────────────────────────────────────────
A = [
    [1, 2, 3, 4],
    [2, 3, 4, 1],
    [3, 4, 1, 2],
    [4, 1, 2, 3]
]
b = [30, 25, 24, 27]

# ── 1. Расширенная матрица ─────────────────────────────────
print_augmented(A, b, "1. Расширенная матрица [A | b]:")

# ── 2. Проверка невырожденности ────────────────────────────
A_np = np.array(A, dtype=float)
b_np = np.array(b, dtype=float)
det_A = np.linalg.det(A_np)
rank_A = np.linalg.matrix_rank(A_np)
cond_A = np.linalg.cond(A_np)

print(f"\n2. Проверка матрицы:")
print(f"   det(A)  = {det_A:.4f}")
print(f"   rank(A) = {rank_A}")
print(f"   cond(A) = {cond_A:.4f}")

# ── 3. Метод Гаусса без выбора ведущего ────────────────────
print("\n" + "="*50)
print("3. Метод Гаусса БЕЗ выбора ведущего элемента:")
x_no_pivot = gauss_solve_no_pivot(A, b, verbose=True)
print("\nРешение (без выбора):", [round(v, 6) for v in x_no_pivot])

# ── 4. Метод Гаусса с выбором ведущего ─────────────────────
print("\n" + "="*50)
print("4. Метод Гаусса С выбором ведущего элемента:")
x_pivot, swaps = gauss_solve(A, b, verbose=True)
print("\nРешение (с выбором):", [round(v, 6) for v in x_pivot])
print(f"Количество перестановок строк: {swaps}")

# ── 5. Проверка через NumPy и сравнение ────────────────────
x_np = np.linalg.solve(A_np, b_np)
print("\n" + "="*50)
print("5. Сравнение результатов:")
print(f"NumPy solve: {x_np}")
print(f"Совпадает (без выбора): {np.allclose(x_no_pivot, x_np)}")
print(f"Совпадает (с выбором):  {np.allclose(x_pivot, x_np)}")
print(f"Оба варианта совпадают: {np.allclose(x_no_pivot, x_pivot)}")

# ── 6. Проверка подстановкой ───────────────────────────────
print("\n" + "="*50)
print("6. Проверка решения (подстановка в уравнения):")
for i in range(len(b)):
    calc = sum(A[i][j] * x_pivot[j] for j in range(len(b)))
    print(f"Уравнение {i+1}: {calc:.6f} == {b[i]} -> {np.isclose(calc, b[i])}")

# ── Вывод о влиянии pivoting ───────────────────────────────
print("\n" + "="*50)
print("Вывод о pivoting:")
if swaps == 0:
    print("Перестановок не потребовалось. Матрица хорошо обусловлена.")
else:
    print(f"Было сделано {swaps} перестановок. Pivoting повышает численную устойчивость,")
    print("минимизируя ошибки округления при делении на малые ведущие элементы.")