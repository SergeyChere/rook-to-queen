"""Analysis of the tables of armies.c: checks, the main slice, what fits, comparison with the predictions of step 1.

  python3 analyze.py results            # the folder with the files armies_N.txt (and brute_N.txt, if present)
Writes the report to stdout (markdown).
"""
import math, os, re, sys

D = sys.argv[1] if len(sys.argv) > 1 else 'results'

# OEIS (checked on 19 Dec 2026): A002465: n bishops on an n×n board (OFFSET 0);
# A274106: k bishops on white squares (the square (0,0) is black), rows n = 0..11;
# A378590: k bishops on an n×n board, rows n = 0..4.
A002465 = [1, 1, 4, 26, 260, 3368, 53744, 1022320, 22522960, 565532992, 15915225216, 496911749920]
A274106 = [[1], [1], [1, 2], [1, 4, 2], [1, 8, 14, 4], [1, 12, 38, 32, 4], [1, 18, 98, 184, 100, 8],
           [1, 24, 188, 576, 652, 208, 8], [1, 32, 356, 1704, 3532, 2816, 632, 16],
           [1, 40, 580, 3840, 12052, 16944, 9080, 1280, 16],
           [1, 50, 940, 8480, 38932, 89256, 93800, 37600, 3856, 32],
           [1, 60, 1390, 16000, 98292, 322848, 540080, 412800, 116656, 7744, 32]]
A378590 = [[1], [1, 1], [1, 4, 4], [1, 9, 26, 26, 8], [1, 16, 92, 232, 260, 112, 16]]
E = {6: 0.305, 7: 0.300, 8: 0.296, 9: 0.293, 10: 0.291}   # the Poisson estimate from PREDICTIONS1.md


def load(n):
    T, W, time = {}, {}, None
    for line in open(os.path.join(D, f'armies_{n}.txt')):
        p = line.split()
        if p[0] == 'T': T[(int(p[1]), int(p[2]), int(p[3]))] = int(p[4])
        elif p[0] == 'W': W[int(p[1])] = (int(p[2]), int(p[3]))
        elif line.startswith('# time'): time = float(p[2])
    return T, W, time


ns = sorted(int(m.group(1)) for f in os.listdir(D) for m in [re.match(r'armies_(\d+)\.txt$', f)] if m)
data = {n: load(n) for n in ns}
fails = []

def check(cond, what):
    if not cond: fails.append(what)

for n in ns:
    T = data[n][0]
    for r in range(n + 1):                                   # rooks alone
        check(T.get((r, 0, 0), 0) == math.comb(n, r) ** 2 * math.factorial(r), f'n={n} r={r}: rooks')
    if n < len(A274106):                                     # bishops on white squares only
        for k, v in enumerate(A274106[n]):
            check(T.get((0, k, 0), 0) == v, f'n={n} k={k}: A274106')
        check(all(T.get((0, k, 0), 0) == 0 for k in range(len(A274106[n]), n + 2)), f'n={n}: extra white')
    if n < len(A002465):                                     # n bishops
        check(sum(v for (r, x, y), v in T.items() if r == 0 and x + y == n) == A002465[n], f'n={n}: A002465')
    if n < len(A378590):                                     # k bishops
        for k, v in enumerate(A378590[n]):
            check(sum(w for (r, x, y), w in T.items() if r == 0 and x + y == k) == v, f'n={n} k={k}: A378590')
    if n % 2 == 0:                                           # colour symmetry
        check(all(T.get((r, y, x), 0) == v for (r, x, y), v in T.items()), f'n={n}: colour symmetry')
if 8 in data:
    check(sum(v for (r, x, y), v in data[8][0].items() if r == 5 and x + y == 7) > 0, 'n=8: 5 rooks + 7 bishops')
brute_ns = []                                              # the second program: search over squares
for n in ns:
    path = os.path.join(D, f'brute_{n}.txt')
    if os.path.exists(path):
        B = {}
        for line in open(path):
            p = line.split()
            if p and p[0] == 'T':
                B[(int(p[1]), int(p[2]), int(p[3]))] = int(p[4])
        same = {k: v for k, v in B.items() if v} == {k: v for k, v in data[n][0].items() if v}
        check(same, f'n={n}: armies.c and brute.c disagree')
        brute_ns.append(n)

print('## Checks\n')
print('All checks passed.' if not fails else 'FAILED: ' + '; '.join(fails))
if brute_ns:
    print(f'The tables of armies.c and brute.c were compared in full for n = {min(brute_ns)}…{max(brute_ns)}.')


def M(n, r, b):
    return sum(v for (rr, x, y), v in data[n][0].items() if rr == r and x + y == b)


def split(n, r, b):
    return [data[n][0].get((r, x, b - x), 0) for x in range(b + 1)]   # by the number of white bishops 0..b


print('\n## Main slice: n pieces, r = n − b rooks and b bishops\n')
for n in ns:
    row = [M(n, n - b, b) for b in range(n + 1)]
    f = math.factorial(n)
    print(f'n = {n}: ' + ', '.join(str(v) for v in row))
    print(f'   as fractions of n!: ' + ', '.join(f'{v / f:.3g}' for v in row))

print('\n## Split of the bishops by colour (white + black), main slice\n')
for n in ns:
    for b in range(1, n + 1):
        s = split(n, n - b, b)
        print(f'n = {n}, b = {b}: ' + ', '.join(f'{x}+{b - x}: {v}' for x, v in enumerate(s)))

print('\n## P1: M(n, 1) / (n·n!) against the Poisson estimate E(n)\n')
for n in ns:
    if n < 2: continue
    q = M(n, n - 1, 1) / (n * math.factorial(n))
    e = E.get(n)
    tail = f'; E(n) = {e}, ratio {q / e:.3f}, in the band [0.85; 1.05]: {"yes" if 0.85 <= q / e <= 1.05 else "NO"}' if e else ''
    print(f'n = {n}: {q:.4f}{tail}')

print('\n## P2: shape of the slice\n')
for n in ns:
    row = [M(n, n - b, b) for b in range(n + 1)]
    best = max(range(n + 1), key=lambda b: row[b])
    grow = all(row[b + 1] > row[b] for b in range(0, max(n - 2, 0)))
    print(f'n = {n}: maximum at b = {best} (n − b = {n - best}); growth up to b = n − 2: {"yes" if grow else "no"}; '
          f'maximum/n! = {row[best] / math.factorial(n):.4g}; M(n,1) > M(n,0): {row[1] > row[0] if n > 0 else "-"}')

print('\n## P3: which compositions with r + b = n fit\n')
for n in ns:
    bad = [b for b in range(n + 1) if M(n, n - b, b) == 0]
    print(f'n = {n}: ' + ('all' if not bad else 'do not fit: b = ' + ', '.join(map(str, bad))))

print('\n## Full table: the largest number of bishops with r rooks and the largest number of pieces\n')
for n in ns:
    T = data[n][0]
    mb = [max([x + y for (rr, x, y) in T if rr == r], default=-1) for r in range(n + 1)]
    tot = max(r + mb[r] for r in range(n + 1))
    arg = [r for r in range(n + 1) if r + mb[r] == tot]
    print(f'n = {n}: largest b for r = 0..n: {mb}; largest number of pieces {tot} (at r = {arg})')

print('\n## P4: time and work by the number of rooks\n')
for n in ns:
    T, W, t = data[n]
    print(f'n = {n}: {t} s; placements of rooks by r: ' + ', '.join(f'{W[r][0]}' for r in range(n + 1)))
    print(f'   steps of the bishop dynamic program by r: ' + ', '.join(f'{W[r][1]}' for r in range(n + 1)))
