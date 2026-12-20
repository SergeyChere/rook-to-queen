"""How the work of backtracking (counting all solutions) grows with the board size n for different ranges h.
Data: ../time_range.txt (the program ../time_range.c).
    python3 range_time_plot.py   → range_time.png, range_growth.png"""
import os
from collections import defaultdict

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
D = defaultdict(dict)       # (dirs, 'h') -> {n: (nodes, sec)}
for line in open(os.path.join(HERE, '..', 'time_range.txt')):
    if line.startswith('#'):
        continue
    d, n, h, nodes, sol, t = line.split()
    d, n, h = int(d), int(n), int(h)
    keys = [h]
    if h == n - 1:
        keys.append('full')
    for k in keys:
        D[(d, k)][n] = (int(nodes), float(t))
        if h == 0:
            D[(3 - d, k)][n] = (int(nodes), float(t))

SERIES = [(0, 'h = 0 (rooks)'), (1, 'h = 1'), (2, 'h = 2'), (3, 'h = 3'), (4, 'h = 4'), ('full', 'full range h = n - 1')]
RAMP = ['#9dc8f7', '#6aabf1', '#338ced', '#2370cd', '#1757ac', '#0e3d7e']
INK, MUTED, GRID = '#1f1f1f', '#6b6b6b', '#e6e6e6'


def style(ax):
    for s in ('top', 'right'):
        ax.spines[s].set_visible(False)
    for s in ('left', 'bottom'):
        ax.spines[s].set_color(MUTED)
    ax.tick_params(colors=MUTED, labelsize=10)
    ax.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def fig(kind, out):
    f, axes = plt.subplots(2, 1, figsize=(7.2, 9.6), dpi=150)
    for ax, d, title in ((axes[0], 1, 'one diagonal'), (axes[1], 2, 'two diagonals')):
        style(ax)
        for (k, lab), col in zip(SERIES, RAMP):
            pts = sorted(D[(d, k)].items())
            if kind == 'nodes':
                xs = [n for n, _ in pts]
                ys = [v[0] for _, v in pts]
            else:
                xs = [n for (n, _), _ in zip(pts[1:], pts)]
                ys = [pts[i][1][0] / pts[i - 1][1][0] for i in range(1, len(pts))]
                xs = [pts[i][0] for i in range(1, len(pts))]
            ax.plot(xs, ys, color=col, linewidth=2, marker='o', markersize=4, markeredgecolor='white',
                    markeredgewidth=0.8, label=lab, zorder=3)
        ax.set_title(title, fontsize=11.5, color=INK, loc='left', pad=8)
        ax.set_xlabel('board size n', fontsize=10, color=INK)
        ax.set_xticks(range(4, 14))
        if kind == 'nodes':
            ax.set_yscale('log')
            ax.set_ylabel('nodes of the search (pieces placed)', fontsize=10, color=INK)
        else:
            ax.set_ylabel('how many times more work\nthan on the board n - 1', fontsize=10, color=INK)
            ax.set_ylim(0, 14)
        ax.legend(fontsize=8.5, frameon=False, loc='upper left', labelcolor=INK)
    if kind == 'nodes':
        f.suptitle('Work of backtracking when counting all solutions', fontsize=12.5, color=INK, x=0.02, ha='left')
        note = 'Time = number of nodes x 9-40 ns. n = 13: rooks 16.9 billion nodes, 183 s; queens 4.7 million nodes, 0.4 s.'
    else:
        f.suptitle('Growth of the work when the board grows by one square', fontsize=12.5, color=INK, x=0.02, ha='left')
        note = 'For rooks the factor is about n (the work grows like n!); the smaller the factor, the slower the growth.'
    f.text(0.02, 0.008, note, fontsize=8.5, color=MUTED)
    f.tight_layout(rect=(0, 0.02, 1, 0.97))
    f.savefig(os.path.join(HERE, out), facecolor='white')
    plt.close(f)


fig('nodes', 'range_time.png')
fig('growth', 'range_growth.png')
print('done')
