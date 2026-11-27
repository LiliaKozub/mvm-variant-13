"""Завдання 3. Ортогональна проєкція та метод найменших квадратів."""
import numpy as np
import matplotlib.pyplot as plt


def calculate():
    x = np.array([1,2,3,4], dtype=float)
    y = np.array([2,3,5,6], dtype=float)
    A = np.column_stack((x,np.ones(len(x))))
    coefficients = np.linalg.lstsq(A,y,rcond=None)[0]
    P = A @ np.linalg.solve(A.T @ A,A.T)
    y_hat = A @ coefficients
    r = y-y_hat
    return x,y,A,coefficients,P,y_hat,r


def main():
    x,y,A,(a,b),P,y_hat,r = calculate()
    print(f'a = {a:.4f}, b = {b:.4f}')
    print('Проєкція:', y_hat)
    print('Вектор похибки:', r)
    print(f'Норма похибки: {np.linalg.norm(r):.10f}')
    print('Ортогональність:', np.allclose(A.T @ r,0))
    print('P² = P:', np.allclose(P @ P,P))
    print('Pᵀ = P:', np.allclose(P.T,P))
    print(f'Прогноз: {a*5+b:.4f} мс')
    t = np.linspace(1,4,100)
    plt.scatter(x,y,label='Вихідні дані')
    plt.plot(t,a*t+b,label='Лінійна апроксимація')
    plt.plot([4,5],[4*a+b,5*a+b],'--',label='Екстраполяція')
    plt.scatter([5],[5*a+b],marker='x',label='Прогноз')
    plt.xlabel('Обсяг даних, тис. елементів')
    plt.ylabel('Час виконання, мс')
    plt.legend(); plt.grid(alpha=.25); plt.tight_layout()
    plt.savefig('least_squares.png',dpi=200)
    plt.show()

if __name__ == '__main__': main()
