"""Рисунки статьи. Запуск: python3 make_figures.py  → файлы fig1…fig7 (-ru и -en, PDF) в этой папке.

С версии 3.1 номера в тексте другие: в статье рис. 1 — fig1, рис. 2 — fig4, рис. 3 — fig5; в дополнительных
материалах рис. S1 — fig3, S2 — fig6, S3 — fig7; fig2 не используется. Ниже — прежние номера.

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
import matplotlib.ticker                                 # noqa: E402,F401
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
           'blocked': 'запрещённая клетка', 'given': 'фигура дана во входе', 'found': 'фигура из ответа',
           'R': 'Л', 'B': 'С', 'bishops': 'слоны', 'semi': 'полуслоны',
           'xb': 'слонов $b$ (остальные $n - b$ — ладьи)', 'xsb': 'полуслонов $b$ (остальные $n - b$ — ладьи)',
           'yb': 'число армий, делённое на $n!$',
           'ballast': 'ниже, в трёх далёких строках, — балласт: по три клетки под каждой клеткой клаузы',
           'xshare': 'доля слонов $b/n$', 'thr': 'порог $p^*$', 'inv': 'невидимых среди неразрешимых, %',
           'conf': 'медиана конфликтов решателя'},
    'en': {'one': 'one diagonal', 'two': 'two diagonals', 'x': 'diagonal range $h$, squares',
           'y1': 'number of placements $T(n, h)$', 'y2': '% of the effect of the full diagonal', 'p90': '90%',
           'pairs': 'share of pairs of squares,\n$n = 14$',
           'cols': ['$h = 0$', '$h = 1$', '$h = 2$', 'whole diagonal'], 'rows': ['one\ndiagonal', 'two\ndiagonals'],
           'names': [{0: 'rook', 3: 'semi-queen'}, {0: 'rook', 3: 'queen'}],
           'rook': 'attacks along the row and the column', 'diag': 'attacks along the diagonal',
           'tasks': ['empty board', 'blocked squares', 'completion'],
           'blocked': 'blocked square', 'given': 'piece given in the input', 'found': 'piece of the answer',
           'R': 'R', 'B': 'B', 'bishops': 'bishops', 'semi': 'semi-bishops',
           'xb': 'bishops $b$ (the other $n - b$ pieces are rooks)',
           'xsb': 'semi-bishops $b$ (the other $n - b$ pieces are rooks)',
           'yb': 'number of armies divided by $n!$',
           'ballast': 'below, in three distant rows: the ballast, three squares under every clause square',
           'xshare': 'share of bishops $b/n$', 'thr': 'threshold $p^*$', 'inv': 'invisible among unsolvable, %',
           'conf': 'median solver conflicts'},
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


# ---------- армии из ладей и слонов (раздел 7) ----------

ARM = os.path.join(HERE, '..', '..', 'armies')


def army_slice(folder, prefix, n):
    """Главный срез: число армий из n − b ладей и b слонов, b = 0…n."""
    row = [0] * (n + 1)
    for line in open(os.path.join(ARM, 'count', folder, '%s_%d.txt' % (prefix, n))):
        p = line.split()
        if p and p[0] == 'T' and int(p[1]) + int(p[2]) + int(p[3]) == n:
            row[int(p[2]) + int(p[3])] += int(p[4])
    return row


def fig_army_gadget(lang):
    """Построение теоремы 5 для (x1 ∨ x2) ∧ (¬x1 ∨ x2) ∧ (x1 ∨ ¬x2): строки 0–3, B = 8."""
    t = TXT[lang]
    clauses = [[1, 2], [-1, 2], [1, -2]]
    B, rows, cols = 8, 4, 28
    lit_row = lambda x: 2 * (abs(x) - 1) + (1 if x > 0 else 0)       # noqa: E731
    var = [(0, 0), (1, 0), (2, 1), (3, 1)]
    rooks = [(0, 0), (2, 1)]                                         # x1 = x2 = истина
    csq = [[(lit_row(x), lit_row(x) + B * (j + 1)) for x in cl] for j, cl in enumerate(clauses)]
    bishops = [csq[0][0], csq[1][1], csq[2][0]]
    hit = [q for sq in csq for q in sq if q[0] in (0, 2)]
    fig, ax = plt.subplots(figsize=(6.5, 1.72))
    ax.set_aspect('equal')
    ax.set_xlim(-2.6, cols + 0.1)
    ax.set_ylim(rows + 1.5, -1.75)
    ax.axis('off')
    for r in range(rows + 1):
        ax.plot([0, cols], [r, r], color=GRID, linewidth=0.6, zorder=1)
    for c in range(cols + 1):
        ax.plot([c, c], [0, rows], color=GRID, linewidth=0.6, zorder=1)
    for (r, c) in var:
        ax.add_patch(Rectangle((c, r), 1, 1, facecolor=BLUE_FILL, edgecolor=BLUE, linewidth=0.7, zorder=2))
    for sq in csq:
        for (r, c) in sq:
            ax.add_patch(Rectangle((c, r), 1, 1, facecolor=ORANGE_FILL, edgecolor=ORANGE, linewidth=0.7, zorder=2))
        (r1, c1), (r2, c2) = sq[0], sq[-1]
        ax.plot([c1 + 0.5, c2 + 0.5], [r1 + 0.5, r2 + 0.5], color=ORANGE, linewidth=0.9, linestyle=(0, (2, 2)), zorder=3)
    for (r, c) in rooks:                                             # удар ладьи по строке
        ax.plot([c + 1.0, cols], [r + 0.5, r + 0.5], color=BLUE, linewidth=0.8, zorder=3)
        ax.text(c + 0.5, r + 0.5, t['R'], ha='center', va='center', fontsize=7.2, fontweight='bold', color=INK, zorder=5)
    for (r, c) in bishops:
        ax.text(c + 0.5, r + 0.5, t['B'], ha='center', va='center', fontsize=7.2, fontweight='bold', color=INK, zorder=5)
    for (r, c) in hit:
        ax.text(c + 0.5, r + 0.5, '×', ha='center', va='center', fontsize=8, color=INK, zorder=5)
    for r, lab in enumerate((r'$\neg x_1$', r'$x_1$', r'$\neg x_2$', r'$x_2$')):
        ax.text(-0.35, r + 0.5, lab, ha='right', va='center', fontsize=8, color=INK)
    ax.text(0.5, -0.3, r'$x_1$', ha='center', va='bottom', fontsize=8, color=INK)
    ax.text(1.5, -0.3, r'$x_2$', ha='center', va='bottom', fontsize=8, color=INK)
    names = (r'$C_1 = x_1 \vee x_2$', r'$C_2 = \neg x_1 \vee x_2$', r'$C_3 = x_1 \vee \neg x_2$')
    for sq, lab in zip(csq, names):
        ax.text((sq[0][1] + sq[-1][1]) / 2 + 0.5, -0.3, lab, ha='center', va='bottom', fontsize=8, color=INK)
    ax.text(cols / 2, rows + 0.45, t['ballast'], ha='center', va='top', fontsize=7.8, color=MUTED, style='italic')
    fig.subplots_adjust(left=0.005, right=0.995, top=0.995, bottom=0.005)
    save(fig, 'fig5-army-gadget', lang)


def fig_army_counts(lang):
    t = TXT[lang]
    fig, axes = plt.subplots(1, 2, figsize=(6.5, 3.3))
    panels = ((axes[0], 'results', 'armies', range(5, 12), t['bishops'], t['xb']),
              (axes[1], 'results_semi', 'semi', range(5, 11), t['semi'], t['xsb']))
    for ax, folder, prefix, ns, title, xl in panels:
        style(ax)
        for n in ns:
            row = army_slice(folder, prefix, n)
            ys = [v / math.factorial(n) for v in row]
            ax.plot(range(n + 1), ys, color=RAMP[n - 4], linewidth=1.5, marker='o', markersize=2.8,
                    markeredgecolor='white', markeredgewidth=0.5, zorder=3)
            ax.annotate('$n = %d$' % n, (n, ys[-1]), xytext=(4, 0), textcoords='offset points',
                        fontsize=7, color=INK, va='center')
        ax.set_yscale('log')
        ax.set_xlim(-0.3, 12.9)
        ax.set_xticks(range(0, 12))
        ax.set_title(title, fontsize=9.5, color=INK, loc='left', pad=5)
        ax.set_xlabel(xl, fontsize=8.5, color=INK)
    axes[0].set_ylabel(t['yb'], fontsize=8.5, color=INK)
    fig.tight_layout(pad=0.4, w_pad=1.2)
    save(fig, 'fig6-army-counts', lang)


def fig_army_random(lang):
    import csv
    t = TXT[lang]
    data = {}
    for r in csv.DictReader(open(os.path.join(ARM, 'random', 'summary.csv'))):
        data.setdefault(int(r['n']), []).append((int(r['b']), float(r['pstar']), float(r['inv_share']),
                                                 float(r['conf_median'])))
    fig, axes = plt.subplots(1, 3, figsize=(6.5, 2.55))
    shades = {12: RAMP[1], 16: RAMP[4], 20: RAMP[7], 24: RAMP[10]}
    handles = []
    for k, (ax, title) in enumerate(zip(axes, (t['thr'], t['inv'], t['conf']))):
        style(ax)
        for n in sorted(data):
            pts = sorted(data[n])
            xs = [b / n for b, *_ in pts]
            ys = [p[k + 1] for p in pts]
            if k == 2:
                ys = [max(y, 1.0) for y in ys]                       # логарифмическая шкала: 0 рисуем как 1
            ln, = ax.plot(xs, ys, color=shades[n], linewidth=1.4, marker='o', markersize=2.8,
                          markeredgecolor='white', markeredgewidth=0.5, zorder=3, label='$n = %d$' % n)
            if k == 0:
                handles.append(ln)
        if k == 2:
            ax.set_yscale('log')
        ax.set_xlim(-0.04, 1.04)
        ax.set_xticks([0, 0.25, 0.5, 0.75, 1])
        ax.set_xticklabels(['0', '0,25', '0,5', '0,75', '1'] if lang == 'ru' else ['0', '0.25', '0.5', '0.75', '1'])
        ax.set_title(title, fontsize=8.6, color=INK, loc='left', pad=5)
        ax.set_xlabel(t['xshare'], fontsize=8.5, color=INK)
    if lang == 'ru':
        axes[0].yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: ('%.2f' % v).replace('.', ',')))
    fig.legend(handles=handles, loc='lower center', ncol=4, frameon=False, fontsize=7.5, labelcolor=INK,
               handlelength=1.3, columnspacing=1.4, handletextpad=0.4)
    fig.tight_layout(pad=0.4, w_pad=1.0, rect=(0, 0.075, 1, 1))
    save(fig, 'fig7-army-random', lang)


if __name__ == '__main__':
    for lang in ('ru', 'en'):
        fig_pieces(lang)
        fig_tasks(lang)
        fig_counts(lang)
        fig_share(lang)
        fig_army_gadget(lang)
        fig_army_counts(lang)
        fig_army_random(lang)
    print('готово')
