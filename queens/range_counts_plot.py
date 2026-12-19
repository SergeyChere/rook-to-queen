"""График: во сколько раз диагональ дальности h сокращает число расстановок по сравнению с ладьями, n = 4…14.
Данные — точные числа T(n, h) (queens_paper/count/counts_range_*.txt и counts_range_dp_*.txt).
    python3 range_counts_plot.py      → range_counts.png, range_share.png, range_solutions.png, range_steps.png"""
import math
import os
import re

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
CNT = os.path.join(HERE, '..', 'queens_paper', 'count')


def load(dirs):
    T = {}
    for fn in ('counts_range_%d.txt' % dirs, 'counts_range_dp_%d.txt' % dirs):
        p = os.path.join(CNT, fn)
        if not os.path.exists(p):
            continue
        for line in open(p):
            m = re.match(r'n=(\d+):(.*)', line)
            if m:
                T[int(m.group(1))] = [int(x) for x in m.group(2).split()]
    return T


NS = list(range(4, 15))
# порядковая шкала одного оттенка (шаги 250…700 синей шкалы), светлее — меньшая доска
RAMP = ['#84b9f3', '#6aabf1', '#519ced', '#338ced', '#257de0', '#2370cd', '#1b64be', '#1757ac', '#0f4a96', '#0e4489', '#0e3d7e']
INK, MUTED, GRID = '#1f1f1f', '#6b6b6b', '#e6e6e6'
LABELED = {4, 6, 8, 10, 12, 14}


def style(ax):
    ax.set_facecolor('white')
    for s in ('top', 'right'):
        ax.spines[s].set_visible(False)
    for s in ('left', 'bottom'):
        ax.spines[s].set_color(MUTED)
    ax.tick_params(colors=MUTED, labelsize=10)
    ax.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def figure(kind, out):
    fig, axes = plt.subplots(2, 1, figsize=(7.2, 9.6), dpi=150)
    for ax, dirs, title in ((axes[0], 1, 'одна диагональ (полуферзь при полной дальности)'),
                            (axes[1], 2, 'две диагонали (ферзь при полной дальности)')):
        T = load(dirs)
        style(ax)
        for i, n in enumerate(NS):
            if n not in T:
                continue
            row = T[n]
            hs = list(range(len(row)))
            fact = row[0]
            if kind == 'ratio':
                ys = [fact / v for v in row]
            elif kind == 'count':
                ys = row
            elif kind == 'step':
                hs = hs[1:]
                ys = [row[h - 1] / row[h] for h in hs]
            else:
                full = math.log(fact / row[-1])
                ys = [100 * math.log(fact / v) / full for v in row]
            ax.plot(hs, ys, color=RAMP[i], linewidth=2, marker='o', markersize=4,
                    markeredgecolor='white', markeredgewidth=0.8, label='n = %d' % n, zorder=3)
            if (kind == 'count' and not (dirs == 2 and n == 5)) or (n in LABELED and kind == 'ratio' and not (dirs == 2 and n == 4)):
                ax.annotate('n = %d' % n, (hs[-1], ys[-1]), xytext=(5, 0), textcoords='offset points',
                            fontsize=9, color=INK, va='center')
        ax.set_title(title, fontsize=11.5, color=INK, loc='left', pad=8)
        ax.set_xlabel('дальность диагональной атаки h (клеток)', fontsize=10, color=INK)
        ax.set_xticks(range(0, 14))
        if kind == 'count':
            ax.set_yscale('log')
            ax.set_ylabel('число решений', fontsize=10, color=INK)
            ax.set_xlim(-0.3, 15.2)
        elif kind == 'step':
            ax.set_ylabel('во сколько раз меньше решений,\nчем при дальности на клетку меньше', fontsize=10, color=INK)
            ax.set_ylim(0.9, 12.5 if dirs == 2 else 2.8)
            ax.axhline(1, color=MUTED, linewidth=1, linestyle=(0, (4, 3)), zorder=2)
            ax.set_xlim(0.7, 13.5)
        elif kind == 'ratio':
            ax.set_yscale('log')
            ax.set_ylabel('во сколько раз меньше расстановок, чем у ладей', fontsize=10, color=INK)
            ax.set_xlim(-0.3, 15.2)
        else:
            ax.set_ylabel('% от полного эффекта диагонали', fontsize=10, color=INK)
            ax.set_ylim(0, 104)
            ax.axhline(90, color=MUTED, linewidth=1, linestyle=(0, (4, 3)), zorder=2)
            ax.text(13.4, 91.5, '90 %', fontsize=9, color=MUTED, ha='right')
            ax.set_xlim(-0.3, 13.5)
        if kind != 'count':
            ax.legend(fontsize=8.5, ncol=4 if kind not in ('ratio', 'count') else 2, frameon=False,
                      loc='upper right' if kind == 'step' else 'lower right',
                      labelcolor=INK)
    if kind == 'count':
        fig.suptitle('Число решений на пустой доске при дальности диагонали h', fontsize=12.5, color=INK, x=0.02, ha='left')
        note = 'h = 0 — ладьи (n! решений); последняя точка каждой линии — полуферзи (A099152) или ферзи (A000170).'
    elif kind == 'step':
        fig.suptitle('Насколько сокращает число решений каждая следующая клетка атаки', fontsize=12.5, color=INK, x=0.02, ha='left')
        note = 'Значение при h — отношение T(n, h − 1) / T(n, h); 1 — клетка ничего не меняет.'
    elif kind == 'ratio':
        fig.suptitle('Диагональ ограниченной дальности: число расстановок на пустой доске', fontsize=12.5,
                     color=INK, x=0.02, ha='left')
        note = ('h = 0 — ладьи (n! расстановок). Точные числа: перебор (n ≤ 11) и динамика по строкам (n = 12…14; для n = 14 при полной дальности — OEIS A099152).')
    else:
        fig.suptitle('Какую долю своего эффекта диагональ набирает к дальности h', fontsize=12.5,
                     color=INK, x=0.02, ha='left')
        note = ('Эффект = ln(n! / T(n, h)); 100 % — при полной дальности h = n − 1. Точные числа, n = 4…14.')
    fig.text(0.02, 0.008, note, fontsize=8.5, color=MUTED)
    fig.tight_layout(rect=(0, 0.02, 1, 0.97))
    fig.savefig(os.path.join(HERE, out), facecolor='white')
    plt.close(fig)


figure('ratio', 'range_counts.png')
figure('share', 'range_share.png')
figure('count', 'range_solutions.png')
figure('step', 'range_steps.png')
print('готово')
