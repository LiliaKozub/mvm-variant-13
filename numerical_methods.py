"""Чисельні методи. Історія містить нові наближення, без початкових точок."""
import math


def f(x):
    return x**3 - x - 2


def df(x):
    return 3*x*x - 1


def bisection(f, a, b, eps=1e-4, max_iter=1000):
    if not a < b or eps <= 0:
        raise ValueError('Некоректний проміжок або точність')
    if f(a) == 0: return a, []
    if f(b) == 0: return b, []
    if f(a)*f(b) > 0:
        raise ValueError('Функція має змінювати знак на кінцях проміжку')
    history = []
    for _ in range(max_iter):
        c = (a+b)/2
        history.append((a,b,c))
        if f(c) == 0 or (b-a)/2 <= eps:
            return c, history
        if f(a)*f(c) < 0: b = c
        else: a = c
    raise RuntimeError('Не досягнуто точності')


def newton(f, df, x, eps=1e-4, max_iter=1000):
    if eps <= 0: raise ValueError('Точність має бути додатною')
    history = []
    for _ in range(max_iter):
        if f(x) == 0: return x, history
        if abs(df(x)) < 1e-14: raise ValueError('Похідна близька до нуля')
        z = x - f(x)/df(x)
        if not math.isfinite(z): raise RuntimeError('Нечислове наближення')
        history.append((x,z))
        if abs(z-x) <= eps: return z, history
        x = z
    raise RuntimeError('Не досягнуто критерію зупинки')


def secant(f, x0, x1, eps=1e-4, max_iter=1000):
    if eps <= 0: raise ValueError('Точність має бути додатною')
    history = []
    if f(x0) == 0: return x0, history
    for _ in range(max_iter):
        if f(x1) == 0: return x1, history
        d = f(x1)-f(x0)
        if abs(d) < 1e-14: raise ValueError('Знаменник близький до нуля')
        z = x1-f(x1)*(x1-x0)/d
        if not math.isfinite(z): raise RuntimeError('Нечислове наближення')
        history.append((x0,x1,z))
        if abs(z-x1) <= eps: return z, history
        x0,x1 = x1,z
    raise RuntimeError('Не досягнуто критерію зупинки')


def solve_all(eps=1e-4):
    return {'Бісекція': bisection(f,1,2,eps),
            'Ньютон': newton(f,df,2,eps),
            'Січні': secant(f,1,2,eps)}

if __name__ == '__main__':
    for name,(root,h) in solve_all().items():
        print(f'{name}: x = {root:.12f}; ітерацій = {len(h)}; нев’язка = {abs(f(root)):.8e}')
