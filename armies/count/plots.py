"""Графики шага 1: главный срез и работа программы по числу ладей.

  python3 plots.py results ../figures
"""
import math, os, sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

D, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
INK, INK2, GRID = '#191919', '#666666', '#e6e6e6'
RAMP = ['#338ced', '#2370cd', '#1757ac', '#0e3d7e']      # один цвет, светлее → темнее (палитра dataviz)


def load(n):
    T, W = {}, {}
    for line in open(os.path.join(D, f'armies_{n}.txt')):
        p = line.split()
        if p[0] == 'T': T[(int(p[1]), int(p[2]), int(p[3]))] = int(p[4])
        elif p[0] == 'W': W[int(p[1])] = (int(p[2]), int(p[3]))
    return T, W


def style(ax):
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
    for s in ('left', 'bottom'): ax.spines[s].set_color('#bbbbbb')
    ax.tick_params(colors=INK2, labelsize=9)
    ax.grid(True, axis='y', color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


avail = sorted(int(f[7:-4]) for f in os.listdir(D) if f.startswith('armies_') and f.endswith('.txt'))
top = avail[-1]
show = [m for m in (top - 6, top - 4, top - 2, top) if m in avail]

# 1. Главный срез: n фигур, b слонов и n − b ладей; число расстановок в долях n!
fig, ax = plt.subplots(figsize=(7.2, 4.4), dpi=150)
for color, n in zip(RAMP, show):
    T, _ = load(n)
    ys = [sum(v for (r, x, y), v in T.items() if r == n - b and x + y == b) / math.factorial(n) for b in range(n + 1)]
    xs = [b for b in range(n + 1) if ys[b] > 0]
    ys = [ys[b] for b in xs]
    ax.plot(xs, ys, color=color, linewidth=2, marker='o', markersize=4)
    ax.annotate(f'n = {n}', (xs[-1], ys[-1]), xytext=(6, 0), textcoords='offset points', va='center',
                fontsize=9, color=INK)
ax.set_yscale('log')
ax.set_xlabel('слонов b (остальные n − b — ладьи)', color=INK2, fontsize=9)
ax.set_ylabel('число расстановок / n!', color=INK2, fontsize=9)
ax.set_title('n фигур на доске n×n: ладьи и слоны вместе', color=INK, fontsize=11, loc='left')
ax.set_xlim(-0.3, top + 1.6)
style(ax)
fig.tight_layout()
fig.savefig(os.path.join(OUT, 'slice.png'))

# 2. Работа программы по числу ладей: шаги динамики слонов
fig, ax = plt.subplots(figsize=(7.2, 4.4), dpi=150)
for color, n in zip(RAMP, show):
    _, W = load(n)
    xs = [r for r in range(n + 1) if W[r][1] > 0]
    ys = [W[r][1] for r in xs]
    ax.plot(xs, ys, color=color, linewidth=2, marker='o', markersize=4)
    k = max(range(len(xs)), key=lambda i: ys[i])
    ax.annotate(f'n = {n}', (xs[k], ys[k]), xytext=(0, 7), textcoords='offset points', ha='center',
                fontsize=9, color=INK)
ax.set_yscale('log')
ax.set_xlabel('ладей r', color=INK2, fontsize=9)
ax.set_ylabel('шагов счёта слонов', color=INK2, fontsize=9)
ax.set_title('Где программа тратит время: по числу ладей', color=INK, fontsize=11, loc='left')
style(ax)
fig.tight_layout()
fig.savefig(os.path.join(OUT, 'work.png'))
print('графики:', ', '.join(sorted(os.listdir(OUT))), '; n =', show)
