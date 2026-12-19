"""Рисунки статьи (раздел 5.4) по точным числам T(n, h) из count/range_all.txt.

    python3 make_figures.py        ->  fig1-ru.png, fig1-en.png, fig2-ru.png, fig2-en.png

Рис. 1: число расстановок T(n, h) на пустой доске, n = 4..14 (логарифмическая шкала).
Рис. 2: доля эффекта диагонали, набранная к дальности h: ln(n!/T(n, h)) / ln(n!/T(n, n-1)), в процентах;
        чёрный пунктир — доля пар клеток диагонали на расстоянии не больше h при n = 14 (подсчёт пар).
В именах файлов нет подчёркиваний: сборка статьи (build.py) превращает a_i в нижние индексы.
"""
import math
import os

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
T = {}
for line in open(os.path.join(HERE, '..', '..', 'count', 'range_all.txt')):
    if line.startswith('#'):
        continue
    d, n, h, v = map(int, line.split())
    T[(d, n, h)] = v

NS = list(range(4, 15))
# одна шкала оттенка от светлого к тёмному: светлее — меньшая доска
RAMP = ['#84b9f3', '#6aabf1', '#519ced', '#338ced', '#257de0', '#2370cd', '#1b64be', '#1757ac', '#0f4a96', '#0e4489', '#0e3d7e']
INK, MUTED, GRID = '#1f1f1f', '#6b6b6b', '#e6e6e6'
TXT = {
    'ru': {'one': 'одна диагональ', 'two': 'две диагонали', 'x': 'дальность диагонали h, клеток',
           'y1': 'число расстановок T(n, h)', 'y2': '% эффекта полной диагонали', 'p90': '90 %',
           'pairs': 'доля пар клеток,\nn = 14'},
    'en': {'one': 'one diagonal', 'two': 'two diagonals', 'x': 'diagonal range h, squares',
           'y1': 'number of placements T(n, h)', 'y2': '% of the effect of the full diagonal', 'p90': '90%',
           'pairs': 'share of cell pairs,\nn = 14'},
}


def style(ax):
    ax.set_facecolor('white')
    for s in ('top', 'right'):
        ax.spines[s].set_visible(False)
    for s in ('left', 'bottom'):
        ax.spines[s].set_color(MUTED)
    ax.tick_params(colors=MUTED, labelsize=8)
    ax.grid(True, color=GRID, linewidth=0.7)
    ax.set_axisbelow(True)


def fig1(lang):
    t = TXT[lang]
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.9), dpi=200)
    for ax, d, title in ((axes[0], 1, t['one']), (axes[1], 2, t['two'])):
        style(ax)
        for i, n in enumerate(NS):
            ys = [T[(d, n, h)] for h in range(n)]
            ax.plot(range(n), ys, color=RAMP[i], linewidth=1.6, marker='o', markersize=3,
                    markeredgecolor='white', markeredgewidth=0.6, zorder=3)
            if not (d == 2 and n == 5):                 # n = 5 и n = 6 при двух диагоналях кончаются рядом
                ax.annotate('n = %d' % n, (n - 1, ys[-1]), xytext=(4, 0), textcoords='offset points',
                            fontsize=7, color=INK, va='center')
        ax.set_yscale('log')
        ax.set_xlim(-0.3, 15.6)
        ax.set_xticks(range(0, 14))
        ax.set_title(title, fontsize=9.5, color=INK, loc='left', pad=6)
        ax.set_xlabel(t['x'], fontsize=8.5, color=INK)
    axes[0].set_ylabel(t['y1'], fontsize=8.5, color=INK)
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, 'fig1-%s.png' % lang), facecolor='white')
    plt.close(fig)


def fig2(lang):
    t = TXT[lang]
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.9), dpi=200)
    handles = []
    for ax, d, title in ((axes[0], 1, t['one']), (axes[1], 2, t['two'])):
        style(ax)
        for i, n in enumerate(NS):
            full = math.log(T[(d, n, 0)] / T[(d, n, n - 1)])
            ys = [100 * math.log(T[(d, n, 0)] / T[(d, n, h)]) / full for h in range(n)]
            ln, = ax.plot(range(n), ys, color=RAMP[i], linewidth=1.6, marker='o', markersize=3,
                          markeredgecolor='white', markeredgewidth=0.6, zorder=3, label='n = %d' % n)
            if d == 1:
                handles.append(ln)
        ax.axhline(90, color=MUTED, linewidth=0.9, linestyle=(0, (4, 3)), zorder=2)
        # подсчёт пар при n = 14: доля пар клеток одной диагонали на расстоянии не больше h
        n = 14
        tot = sum((n - t) ** 2 for t in range(1, n))
        pair = [100 * sum((n - t) ** 2 for t in range(1, h + 1)) / tot for h in range(n)]
        ax.plot(range(n), pair, color=INK, linewidth=1.3, linestyle=(0, (2, 2)), zorder=4)
        ax.annotate(t['pairs'], xy=(3, pair[3]), xytext=(6.6, 30), fontsize=7.5, color=INK, va='center',
                    arrowprops=dict(arrowstyle='-', color=MUTED, linewidth=0.6, shrinkA=2, shrinkB=2))
        ax.text(13.3, 85.5, t['p90'], fontsize=7.5, color=MUTED, ha='right')
        ax.set_ylim(0, 104)
        ax.set_xlim(-0.3, 13.5)
        ax.set_xticks(range(0, 14))
        ax.set_title(title, fontsize=9.5, color=INK, loc='left', pad=6)
        ax.set_xlabel(t['x'], fontsize=8.5, color=INK)
    axes[0].set_ylabel(t['y2'], fontsize=8.5, color=INK)
    fig.legend(handles=handles, loc='lower center', ncol=11, frameon=False, fontsize=7, labelcolor=INK,
               handlelength=1.2, columnspacing=0.9, handletextpad=0.4)
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    fig.savefig(os.path.join(HERE, 'fig2-%s.png' % lang), facecolor='white')
    plt.close(fig)


if __name__ == '__main__':
    for lang in ('ru', 'en'):
        fig1(lang)
        fig2(lang)
    print('готово')
