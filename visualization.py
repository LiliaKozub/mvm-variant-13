"""Інтерактивна покрокова геометрична модель трьох методів."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, RadioButtons
from numerical_methods import f, df, solve_all


def main():
    results = solve_all()
    fig, ax = plt.subplots(figsize=(9,6))
    fig.subplots_adjust(left=.26,bottom=.20)
    radio = RadioButtons(fig.add_axes([.02,.4,.20,.25]), list(results))
    slider = Slider(fig.add_axes([.30,.08,.58,.04]), 'Ітерація',1,max(len(h) for _,h in results.values()),valinit=1,valstep=1)
    t = np.linspace(.8,2.15,500)
    def update(_=None):
        method = radio.value_selected
        root,h = results[method]
        k = min(int(slider.val),len(h))
        record = h[k-1]
        ax.clear(); ax.plot(t,f(t),label='f(x)'); ax.axhline(0,color='black',lw=.8)
        if method == 'Бісекція':
            a,b,c = record
            ax.axvspan(a,b,alpha=.15); ax.axvline(c,ls='--',label='Середина')
            ax.scatter([a,b],[f(a),f(b)])
        elif method == 'Ньютон':
            x,c = record
            ax.plot(t,f(x)+df(x)*(t-x),label='Дотична'); ax.scatter([x],[f(x)])
        else:
            x0,x1,c = record
            ax.plot(t,f(x1)+(f(x1)-f(x0))/(x1-x0)*(t-x1),label='Січна')
            ax.scatter([x0,x1],[f(x0),f(x1)])
        ax.scatter([c],[0],marker='x',s=65,label='Нове наближення')
        ax.set(xlim=(.8,2.15),ylim=(-3,6),xlabel='x',ylabel='f(x)',title=f'{method}: крок {k}/{len(h)}, x = {c:.9f}')
        ax.grid(alpha=.2); ax.legend(loc='upper left'); fig.canvas.draw_idle()
    radio.on_clicked(update); slider.on_changed(update); update()
    plt.show()

if __name__ == '__main__': main()
