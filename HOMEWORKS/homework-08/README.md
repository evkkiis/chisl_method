# Домашнее задание 9.12.2026.
*Метод Гауса*

---
## Задание №1
```
import numpy as np

# def print_augmented(A, b, title=""):
#     """Печатает расширенную матрицу [A | b]."""
#     if title:
#         print(f"\n{title}")
#     n = len(A)
#     for i in range(n):
#         row = " ".join(f"{A[i][j]:9.4f}" for j in range(n))
#         print(f"[ {row} | {b[i]:9.4f} ]")

# def gauss_solve_no_pivot(A, b, verbose=True, eps=1e-12):
#     """
#     Решает СЛАУ Ax = b методом Гаусса без выбора ведущего элемента.
#     Возвращает вектор решения x.
#     """
#     A = [row[:] for row in A]
#     b = b[:]
#     n = len(A)
#     if verbose:
#         print_augmented(A, b, "Исходная расширенная матрица [A | b] (без выбора ведущего)")

#     # ── Прямой ход ──────────────────────────────────────────
#     for k in range(n):
#         if abs(A[k][k]) < eps:
#             raise ValueError("Матрица вырождена (нулевой ведущий элемент)")

#         for i in range(k + 1, n):
#             factor = A[i][k] / A[k][k]
#             if abs(factor) < eps:
#                 continue
#             for j in range(k, n):
#                 A[i][j] -= factor * A[k][j]
#             b[i] -= factor * b[k]
            
#             if verbose:
#                 print(f"\nШаг {k+1}: R{i+1} = R{i+1} − ({factor:.4f}) · R{k+1}")
#                 print_augmented(A, b)

#     # ── Обратный ход ────────────────────────────────────────
#     x = [0.0] * n
#     if verbose:
#         print("\nОбратная подстановка:")
#     for i in range(n - 1, -1, -1):
#         s = sum(A[i][j] * x[j] for j in range(i + 1, n))
#         x[i] = (b[i] - s) / A[i][i]
#         if verbose:
#             print(f"x{i+1} = ({b[i]:.4f} − {s:.4f}) / {A[i][i]:.4f} = {x[i]:.4f}")
            
#     return x

# def gauss_solve(A, b, verbose=True, eps=1e-12):
#     """
#     Решает СЛАУ Ax = b методом Гаусса с частичным выбором ведущего элемента.
#     Возвращает вектор решения x и количество перестановок строк.
#     """
#     A = [row[:] for row in A]
#     b = b[:]
#     n = len(A)
#     swaps = 0
    
#     if verbose:
#         print_augmented(A, b, "Исходная расширенная матрица [A | b] (с выбором ведущего)")

#     # ── Прямой ход ──────────────────────────────────────────
#     for k in range(n):
#         pivot = max(range(k, n), key=lambda i: abs(A[i][k]))
#         if abs(A[pivot][k]) < eps:
#             raise ValueError("Матрица вырождена или близка к вырожденной")

#         if pivot != k:
#             A[k], A[pivot] = A[pivot], A[k]
#             b[k], b[pivot] = b[pivot], b[k]
#             swaps += 1
#             if verbose:
#                 print(f"\nШаг {k+1}: меняем строки {k+1} и {pivot+1}")
#                 print_augmented(A, b)

#         for i in range(k + 1, n):
#             factor = A[i][k] / A[k][k]
#             if abs(factor) < eps:
#                 continue
#             for j in range(k, n):
#                 A[i][j] -= factor * A[k][j]
#             b[i] -= factor * b[k]
            
#             if verbose:
#                 print(f"\nШаг {k+1}: R{i+1} = R{i+1} − ({factor:.4f}) · R{k+1}")
#                 print_augmented(A, b)

#     # ── Обратный ход ────────────────────────────────────────
#     x = [0.0] * n
#     if verbose:
#         print("\nОбратная подстановка:")
#     for i in range(n - 1, -1, -1):
#         s = sum(A[i][j] * x[j] for j in range(i + 1, n))
#         x[i] = (b[i] - s) / A[i][i]
#         if verbose:
#             print(f"x{i+1} = ({b[i]:.4f} − {s:.4f}) / {A[i][i]:.4f} = {x[i]:.4f}")
            
#     return x, swaps

# # ── Исходные данные ────────────────────────────────────────
# A = [
#     [1, 2, 3, 4],
#     [2, 3, 4, 1],
#     [3, 4, 1, 2],
#     [4, 1, 2, 3]
# ]
# b = [30, 25, 24, 27]

# # ── 1. Расширенная матрица ─────────────────────────────────
# print_augmented(A, b, "1. Расширенная матрица [A | b]:")

# # ── 2. Проверка невырожденности ────────────────────────────
# A_np = np.array(A, dtype=float)
# b_np = np.array(b, dtype=float)
# det_A = np.linalg.det(A_np)
# rank_A = np.linalg.matrix_rank(A_np)
# cond_A = np.linalg.cond(A_np)

# print(f"\n2. Проверка матрицы:")
# print(f"   det(A)  = {det_A:.4f}")
# print(f"   rank(A) = {rank_A}")
# print(f"   cond(A) = {cond_A:.4f}")

# # ── 3. Метод Гаусса без выбора ведущего ────────────────────
# print("\n" + "="*50)
# print("3. Метод Гаусса БЕЗ выбора ведущего элемента:")
# x_no_pivot = gauss_solve_no_pivot(A, b, verbose=True)
# print("\nРешение (без выбора):", [round(v, 6) for v in x_no_pivot])

# # ── 4. Метод Гаусса с выбором ведущего ─────────────────────
# print("\n" + "="*50)
# print("4. Метод Гаусса С выбором ведущего элемента:")
# x_pivot, swaps = gauss_solve(A, b, verbose=True)
# print("\nРешение (с выбором):", [round(v, 6) for v in x_pivot])
# print(f"Количество перестановок строк: {swaps}")

# # ── 5. Проверка через NumPy и сравнение ────────────────────
# x_np = np.linalg.solve(A_np, b_np)
# print("\n" + "="*50)
# print("5. Сравнение результатов:")
# print(f"NumPy solve: {x_np}")
# print(f"Совпадает (без выбора): {np.allclose(x_no_pivot, x_np)}")
# print(f"Совпадает (с выбором):  {np.allclose(x_pivot, x_np)}")
# print(f"Оба варианта совпадают: {np.allclose(x_no_pivot, x_pivot)}")

# # ── 6. Проверка подстановкой ───────────────────────────────
# print("\n" + "="*50)
# print("6. Проверка решения (подстановка в уравнения):")
# for i in range(len(b)):
#     calc = sum(A[i][j] * x_pivot[j] for j in range(len(b)))
#     print(f"Уравнение {i+1}: {calc:.6f} == {b[i]} -> {np.isclose(calc, b[i])}")

# # ── Вывод о влиянии pivoting ───────────────────────────────
# print("\n" + "="*50)
# print("Вывод о pivoting:")
# if swaps == 0:
#     print("Перестановок не потребовалось. Матрица хорошо обусловлена.")
# else:
#     print(f"Было сделано {swaps} перестановок. Pivoting повышает численную устойчивость,")
#     print("минимизируя ошибки округления при делении на малые ведущие элементы.")

```
---
## Задание №2
```
#-----------------------------------
# Задание №2. Вырожденная и почти вырожденная матрица
#----------------------------------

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
    Решает СЛАУ Ax = b методом Гаусса БЕЗ выбора ведущего элемента.
    Возвращает вектор решения x.
    """
    A = [row[:] for row in A] # копия, чтобы не портить исходную матрицу
    b = b[:]
    n = len(A)
    if verbose:
        print_augmented(A, b, "Исходная расширенная матрица [A | b] (без выбора ведущего)")

    # ── Прямой ход ──────────────────────────────────────────
    for k in range(n):
        if abs(A[k][k]) < eps:
            raise ValueError("Матрица вырождена (нулевой ведущий элемент)")
        
        # Исключаем элементы под диагональю в столбце k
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
    A = [row[:] for row in A] # копия, чтобы не портить исходную матрицу
    b = b[:]
    n = len(A)
    swaps = 0 # Счетчик перестановок строк
    
    if verbose:
        print_augmented(A, b, "Исходная расширенная матрица [A | b] (с выбором ведущего)")

    # ── Прямой ход ──────────────────────────────────────────
    for k in range(n):
        # 1. Выбор ведущего элемента: ищем максимум по модулю в столбце k
        pivot = max(range(k, n), key=lambda i: abs(A[i][k]))
        if abs(A[pivot][k]) < eps:
            raise ValueError("Матрица вырождена или близка к вырожденной")
            
        # 2. При необходимости меняем строки
        if pivot != k:
            A[k], A[pivot] = A[pivot], A[k]
            b[k], b[pivot] = b[pivot], b[k]
            swaps += 1
            if verbose:
                print(f"\nШаг {k+1}: меняем строки {k+1} и {pivot+1}")
                print_augmented(A, b)
                
        # 3. Исключаем элементы под диагональю в столбце k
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

# ── Случай A ───────────────────────────────────────────────
print("\n--- СЛУЧАЙ A ---")
A = [[1, 2], [2, 4]]
b = [3, 6]

print_augmented(A, b, "Расширенная матрица [A | b]:")
print(f"det(A) = {np.linalg.det(A):.6f}")
print(f"rank(A) = {np.linalg.matrix_rank(A)}")
print(f"rank([A | b]) = {np.linalg.matrix_rank(np.column_stack((A, b)))}")
print(f"cond(A) = {np.linalg.cond(A):.6f}")

try:
    x = gauss_solve_no_pivot(A, b)
    print("\nРешение (без выбора):", [round(v, 6) for v in x])
except ValueError as e:
    print("\nОшибка (без выбора):", e)

try:
    x_pivot, swaps = gauss_solve(A, b)
    print("\nРешение (с выбором):", [round(v, 6) for v in x_pivot])
    print("Количество перестановок:", swaps)
except ValueError as e:
    print("\nОшибка (с выбором):", e)

print("\nВЫВОД ПО СЛУЧАЮ A:")
print("det(A) = 0, rank(A) = 1, rank([A|b]) = 1, cond(A) = inf.")
print("По теореме Кронекера-Капелли: rank(A) = rank([A|b]) < n, следовательно, система совместна, но имеет бесконечно много решений.")
print("gauss_solve: выбрасывается исключение (деление на ноль / нулевой ведущий элемент).")


# ── Случай B ───────────────────────────────────────────────
print("\n--- СЛУЧАЙ B ---")
A = [[1, 2], [2, 4]]
b = [3, 7]

print_augmented(A, b, "Расширенная матрица [A | b]:")
print(f"det(A) = {np.linalg.det(A):.6f}")
print(f"rank(A) = {np.linalg.matrix_rank(A)}")
print(f"rank([A | b]) = {np.linalg.matrix_rank(np.column_stack((A, b)))}")
print(f"cond(A) = {np.linalg.cond(A):.6f}")

try:
    x = gauss_solve_no_pivot(A, b)
    print("\nРешение (без выбора):", [round(v, 6) for v in x])
except ValueError as e:
    print("\nОшибка (без выбора):", e)

try:
    x_pivot, swaps = gauss_solve(A, b)
    print("\nРешение (с выбором):", [round(v, 6) for v in x_pivot])
    print("Количество перестановок:", swaps)
except ValueError as e:
    print("\nОшибка (с выбором):", e)

print("\nВЫВОД ПО СЛУЧАЮ B:")
print("det(A) = 0, rank(A) = 1, rank([A|b]) = 2, cond(A) = inf.")
print("По теореме Кронекера-Капелли: rank(A) != rank([A|b]), следовательно, система несовместна (нет решений).")
print("gauss_solve: выбрасывается исключение (деление на ноль / нулевой ведущий элемент).")


# ── Случай C ───────────────────────────────────────────────
print("\n--- СЛУЧАЙ C ---")
A = [[1, 1], [1, 1.000001]]
b = [2, 2.000001]

print_augmented(A, b, "Расширенная матрица [A | b]:")
print(f"det(A) = {np.linalg.det(A):.6f}")
print(f"rank(A) = {np.linalg.matrix_rank(A)}")
print(f"rank([A | b]) = {np.linalg.matrix_rank(np.column_stack((A, b)))}")
print(f"cond(A) = {np.linalg.cond(A):.6f}")

try:
    x = gauss_solve_no_pivot(A, b)
    print("\nРешение (без выбора):", [round(v, 6) for v in x])
except ValueError as e:
    print("\nОшибка (без выбора):", e)

try:
    x_pivot, swaps = gauss_solve(A, b)
    print("\nРешение (с выбором):", [round(v, 6) for v in x_pivot])
    print("Количество перестановок:", swaps)
except ValueError as e:
    print("\nОшибка (с выбором):", e)

print("\nВЫВОД ПО СЛУЧАЮ C:")
print("det(A) = 0.000001 (не ноль), rank(A) = 2, rank([A|b]) = 2, cond(A) ~ 4e6.")
print("По теореме Кронекера-Капелли: rank(A) = rank([A|b]) = n, следовательно, система имеет единственное решение.")
print("Матрица почти вырождена (cond(A) велико), поэтому gauss_solve может дать неточный результат из-за погрешностей округления.")

# ── Пункт 4: Решение вручную и через gauss_solve (Случай C) ──
print("\n--- ПУНКТ 4: Сравнение с точным ответом (Случай C) ---")
x_exact = [1.0, 1.0]
print("Точный ответ (вручную): x1 = 1, x2 = 1")
try:
    x_pivot, _ = gauss_solve(A, b, verbose=False, eps=1e-12)
    print("Решение gauss_solve:", [round(v, 6) for v in x_pivot])
    err = abs(x_pivot[0] - x_exact[0]) + abs(x_pivot[1] - x_exact[1])
    print(f"Абсолютная ошибка: {err:.6e}")
    print("ВЫВОД: gauss_solve с eps=1e-12 находит решение, ошибка пренебрежимо мала.")
except ValueError as e:
    print("Ошибка:", e)

# ── Пункт 5: Изменение правой части (Случай C) ─────────────
print("\n--- ПУНКТ 5: Изменение правой части b = (2, 2.000002) ---")
b_new = [2, 2.000002]
try:
    x_new, _ = gauss_solve(A, b_new, verbose=False, eps=1e-12)
    print("Новое решение:", [round(v, 6) for v in x_new])
    diff = abs(x_new[0] - x_pivot[0]) + abs(x_new[1] - x_pivot[1])
    print(f"Изменение решения (норма разности): {diff:.6f}")
    print(f"cond(A) = {np.linalg.cond(A):.6f}")
    print("ВЫВОД: малое изменение правой части (на 1e-6) привело к изменению решения на ~1.0.")
    print("Это объясняется большим числом обусловленности cond(A) ≈ 4e6: система плохо обусловлена,")
    print("малые возмущения входа вызывают большие возмущения выхода.")

    print("\n--- ПУНКТ 6: Разница между det(A)=0 и det(A)≈0 ---")
    print("det(A) = 0 означает точную вырожденность матрицы: система либо несовместна, либо имеет бесконечно много решений (Случаи A и B).")
    print("det(A) ≈ 0 означает, что матрица формально обратима, но плохо обусловлена (Случай C).")
    print("В этом случае решение существует и единственно, но численные методы крайне чувствительны к ошибкам округления,")
    print("и результат может сильно отличаться от точного при малейших возмущениях входных данных.")
except ValueError as e:
    print("Ошибка:", e)
```
---
# Вывод кода для задания №1.
---
![](screens/result1.png)
![](screens/result2.png)
![](screens/result3.png)
![](screens/result4.png)

---
# Вывод кода для задания №2.
![](screens/resulta.png)
![](screens/resultb.png)
![](screens/resultc.png)
![](screens/resultd.png)

