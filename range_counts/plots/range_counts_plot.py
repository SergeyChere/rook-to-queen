"""Plot: by how much a diagonal of range h reduces the number of placements compared with rooks, n = 4...14.
The data are the exact numbers T(n, h) (../counts_range_*.txt and ../counts_range_dp_*.txt).
    python3 range_counts_plot.py      → range_counts.png, range_share.png, range_solutions.png, range_steps.png"""
import math
import os
import re

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
CNT = os.path.join(HERE, '..')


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
# an ordinal scale of one hue (steps 250...700 of the blue scale); lighter means a smaller board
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
    for ax, dirs, title in ((axes[0], 1, 'one diagonal (semi-queen at full range)'),
                            (axes[1], 2, 'two diagonals (queen at full range)')):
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
        ax.set_xlabel('range of the diagonal attack h (squares)', fontsize=10, color=INK)
        ax.set_xticks(range(0, 14))
        if kind == 'count':
            ax.set_yscale('log')
            ax.set_ylabel('number of solutions', fontsize=10, color=INK)
            ax.set_xlim(-0.3, 15.2)
        elif kind == 'step':
            ax.set_ylabel('how many times fewer solutions\nthan with one square less of range', fontsize=10, color=INK)
            ax.set_ylim(0.9, 12.5 if dirs == 2 else 2.8)
            ax.axhline(1, color=MUTED, linewidth=1, linestyle=(0, (4, 3)), zorder=2)
            ax.set_xlim(0.7, 13.5)
        elif kind == 'ratio':
            ax.set_yscale('log')
            ax.set_ylabel('how many times fewer placements than for rooks', fontsize=10, color=INK)
            ax.set_xlim(-0.3, 15.2)
        else:
            ax.set_ylabel('% of the full effect of the diagonal', fontsize=10, color=INK)
            ax.set_ylim(0, 104)
            ax.axhline(90, color=MUTED, linewidth=1, linestyle=(0, (4, 3)), zorder=2)
            ax.text(13.4, 91.5, '90 %', fontsize=9, color=MUTED, ha='right')
            ax.set_xlim(-0.3, 13.5)
        if kind != 'count':
            ax.legend(fontsize=8.5, ncol=4 if kind not in ('ratio', 'count') else 2, frameon=False,
                      loc='upper right' if kind == 'step' else 'lower right',
                      labelcolor=INK)
    if kind == 'count':
        fig.suptitle('Number of solutions on the empty board for a diagonal of range h', fontsize=12.5, color=INK, x=0.02, ha='left')
        note = 'h = 0: rooks (n! solutions); the last point of every line: semi-queens (A099152) or queens (A000170).'
    elif kind == 'step':
        fig.suptitle('How much each further square of attack reduces the number of solutions', fontsize=12.5, color=INK, x=0.02, ha='left')
        note = 'The value at h is the ratio T(n, h - 1) / T(n, h); 1 means the square changes nothing.'
    elif kind == 'ratio':
        fig.suptitle('Diagonal of bounded range: the number of placements on the empty board', fontsize=12.5,
                     color=INK, x=0.02, ha='left')
        note = ('h = 0: rooks (n!). Exact numbers: search (n ≤ 11), dynamic program (n = 12–14); '
                'n = 14, full range: OEIS A099152.')
    else:
        fig.suptitle('What share of its effect the diagonal reaches by range h', fontsize=12.5,
                     color=INK, x=0.02, ha='left')
        note = ('Effect = ln(n! / T(n, h)); 100% at full range h = n - 1. Exact numbers, n = 4...14.')
    fig.text(0.02, 0.008, note, fontsize=8.5, color=MUTED)
    fig.tight_layout(rect=(0, 0.02, 1, 0.97))
    fig.savefig(os.path.join(HERE, out), facecolor='white')
    plt.close(fig)


figure('ratio', 'range_counts.png')
figure('share', 'range_share.png')
figure('count', 'range_solutions.png')
figure('step', 'range_steps.png')
print('done')
