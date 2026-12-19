"""Рисунки статьи. Запуск: python3 make_figures.py  → файлы fig1…fig4 (-ru и -en, PDF) в этой папке.

Рис. 1 (fig1-pieces): фигуры от ладьи до ферзя — дальность h = 0, 1, 2 и вся диагональ, в одном и в двух
                      направлениях — и клетки, которые они бьют.
Рис. 2 (fig2-tasks):  три постановки на примере полуферзя: пустая доска, запрещённые клетки, достройка.
Рис. 3 (fig3-counts): число расстановок T(n, h) на пустой доске, n = 4..14 (логарифмическая шкала).
Рис. 4 (fig4-share):  доля эффекта диагонали, набранная к дальности h: ln(n!/T(n, h)) / ln(n!/T(n, n-1));
                      чёрный пунктир — доля пар клеток диагонали на расстоянии не больше h при n = 14.

Числа T(n, h) берутся из count/range_all.txt. Примеры рис. 2 проверяются при построении (assert).
Шрифт — STIX Two Text из paper/fonts, тот же, что в тексте статьи.
"""
import math
import os

import matplotlib
matplotlib.use('Agg')
from matplotlib import font_manager                      # noqa: E402
import matplotlib.pyplot as plt                          # noqa: E402
from matplotlib.patches import Circle, Patch, Rectangle  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
for name in ('STIXTwoText-Regular.otf', 'STIXTwoText-Italic.otf', 'STIXTwoText-Bold.otf'):
    font_manager.fontManager.addfont(os.path.join(HERE, '..', 'fonts', name))
plt.rcParams.update({'font.family': 'STIX Two Text', 'mathtext.fontset': 'stix',
                     'axes.unicode_minus': False})

T = {}
for line in open(os.path.join(HERE, '..', '..', 'count', 'range_all.txt')):
    if line.startswith('#') or not line.strip():
        continue
    d, n, h, v = map(int, line.split()[:4])
    T[(d, n, h)] = v

NS = list(range(4, 15))
# одна шкала оттенка от светлого к тёмному: светлее — меньшая доска
RAMP = ['#84b9f3', '#6aabf1', '#519ced', '#338ced', '#257de0', '#2370cd', '#1b64be', '#1757ac', '#0f4a96', '#0e4489', '#0e3d7e']
INK, MUTED, GRID = '#1f1f1f', '#6b6b6b', '#e6e6e6'
BLUE, ORANGE = '#257de0', '#f47230'                  # два первых цвета категориальной палитры
BLUE_FILL, ORANGE_FILL = '#cfe1f8', '#f9b48f'        # их светлые ступени для заливки клеток
TXT = {
    'ru': {'one': 'одна диагональ', 'two': 'две диагонали', 'x': 'дальность диагонали $h$, клеток',
           'y1': 'число расстановок $T(n, h)$', 'y2': '% эффекта полной диагонали', 'p90': '90 %',
           'pairs': 'доля пар клеток,\n$n = 14$',
           'cols': ['$h = 0$', '$h = 1$', '$h = 2$', 'вся диагональ'], 'rows': ['одна\nдиагональ', 'две\nдиагонали'],
           'names': [{0: 'ладья', 3: 'полуферзь'}, {0: 'ладья', 3: 'ферзь'}],
           'rook': 'бьёт по строке и столбцу', 'diag': 'бьёт по диагонали',
           'tasks': ['пустая доска', 'запрещённые клетки', 'достройка'],
           'blocked': 'запрещённая клетка', 'given': 'фигура дана во входе', 'found': 'фигура из ответа'},
    'en': {'one': 'one diagonal', 'two': 'two diagonals', 'x': 'diagonal range $h$, squares',
           'y1': 'number of placements $T(n, h)$', 'y2': '% of the effect of the full diagonal', 'p90': '90%',
           'pairs': 'share of pairs of squares,\n$n = 14$',
           'cols': ['$h = 0$', '$h = 1$', '$h = 2$', 'whole diagonal'], 'rows': ['one\ndiagonal', 'two\ndiagonals'],
           'names': [{0: 'rook', 3: 'semi-queen'}, {0: 'rook', 3: 'queen'}],
           'rook': 'attacks along the row and the column', 'diag': 'attacks along the diagonal',
           'tasks': ['empty board', 'blocked squares', 'completion'],
           'blocked': 'blocked square', 'given': 'piece given in the input', 'found': 'piece of the answer'},
}


def save(fig, name, lang):
    fig.savefig(os.path.join(HERE, '%s-%s.pdf' % (name, lang)), facecolor='white')
    plt.close(fig)


def board(ax, n):
    """Пустая доска n × n: строка 0 сверху, как в тексте (клетка (r, c), диагональ c − r)."""
    ax.set_xlim(0, n)
    ax.set_ylim(n, 0)
    ax.set_aspect('equal')
    ax.axis('off')
    for i in range(n + 1):
        lw = 0.9 if i in (0, n) else 0.45
        col = INK if i in (0, n) else '#9a9a9a'
        ax.plot([0, n], [i, i], color=col, linewidth=lw, zorder=3, solid_capstyle='butt')
        ax.plot([i, i], [0, n], color=col, linewidth=lw, zorder=3, solid_capstyle='butt')


def fill(ax, r, c, color, hatch=None):
    ax.add_patch(Rectangle((c, r), 1, 1, facecolor=color, edgecolor='#8a8a8a' if hatch else 'none',
                           hatch=hatch, linewidth=0, zorder=1))


def piece(ax, r, c, hollow=False):
    ax.add_patch(Circle((c + 0.5, r + 0.5), 0.3, facecolor='white' if hollow else INK,
                        edgecolor=INK, linewidth=1.1, zorder=4))


def piece_board(ax, n, h, dirs):
    """Фигура в центре доски n × n: строка и столбец, по диагонали — h клеток в каждую сторону
    (dirs = 1: только диагональ c − r, dirs = 2: и диагональ r + c)."""
    r0 = c0 = n // 2
    board(ax, n)
    for k in range(n):
        if k != c0:
            fill(ax, r0, k, BLUE_FILL)
        if k != r0:
            fill(ax, k, c0, BLUE_FILL)
    for s in range(1, h + 1):
        for dr, dc in ((s, s), (-s, -s)) + (((s, -s), (-s, s)) if dirs == 2 else ()):
            r, c = r0 + dr, c0 + dc
            if 0 <= r < n and 0 <= c < n:
                fill(ax, r, c, ORANGE_FILL)
    piece(ax, r0, c0)


def fig_pieces(lang):
    """Сетка 2 × 4: строки — одно и два направления диагонали, столбцы — h = 0, 1, 2 и вся диагональ."""
    t = TXT[lang]
    n = 7                                   # на доске 7 × 7 из центра вся диагональ — это 3 клетки в каждую сторону
    W, H = 6.3, 3.42                        # размеры в дюймах; положения ниже тоже в дюймах
    lab_w, bw, gap = 0.98, 1.13, 0.22       # столбец подписей строк, сторона доски, промежуток
    head, name_h, row_gap = 0.30, 0.24, 0.08
    x0 = W - 0.05 - 4 * bw - 3 * gap
    fig = plt.figure(figsize=(W, H))
    tops = [H - head, H - head - bw - name_h - row_gap]
    for row, dirs in enumerate((1, 2)):
        ybot = tops[row] - bw
        for col, h in enumerate((0, 1, 2, n)):
            x = x0 + col * (bw + gap)
            ax = fig.add_axes([x / W, ybot / H, bw / W, bw / H])
            piece_board(ax, n, h, dirs)
            if row == 0:
                fig.text((x + bw / 2) / W, (tops[0] + 0.07) / H, t['cols'][col], ha='center', va='bottom',
                         fontsize=9.5, color=INK)
            if col in t['names'][row]:
                fig.text((x + bw / 2) / W, (ybot - 0.05) / H, t['names'][row][col], ha='center', va='top',
                         fontsize=9, color=INK, style='italic')
        fig.text((x0 - lab_w) / W, (ybot + bw / 2) / H, t['rows'][row], ha='left', va='center', fontsize=9.5,
                 color=INK, linespacing=1.15)
    fig.legend(handles=[Patch(facecolor=BLUE_FILL, edgecolor='#8a8a8a', linewidth=0.4, label=t['rook']),
                        Patch(facecolor=ORANGE_FILL, edgecolor='#8a8a8a', linewidth=0.4, label=t['diag'])],
               loc='lower center', ncol=2, frameon=False, fontsize=9, labelcolor=INK, handlelength=1.1,
               handleheight=1.0, columnspacing=2.2, bbox_to_anchor=((x0 + (4 * bw + 3 * gap) / 2) / W, -0.01))
    save(fig, 'fig1-pieces', lang)


def is_placement(cells, n):
    """Полуферзи: по одной фигуре в строке и столбце, все диагонали c − r различны."""
    return (len(cells) == n and len({r for r, c in cells}) == n and len({c for r, c in cells}) == n
            and len({c - r for r, c in cells}) == n)


def fig_tasks(lang):
    t = TXT[lang]
    n = 6
    sol_a = [(0, 1), (1, 3), (2, 5), (3, 0), (4, 2), (5, 4)]
    sol_b = [(0, 2), (1, 5), (2, 3), (3, 1), (4, 4), (5, 0)]
    blocked = {(0, 0), (0, 3), (0, 5), (1, 1), (1, 2), (1, 4), (2, 0), (2, 2), (2, 5), (3, 3), (3, 4), (3, 5),
               (4, 0), (4, 1), (4, 3), (5, 2), (5, 3), (5, 5)}
    given = [(0, 4), (3, 3)]
    rest = [(1, 0), (2, 5), (4, 2), (5, 1)]
    assert is_placement(sol_a, n) and is_placement(sol_b, n) and is_placement(given + rest, n)
    assert not (set(sol_b) & blocked)
    fig, axes = plt.subplots(1, 3, figsize=(5.2, 2.25))
    for ax, title in zip(axes, t['tasks']):
        board(ax, n)
        ax.text(n / 2, -0.35, title, ha='center', va='bottom', fontsize=9.6, color=INK)
    for r, c in sol_a:
        piece(axes[0], r, c, hollow=True)
    for r, c in blocked:
        fill(axes[1], r, c, '#d9d9d9', hatch='////')
    for r, c in sol_b:
        piece(axes[1], r, c, hollow=True)
    for r, c in given:
        piece(axes[2], r, c)
    for r, c in rest:
        piece(axes[2], r, c, hollow=True)
    dot = dict(marker='o', linestyle='none', markersize=6.5, markeredgecolor=INK, markeredgewidth=1.0)
    fig.legend(handles=[Patch(facecolor='#d9d9d9', edgecolor='#8a8a8a', hatch='////', linewidth=0.4, label=t['blocked']),
                        plt.Line2D([], [], markerfacecolor=INK, label=t['given'], **dot),
                        plt.Line2D([], [], markerfacecolor='white', label=t['found'], **dot)],
               loc='lower center', ncol=3, frameon=False, fontsize=9, labelcolor=INK, handlelength=1.1,
               handleheight=1.0, columnspacing=1.5, handletextpad=0.5, bbox_to_anchor=(0.5, -0.03))
    fig.subplots_adjust(left=0.02, right=0.98, top=0.9, bottom=0.13, wspace=0.14)
    save(fig, 'fig2-tasks', lang)


def style(ax):
    ax.set_facecolor('white')
    for s in ('top', 'right'):
        ax.spines[s].set_visible(False)
    for s in ('left', 'bottom'):
        ax.spines[s].set_color(MUTED)
    ax.tick_params(colors=MUTED, labelsize=8)
    ax.grid(True, color=GRID, linewidth=0.7)
    ax.set_axisbelow(True)


def fig_counts(lang):
    t = TXT[lang]
    fig, axes = plt.subplots(1, 2, figsize=(6.5, 3.3))
    for ax, d, title in ((axes[0], 1, t['one']), (axes[1], 2, t['two'])):
        style(ax)
        for i, n in enumerate(NS):
            ys = [T[(d, n, h)] for h in range(n)]
            ax.plot(range(n), ys, color=RAMP[i], linewidth=1.5, marker='o', markersize=2.8,
                    markeredgecolor='white', markeredgewidth=0.5, zorder=3)
            if not (d == 2 and n == 5):                 # n = 5 и n = 6 при двух диагоналях кончаются рядом
                ax.annotate('$n = %d$' % n, (n - 1, ys[-1]), xytext=(4, 0), textcoords='offset points',
                            fontsize=7, color=INK, va='center')
        ax.set_yscale('log')
        ax.set_xlim(-0.3, 15.9)
        ax.set_xticks(range(0, 14))
        ax.set_title(title, fontsize=9.5, color=INK, loc='left', pad=5)
        ax.set_xlabel(t['x'], fontsize=8.5, color=INK)
    axes[0].set_ylabel(t['y1'], fontsize=8.5, color=INK)
    fig.tight_layout(pad=0.4, w_pad=1.2)
    save(fig, 'fig3-counts', lang)


def fig_share(lang):
    t = TXT[lang]
    fig, axes = plt.subplots(1, 2, figsize=(6.5, 3.45))
    handles = []
    for ax, d, title in ((axes[0], 1, t['one']), (axes[1], 2, t['two'])):
        style(ax)
        for i, n in enumerate(NS):
            full = math.log(T[(d, n, 0)] / T[(d, n, n - 1)])
            ys = [100 * math.log(T[(d, n, 0)] / T[(d, n, h)]) / full for h in range(n)]
            ln, = ax.plot(range(n), ys, color=RAMP[i], linewidth=1.5, marker='o', markersize=2.8,
                          markeredgecolor='white', markeredgewidth=0.5, zorder=3, label='$n = %d$' % n)
            if d == 1:
                handles.append(ln)
        ax.axhline(90, color=MUTED, linewidth=0.9, linestyle=(0, (4, 3)), zorder=2)
        # подсчёт пар при n = 14: доля пар клеток одной диагонали на расстоянии не больше h
        n = 14
        tot = sum((n - s) ** 2 for s in range(1, n))
        pair = [100 * sum((n - s) ** 2 for s in range(1, h + 1)) / tot for h in range(n)]
        ax.plot(range(n), pair, color=INK, linewidth=1.2, linestyle=(0, (2, 2)), zorder=4)
        ax.annotate(t['pairs'], xy=(3, pair[3]), xytext=(6.7, 30), fontsize=7.5, color=INK, va='center',
                    arrowprops=dict(arrowstyle='-', color=MUTED, linewidth=0.6, shrinkA=2, shrinkB=2))
        ax.text(13.3, 85.0, t['p90'], fontsize=7.5, color=MUTED, ha='right')
        ax.set_ylim(0, 104)
        ax.set_xlim(-0.3, 13.5)
        ax.set_xticks(range(0, 14))
        ax.set_title(title, fontsize=9.5, color=INK, loc='left', pad=5)
        ax.set_xlabel(t['x'], fontsize=8.5, color=INK)
    axes[0].set_ylabel(t['y2'], fontsize=8.5, color=INK)
    fig.legend(handles=handles, loc='lower center', ncol=11, frameon=False, fontsize=6.8, labelcolor=INK,
               handlelength=1.1, columnspacing=0.75, handletextpad=0.35)
    fig.tight_layout(pad=0.4, w_pad=1.2, rect=(0, 0.065, 1, 1))
    save(fig, 'fig4-share', lang)


if __name__ == '__main__':
    for lang in ('ru', 'en'):
        fig_pieces(lang)
        fig_tasks(lang)
        fig_counts(lang)
        fig_share(lang)
    print('готово')
