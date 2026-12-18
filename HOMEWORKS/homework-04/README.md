# Домашнее задание 19.11.2026.
*Домашнее задание: NumPy — массивы, формы, типы, операции*

---
# БЛОК 1. ndarray, shape, dtype (Задачи 1–4)
## Задание №1
```
import numpy as np

print("=" * 60)
print("БЛОК 1. ndarray, shape, dtype (Задачи 1–4)")
print("=" * 60)

# ---------- Задача 1 ----------
print("\n--- Задача 1: Инвентаризация массива ---")
arr = np.arange(60).reshape(3, 4, 5)
print(f"shape:         {arr.shape}")
print(f"ndim:          {arr.ndim}")
print(f"size:          {arr.size}")
print(f"dtype:         {arr.dtype}")
print(f"strides:       {arr.strides}")
print(f"C_CONTIGUOUS:  {arr.flags['C_CONTIGUOUS']}")
print(
    "Пояснение: strides — смещение в байтах при переходе на +1 по каждой оси. "
    "Для int64 (8 байт) по последней оси шаг 8, по средней 5*8=40, по первой 4*5*8=160. "
    "size = 3*4*5 = 60 — общее число элементов."
)

```
---
## Задание №2
```
print("\n--- Задача 2: int vs float — тихая ловушка ---")
a = np.array([1, 2, 3, 4])
print(f"a / 2      = {a / 2}      dtype={(a / 2).dtype}")
print(f"a // 2     = {a // 2}     dtype={(a // 2).dtype}")
print(f"a / 2.0    = {a / 2.0}    dtype={(a / 2.0).dtype}")
print(f"a.dtype    = {a.dtype}")

b = np.array([1, 2, 3], dtype=np.int8)
# Подавляем warning о переполнении, чтобы код не падал при seterr(over='raise')
with np.errstate(over="ignore"):
    b_plus = b + np.int8(127)
print(f"b + 127 = {b_plus}  dtype={b_plus.dtype}")
print(
    "Пояснение: `a / 2` создаёт новый float-массив, a не меняется (dtype int64). "
    "`b + 127` переполняет int8: 1+127=128 → -128, 2+127=129 → -127, 3+127=130 → -126. "
    "NumPy по умолчанию не падает — это C-семантика целочисленного переполнения."
)

```
---
## Задание №2
```
print("\n--- Задача 2: int vs float — тихая ловушка ---")
a = np.array([1, 2, 3, 4])
print(f"a / 2      = {a / 2}      dtype={(a / 2).dtype}")
print(f"a // 2     = {a // 2}     dtype={(a // 2).dtype}")
print(f"a / 2.0    = {a / 2.0}    dtype={(a / 2.0).dtype}")
print(f"a.dtype    = {a.dtype}")

b = np.array([1, 2, 3], dtype=np.int8)
# Подавляем warning о переполнении, чтобы код не падал при seterr(over='raise')
with np.errstate(over="ignore"):
    b_plus = b + np.int8(127)
print(f"b + 127 = {b_plus}  dtype={b_plus.dtype}")
print(
    "Пояснение: `a / 2` создаёт новый float-массив, a не меняется (dtype int64). "
    "`b + 127` переполняет int8: 1+127=128 → -128, 2+127=129 → -127, 3+127=130 → -126. "
    "NumPy по умолчанию не падает — это C-семантика целочисленного переполнения."
)
```
---
## Задание №3
```
print("\n--- Задача 3: float32 vs float64 — реальная точность ---")
err_32 = float(np.float32(0.1)) - 0.1
err_64 = float(np.float64(0.1)) - 0.1
print(f"Ошибка float32: {err_32!r}  |  {err_32:.20e}")
print(f"Ошибка float64: {err_64!r}  |  {err_64:.20e}")

if err_64 != 0:
    ratio = abs(err_32) / abs(err_64)
    print(f"Ошибка float32 больше в {ratio:.2e} раз")
else:
    print("Ошибка float64 = 0, отношение не определено")

print(
    "Пояснение: float32 (~7 значащих цифр) допустим в графике/ML-инференсе, "
    "но недопустим в финансовых расчётах и численных методах с накоплением ошибки."
)
```
---
## Задание №4
```
print("\n--- Задача 4: Явный dtype при создании ---")
z64 = np.zeros((2, 3), dtype=np.float64)
z32 = np.zeros((2, 3), dtype=np.float32)
o16 = np.ones((2, 3), dtype=np.int16)
f7  = np.full((2, 3), 7, dtype=np.uint8)

for name, arr_ in [("float64", z64), ("float32", z32), ("int16", o16), ("uint8", f7)]:
    print(f"{name:8s}: dtype={arr_.dtype}, nbytes={arr_.nbytes}")

n = 1000 * 1000
savings_mb = (n * 8 - n * 4) / (1024 ** 2)
print(f"Экономия памяти float32 vs float64 на (1000,1000): {savings_mb:.2f} МБ (50%)")

print("\n" + "=" * 60)
print("БЛОК 2. reshape, ravel, flatten, .T, newaxis (Задачи 5–8)")
print("=" * 60)
```
---
# БЛОК 2. reshape, ravel, flatten, .T, newaxis (Задачи 5–8)
## Задание №5
```
print("\n--- Задача 5: Цепочка reshape ---")
a5 = np.arange(24)
for s in [(4, 6), (2, 3, 4), (2, 2, 6), (24,)]:
    a5 = a5.reshape(s)
    ok = np.array_equal(np.arange(24), a5.ravel())
    print(f"shape: {str(a5.shape):12s} данные целы: {ok}")
print(
    "Пояснение: reshape возвращает view, если массив C-contiguous — "
    "копия нужна только при несогласованном порядке памяти (например, после .T)."
)
```
---
## Задание №6
```
print("\n--- Задача 6: flatten vs ravel ---")
M6 = np.arange(12).reshape(3, 4)
f6 = M6.flatten()   # всегда копия
r6 = M6.ravel()     # view, если возможно
print(f"f.base is None:      {f6.base is None}")
print(f"r.base is not None:  {r6.base is not None}")

f6[0] = 999
r6[1] = 888
print("M6 после изменений (изменился только через ravel-view):")
print(M6)
print("Пояснение: flatten() → копия; ravel() → view, если данные contiguous.")
```
---
## Задание №7
```
print("\n--- Задача 7: newaxis, squeeze, транспонирование ---")
v = np.arange(5)
print(f"v[:, None].shape:            {v[:, None].shape}")
print(f"v[None, :].shape:            {v[None, :].shape}")
print(f"np.squeeze(v[:, None]).shape:{np.squeeze(v[:, None]).shape}")
A7 = np.arange(6).reshape(2, 3)
print(f"A7.T.shape:                  {A7.T.shape}")
S = v[:, None] + v[None, :]
print(f"v[:, None] + v[None, :].shape: {S.shape}")
print("Матрица (таблица СЛОЖЕНИЯ, не умножения):")
print(S)
print("Пояснение: newaxis добавляет ось, squeeze удаляет ось длины 1, .T меняет оси местами.")
```
---
## Задание №8
```
print("\n--- Задача 8: Транспонирование без копии ---")
A8 = np.arange(6).reshape(2, 3)
B8 = A8.T
print(f"B8.base is A8:       {B8.base is A8}")
print(f"B8.base is not None: {B8.base is not None}")
B8[0, 1] = 999
print("A8 после изменения B8:")
print(A8)
print("Пояснение: .T — view, меняются strides, изменения в B8 отражаются в A8.")

print("\n" + "=" * 60)
print("БЛОК 3. Операции, агрегации, axis (Задачи 9–11)")
print("=" * 60)
```
---
# БЛОК 3. Операции, агрегации, axis (Задачи 9–11)
## Задание №9
```
print("\n--- Задача 9: Поэлементно vs матричное ---")
A9 = np.arange(6).reshape(2, 3)
B9 = np.arange(6).reshape(3, 2)

print(f"A9 @ B9 =\n{A9 @ B9}")

try:
    _ = A9 * B9
except ValueError as e:
    print(f"A9 * B9 → ValueError: {e}")

D = np.array([[1, 0], [0, 2]])
E = np.array([[3, 0], [0, 4]])
print(f"D*E =\n{D * E}")
print(f"D@E =\n{D @ E}")
print(f"D*E == D@E: {np.array_equal(D * E, D @ E)}")
print(
    "Пояснение: * — поэлементное (нужны broadcast-совместимые формы), "
    "@ — матричное произведение. Для диагональных матриц результаты совпадают."
)
```
---
## Задание №10
```
print("\n--- Задача 10: axis=0 vs axis=1 ---")
M10 = np.arange(12).reshape(3, 4)
print(f"M10 =\n{M10}\n")
print(f"M10.sum(axis=0)   = {M10.sum(axis=0)}   (свёрнуто по строкам → суммы по столбцам)")
print(f"M10.sum(axis=1)   = {M10.sum(axis=1)}   (свёрнуто по столбцам → суммы по строкам)")
print(f"M10.mean(axis=0)  = {M10.mean(axis=0)}")
print(f"M10.mean(axis=1)  = {M10.mean(axis=1)}")
print(f"M10.argmax(axis=0)= {M10.argmax(axis=0)}")
print(f"M10.argmax(axis=1)= {M10.argmax(axis=1)}")

small = np.array([[1, 2], [3, 4]])
print(f"\nsmall =\n{small}")
print(f"small.sum(axis=0) = {small.sum(axis=0)}  ← это [1+3, 2+4], т.е. по столбцам")
```
---
## Задание №11
```
print("\n--- Задача 11: keepdims и broadcasting ---")
X = np.random.default_rng(42).normal(size=(5, 3))
print(f"X.shape: {X.shape}")
print(f"X.mean(axis=0).shape:                 {X.mean(axis=0).shape}")
print(f"X.mean(axis=0, keepdims=True).shape:  {X.mean(axis=0, keepdims=True).shape}")
print(f"(X - X.mean(axis=0)).shape:                {(X - X.mean(axis=0)).shape}")
print(f"(X - X.mean(axis=0, keepdims=True)).shape: {(X - X.mean(axis=0, keepdims=True)).shape}")

X_norm = (X - X.mean(axis=1, keepdims=True)) / X.std(axis=1, keepdims=True)
print(f"Средние по строкам после нормировки (~0): {np.round(X_norm.mean(axis=1), 6)}")
print(f"Std по строкам после нормировки (~1):     {np.round(X_norm.std(axis=1),  6)}")
print("Пояснение: keepdims сохраняет ось длины 1 — это гарантирует корректный broadcast по нужной оси.")

print("\n" + "=" * 60)
print("БЛОК 4. Индексация, выборки, broadcasting (Задачи 12–14)")
print("=" * 60)
```
---
# БЛОК 4. Индексация, выборки, broadcasting (Задачи 12–14)
## Задание №12
```
print("\n--- Задача 12: Срез — view, не копия ---")
a12 = np.arange(10)
b12 = a12[2:5]
b12[0] = 999
print(f"a12 после изменения view-среза:  {a12}")

c12 = a12[2:5].copy()
c12[0] = -1
print(f"a12 после изменения копии:       {a12}")
print("Пояснение: базовый срез — view. Для независимости нужен .copy().")
```
---
## Задание №13
```
print("\n--- Задача 13: Булева маска и fancy indexing ---")
a13 = np.random.default_rng(0).normal(size=20)
print(f"a13[a13 > 0]:                 {a13[a13 > 0]}")
print(f"a13[(a13 > -1) & (a13 < 1)]:  {a13[(a13 > -1) & (a13 < 1)]}")
print(f"a13[[0, 5, 10, 15]]:          {a13[[0, 5, 10, 15]]}")
print(f"Выбросы a13[|a13| > 2]:       {a13[np.abs(a13) > 2]}")

a13_mod = a13.copy()
a13_mod[a13_mod < 0] = 0
print(f"После a13[a13 < 0] = 0:       {a13_mod}")
print("Пояснение: скобки в булевых масках обязательны из-за приоритета операторов (& ниже >).")
```
---
## Задание №14
```
print("\n--- Задача 14: Broadcasting в реальной задаче ---")
X14 = np.random.default_rng(1).normal(size=(100, 3))
mean14 = X14.mean(axis=0)
std14  = X14.std(axis=0)
X_norm14 = (X14 - mean14) / std14

print(f"Среднее после нормировки ≈ 0: {np.allclose(X_norm14.mean(axis=0), 0)}")
print(f"Std после нормировки ≈ 1:     {np.allclose(X_norm14.std(axis=0), 1)}")

D14 = np.sqrt(((X_norm14[:, np.newaxis, :] - X_norm14[np.newaxis, :, :]) ** 2).sum(axis=-1))
print(f"D14.shape: {D14.shape}")
print(f"Диагональ ≈ 0:      {np.allclose(np.diag(D14), 0)}")
print(f"Симметрична:        {np.allclose(D14, D14.T)}")
print("Пояснение: broadcasting векторизует попарные расстояния без циклов.")
```
---
# Вывод кода
---

![](screens/result1.png)
![](screens/result2.png)
![](screens/result3.png)
![](screens/result4.png)
![](screens/result5.png)
