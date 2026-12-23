import numpy as np

def bilet5():
    def jacobi (A, b, x0=None, eps=1e-10, max_iter=1000, verbose=False):
        """ Метод Якоби для решения Ax = b 
        Возвращает: (x, journal, status)"""

        A = np.asarray(A, dtype=float)
        b = np.asarray(b, dtype=float)
        n = len(b)

        if x0 is None:
            x = np.zeros(n)
        else: 
            x = np.array(x0, dtype = float)

        diag = np.diag(A)
        if np.any(np.abs(diag) < 1e-15):
            raise ValueError("На диагонали есть нули - метод Якоби неприменим")

        journal = []
        prev_residual = None

        for k in range (1, max_iter +1):
            # - Итерация Якоби
            x_new = (b - A @ x + diag * x) / diag

            #- контрольные величины
            step = np.linalg.norm(x_new - x)
            residual = np.linalg.norm( A @ x_new - b)
            journal.append({
                "iter": k,
                "residual": residual,
                "step": step,
            })

            if verbose:
                print(f"iter {k:3d}: x = {x_new}, residual = {residual:.3e}, step = {step:.3e}")

            # - Проверка расходимости
            if prev_residual is not None and residual > 1e6 * prev_residual:
                return x_new, journal, "diverged"
            prev_residual = residual

            # - Условия остановки 
            if step < eps or residual < eps:
                return x_new, journal, "ok"
            x = x_new
        return x, journal, "max_iter"
    
    A = np.array([[4,-1,1], [-1,4,-1], [1, -1, 4]], dtype=float)
    b = np.array([7.0,1.0,3.0], dtype = float)

    #1
    x0 = np.array([0.0, 0.0, 0.0])

    #2
    print ("2. Выполнение 2 итераций метода Якоби:")
    x, journal, status = jacobi(A, b, x0=x0, max_iter=2, verbose = True)
    print(f"Приближение после 2-й итерации: {x}")

    #3
    print("\n3. Проверка диагонального преобладания:")
    for i in range (len(A)):
        diag = np.abs(A[i][i])
        off = np.sum(np.abs(A[i])) - diag
        print (f"Строка {i+1}: {'OK' if diag > off else 'ПЛОХО'}")

    #4
    x_exact = np.linalg.solve(A, b)
    residual_norm = np.linalg.norm(A @ x - b)
    residual_vec = b - A @ x
    error_norm = np.linalg.norm(x - x_exact)
    print(f"\n4. Невязка и сравнение с точным решением:\nТочное решение (NumPy): {x_exact} \nВектор невязки (b - Ax): {residual_vec} \nНорма невязки ||Ax -b||: {residual_norm}\nОшибка ||x^(2) - x*||: {error_norm}")
bilet5()
