"""Проверка и оформление результатов counts_range_dp для OEIS.

    python3 range_tools.py check  ФАЙЛ...        сверить вывод программы с известными последовательностями
                                                 и с сохранёнными значениями range_all.txt
    python3 range_tools.py table  ФАЙЛ...        собрать все значения T(n, h) в одну таблицу (range_all.txt)
    python3 range_tools.py oeis                  для каждой строки (dirs, h) из range_all.txt напечатать DATA и b-файл

ФАЙЛ — вывод ./counts_range_dp (строки «n=…: v0 v1 … v(n-1)», «?» — не считалось).
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# Известные последовательности OEIS (offset 0), проверено 18.12.2026.
KNOWN = {
    # две диагонали, h = 2: A396796 (Duc Ngo, 02.09.2026; a(17)-a(24) Martin Fuller)
    (2, 2): ('A396796', [1, 1, 0, 0, 2, 10, 32, 164, 1290, 10404, 93566, 971256, 11230254, 141645552, 1935993604,
                         28498370740, 449077050122, 7538223190980, 134244525340518, 2527396958407380,
                         50148298072678244, 1045816256261329304, 22866942869988432582, 523066451213871050872,
                         12492044879543305073636]),
}
# полная дальность h = n - 1: A099152 (одна диагональ) и A000170 (ферзи)
A099152 = [1, 1, 1, 3, 7, 23, 83, 405, 2113, 12657, 82297, 596483, 4698655, 40071743, 367854835, 3622508685,
           38027715185, 424060091065, 5006620130753, 62395131973755, 818456924866815, 11271715349614463,
           162620408199641115, 2452698322587379741]          # a(23) — наш, см. RESULTS.md
A000170 = [1, 1, 0, 0, 2, 10, 4, 40, 92, 352, 724, 2680, 14200, 73712, 365596, 2279184, 14772512, 95815104,
           666090624, 4968057848, 39029188884, 314666222712, 2691008701644, 24233937684440, 227514171973736,
           2207893435808352, 22317699616364044, 234907967154122528]


def parse(files):
    """{(dirs, n, h): T}; dirs берётся из имени файла (…_d1… / …_d2…) или из строки «# dirs=…»."""
    out = {}
    for fn in files:
        m = re.search(r'_d([12])', os.path.basename(fn)) or re.search(r'_([12])\.txt$', os.path.basename(fn))
        dirs = int(m.group(1)) if m else None
        for line in open(fn):
            md = re.match(r'#\s*dirs\s*=\s*([12])', line)
            if md:
                dirs = int(md.group(1))
                continue
            mm = re.match(r'n=(\d+):(.*)', line)
            if not mm:
                continue
            if dirs is None:
                sys.exit('не понять число диагоналей для %s: назовите файл …_d1… или …_d2…' % fn)
            n = int(mm.group(1))
            for h, v in enumerate(mm.group(2).split()):
                if v != '?':
                    out[(dirs, n, h)] = int(v)
    return out


def check(files):
    T = parse(files)
    bad = ok = 0
    for (d, n, h), v in sorted(T.items()):
        ref = None
        if (d, h) in KNOWN and n < len(KNOWN[(d, h)][1]) and h < n:
            ref = (KNOWN[(d, h)][0], KNOWN[(d, h)][1][n])
        if h == n - 1 or (h >= n - 1):
            seq, name = (A099152, 'A099152') if d == 1 else (A000170, 'A000170')
            if n < len(seq):
                ref = (name, seq[n])
        if h == 0:
            import math
            ref = ('n!', math.factorial(n))
        if ref is None:
            continue
        if ref[1] == v:
            ok += 1
        else:
            bad += 1
            print('РАСХОЖДЕНИЕ: dirs=%d n=%d h=%d: у нас %d, в %s %d' % (d, n, h, v, ref[0], ref[1]))
    print('сверено с OEIS %d значений, расхождений %d' % (ok + bad, bad))
    # сохранённые значения: всё, что посчитано раньше (range_all.txt, строки «dirs n h T»)
    stored = {}
    path = os.path.join(HERE, 'range_all.txt')
    if os.path.exists(path):
        for line in open(path):
            p = line.split()
            if len(p) == 4 and not line.startswith('#'):
                stored[(int(p[0]), int(p[1]), int(p[2]))] = int(p[3])
    same = diff = 0
    for key, v in sorted(T.items()):
        if key in stored:
            if stored[key] == v:
                same += 1
            else:
                diff += 1
                print('ОТЛИЧАЕТСЯ от range_all.txt: dirs=%d n=%d h=%d: сейчас %d, сохранено %d' % (key + (v, stored[key])))
    print('сверено с range_all.txt %d значений, отличий %d' % (same + diff, diff))
    return bad == 0 and diff == 0


def table(files):
    T = parse(files)
    old = os.path.join(HERE, 'range_all.txt')
    if os.path.exists(old):
        for line in open(old):
            if line.startswith('#'):
                continue
            d, n, h, v = map(int, line.split())
            T.setdefault((d, n, h), v)
    with open(old, 'w') as f:
        f.write('# dirs n h T(n,h)  — число расстановок n ладей с диагональю дальности h на пустой доске n x n\n')
        for k in sorted(T):
            f.write('%d %d %d %d\n' % (k + (T[k],)))
    print('записано %d значений в %s' % (len(T), old))


def oeis():
    T = {}
    for line in open(os.path.join(HERE, 'range_all.txt')):
        if line.startswith('#'):
            continue
        d, n, h, v = map(int, line.split())
        T[(d, n, h)] = v
    hs = sorted({(d, h) for d, n, h in T})
    os.makedirs(os.path.join(HERE, 'oeis_range'), exist_ok=True)
    for d, h in hs:
        if h == 0:
            continue
        seq = []
        n = 0
        while True:
            hh = min(h, max(n - 1, 0))       # при n <= h фигура бьёт всю диагональ: T(n, h) = T(n, n - 1)
            if n == 0:
                seq.append(1)
            elif (d, n, hh) in T:
                seq.append(T[(d, n, hh)])
            else:
                break
            n += 1
        known = KNOWN.get((d, h), (None,))[0]
        name = 'd%d_h%d' % (d, h)
        with open(os.path.join(HERE, 'oeis_range', 'b_%s.txt' % name), 'w') as f:
            for i, v in enumerate(seq):
                f.write('%d %d\n' % (i, v))
        data = ', '.join(map(str, seq))
        cut = data
        while len(cut) > 260:
            cut = cut[:cut.rfind(',')]
        print('%s (%s): n = 0..%d%s\n  DATA: %s\n' % (name, 'одна диагональ' if d == 1 else 'две диагонали', len(seq) - 1,
                                                    ', уже в OEIS: ' + known if known else '', cut))


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    cmd = sys.argv[1]
    if cmd == 'check':
        sys.exit(0 if check(sys.argv[2:]) else 1)
    elif cmd == 'table':
        table(sys.argv[2:])
    elif cmd == 'oeis':
        oeis()
    else:
        sys.exit(__doc__)
