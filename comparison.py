"""Експеримент для різних точностей і графік нев’язок."""
import matplotlib.pyplot as plt
from numerical_methods import f, solve_all


def main():
    for eps in [1e-2,1e-4,1e-6]:
        print(f'\n eps = {eps:g}')
        for method,(root,h) in solve_all(eps).items():
            print(f'{method}: {root:.12f}; {len(h)}; {abs(f(root)):.8e}')
    for method,(_,h) in solve_all().items():
        plt.semilogy(range(1,len(h)+1),[max(abs(f(row[-1])),1e-16) for row in h], 'o-',label=method)
    plt.xlabel('Номер ітерації'); plt.ylabel('Абсолютна нев’язка'); plt.grid(alpha=.25); plt.legend(); plt.tight_layout()
    plt.savefig('convergence.png',dpi=200); plt.show()

if __name__ == '__main__': main()
