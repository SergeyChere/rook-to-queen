"""Таблицы, которые считаются из данных: таблица 4 статьи и таблицы S6, S7, S10, S14–S18 дополнительных
материалов (до версии 3.1 — таблицы 2, 11, 12, 5 и 18–22 статьи; до перестройки версии 3.3 таблица 4 была
таблицей 2).

    python3 paper/tables.py          проверить, что таблицы в paper/src/{queens,supplement}_{ru,en}.md совпадают с данными
    python3 paper/tables.py print ru напечатать таблицы в разметке исходного текста (ru или en)

Источники: range_counts/range_all.txt (числа T(n, h)) и a099152/b099152.txt (члены A099152).
Таблица S10 считается с показателем роста из препринта Oakwood (2026), 26 знаков.
Таблицы S14–S18 (армии из ладей и слонов): armies/count/results*, armies/random/summary*.csv.
"""
import os
import re
import sys
from decimal import Decimal, getcontext
from math import factorial

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
getcontext().prec = 60
RHO = Decimal('0.65545318586834740913932260')

T = {}
for line in open(os.path.join(ROOT, 'range_counts', 'range_all.txt')):
    if line.startswith('#') or not line.strip():
        continue
    d, n, h, v = map(int, line.split()[:4])
    T[(d, n, h)] = v

A = {}
for line in open(os.path.join(ROOT, 'a099152', 'b099152.txt')):
    if line.strip() and not line.startswith('#'):
        n, v = line.split()[:2]
        A[int(n)] = int(v)

WORDS = {
    'ru': {'one': 'одна диагональ', 'two': 'две диагонали', 'rook': ' (ладьи)', 'full': ' (вся диагональ)',
           'o': 'одна', 't': 'две', 'row': 'фигура', 'terms': 'члены, начиная с $n = 0$'},
    'en': {'one': 'one diagonal', 'two': 'two diagonals', 'rook': ' (rooks)', 'full': ' (whole diagonal)',
           'o': 'one', 't': 'two', 'row': 'piece', 'terms': 'terms, starting from $n = 0$'},
}


def big(v, lang):
    """Число в формуле: тонкие пробелы (ru) или запятые (en) между тройками цифр."""
    s, groups = str(v), []
    while s:
        groups.insert(0, s[-3:])
        s = s[:-3]
    return '$' + ('\\,' if lang == 'ru' else '{,}').join(groups) + '$'


def dec(x, nd, lang):
    s = ('%.' + str(nd) + 'f') % x
    return s.replace('.', ',') if lang == 'ru' else s


def sequence(d, h):
    """Строка T(n, h), n = 0, 1, …: при n <= h + 1 дальность покрывает всю диагональ."""
    top = max(n for (dd, n, hh) in T if dd == d and hh == h)
    return [1, 1] + [T[(d, n, h)] if (d, n, h) in T else T[(d, n, n - 1)] for n in range(2, top + 1)]


def table_2(lang):
    w = WORDS[lang]
    out = ['| $h$ | %s | %s |' % (w['one'], w['two']), '|:------------------|-----------------:|-----------------:|']
    for h in range(14):
        lab = str(h) + (w['rook'] if h == 0 else w['full'] if h == 13 else '')
        out.append('| %s | %s | %s |' % (lab, big(T[(1, 14, h)], lang), big(T[(2, 14, h)], lang)))
    return '\n'.join(out)


def table_5(lang):
    out = ['| $n$ | $a(n)/a(n - 1)$ | $a(n)/a(n - 1) - n\\rho$ | $k(n)$ | $C(n)$ |',
           '|:----|-------------:|-------------:|---------:|---------:|']
    for n in range(17, 25):
        r = Decimal(A[n]) / Decimal(A[n - 1])
        c = Decimal(A[n]) / (Decimal(factorial(n)) * RHO ** n)
        k = (r / (n * RHO) - 1) * n * n
        out.append('| %d | %s | %s | %s | %s |' % (n, dec(r, 5, lang), dec(r - n * RHO, 4, lang), dec(k, 3, lang), dec(c, 4, lang)))
    return '\n'.join(out)


def table_11(lang):
    w = WORDS[lang]
    out = ['| $h$ | %s, 10 | %s, 12 | %s, 14 | %s, 10 | %s, 12 | %s, 14 |' % (w['o'], w['o'], w['o'], w['t'], w['t'], w['t']),
           '|:---|----------:|------------:|---------------:|----------:|------------:|---------------:|']
    for h in range(14):
        cells = [big(T[(d, n, h)], lang) if h < n else '—' for d in (1, 2) for n in (10, 12, 14)]
        out.append('| %d | %s |' % (h, ' | '.join(cells)))
    return '\n'.join(out)


def table_12(lang):
    w = WORDS[lang]
    out = ['| %s | %s |' % (w['row'], w['terms']),
           '|:------------------|:------------------------------------------------------------------------------|']
    for d, h in ((1, 2), (1, 3), (1, 4), (2, 3), (2, 4)):
        out.append('| %s, $h = %d$ | %s |' % (w['one'] if d == 1 else w['two'], h, ', '.join(str(v) for v in sequence(d, h))))
    return '\n'.join(out)


# ---------- армии из ладей и слонов ----------

ARM = os.path.join(ROOT, 'armies')
AW = {
    'ru': {'terms': 'число армий при $b = 0, 1, \\dots, n$', 'two': 'слоны', 'one': 'полуслоны',
           'comp': 'слонов $b$', 'thr': 'порог', 'inv': 'невидимых, %', 'conf': 'медиана конфликтов',
           'inv_short': 'нев., %',
           'b': 'слоны', 's': 'полуслоны'},
    'en': {'terms': 'number of armies for $b = 0, 1, \\dots, n$', 'two': 'bishops', 'one': 'semi-bishops',
           'comp': 'bishops $b$', 'thr': 'threshold', 'inv': 'invisible, %', 'conf': 'median conflicts',
           'inv_short': 'inv., %',
           'b': 'bishops', 's': 'semi-bishops'},
}


def army_slice(path, n):
    row = [0] * (n + 1)
    for line in open(path):
        p = line.split()
        if p and p[0] == 'T' and int(p[1]) + int(p[2]) + int(p[3]) == n:
            row[int(p[2]) + int(p[3])] += int(p[4])
    return row


def table_18(lang):
    out = ['| $n$ | %s |' % AW[lang]['terms'],
           '|:---|:------------------------------------------------------------------------------------------|']
    for n in range(2, 12):
        row = army_slice(os.path.join(ARM, 'count', 'results', 'armies_%d.txt' % n), n)
        out.append('| %d | %s |' % (n, ', '.join(map(str, row))))
    return '\n'.join(out)


def table_19(lang):
    out = ['| $n$ | %s |' % AW[lang]['terms'],
           '|:---|:------------------------------------------------------------------------------------------|']
    for n in range(2, 11):
        row = army_slice(os.path.join(ARM, 'count', 'results_semi', 'semi_%d.txt' % n), n)
        out.append('| %d | %s |' % (n, ', '.join(map(str, row))))
    return '\n'.join(out)


def table_20(lang):
    w = AW[lang]
    out = ['| | $h$ | %s |' % w['terms'].replace('n$', '8$'),
           '|:----------------|:---|:----------------------------------------------------------------------------|']
    for d in (2, 1):
        for h in range(1, 8):
            row = army_slice(os.path.join(ARM, 'count', 'results_range', 'range_n8_d%d_h%d.txt' % (d, h)), 8)
            out.append('| %s | %d | %s |' % (w['two'] if d == 2 else w['one'], h, ', '.join(map(str, row))))
    return '\n'.join(out)


def army_random(name):
    import csv
    res = {}
    for r in csv.DictReader(open(os.path.join(ARM, 'random', name))):
        res[(int(r['n']), int(r['b']))] = r
    return res


COMPS = (('$0$', lambda n: 0), ('$1$', lambda n: 1), ('$2$', lambda n: 2), ('$n/4$', lambda n: n // 4),
         ('$n/2$', lambda n: n // 2), ('$3n/4$', lambda n: 3 * n // 4), ('$n - 2$', lambda n: n - 2),
         ('$n - 1$', lambda n: n - 1), ('$n$', lambda n: n))


def table_21(lang):
    w, res = AW[lang], army_random('summary.csv')
    head = '| %s |' % w['comp'] + ''.join(' $n = %d$: $p^*$ | %s |' % (n, w['inv_short']) for n in (12, 16, 20, 24))
    out = [head, '|:------|' + '------:|------:|' * 4]
    for lab, f in COMPS:
        cells = []
        for n in (12, 16, 20, 24):
            r = res[(n, f(n))]
            cells += [dec(float(r['pstar']), 3, lang), dec(float(r['inv_share']), 1, lang)]
        out.append('| %s | %s |' % (lab, ' | '.join(cells)))
    return '\n'.join(out)


def table_22(lang):
    w = AW[lang]
    a, b = army_random('summary.csv'), army_random('summary_semi.csv')
    head = '| %s |' % w['comp'] + ''.join(' %s: %s | %s | %s |' % (x, w['thr'], w['inv'], w['conf']) for x in (w['b'], w['s']))
    out = [head, '|:-------|' + '------------:|-----------:|------------:|' * 2]
    for lab, f in COMPS:
        cells = []
        for res in (a, b):
            r = res[(24, f(24))]
            med = float(r['conf_median'])
            cells += [dec(float(r['pstar']), 3, lang), dec(float(r['inv_share']), 1, lang),
                      str(int(med)) if med == int(med) else dec(med, 1, lang)]
        out.append('| %d | %s |' % (f(24), ' | '.join(cells)))
    return '\n'.join(out)


TABLES = (('4', table_2), ('S10', table_5), ('S6', table_11), ('S7', table_12), ('S14', table_18),
          ('S15', table_19), ('S16', table_20), ('S17', table_21), ('S18', table_22))


def check():
    bad = 0
    for lang in ('ru', 'en'):
        text = ''.join(open(os.path.join(ROOT, 'paper', 'src', '%s_%s.md' % (doc, lang)), encoding='utf-8').read()
                       for doc in ('queens', 'supplement'))
        for name, fn in TABLES:
            ok = fn(lang) in text
            bad += not ok
            print('%s, таблица %-3s %s' % (lang, name, 'совпадает с данными' if ok else 'НЕ СОВПАДАЕТ'))
    # те же пять строк в черновике для OEIS
    draft = os.path.join(ROOT, 'range_counts', 'OEIS_DRAFT.md')
    if os.path.exists(draft):
        text = re.sub(r'\s+', ' ', open(draft, encoding='utf-8').read())
        for d, h in ((1, 2), (1, 3), (1, 4), (2, 3), (2, 4)):
            ok = ', '.join(str(v) for v in sequence(d, h)) in text
            bad += not ok
            print('черновик OEIS, диагоналей %d, h = %d: %s' % (d, h, 'совпадает' if ok else 'НЕ СОВПАДАЕТ'))
    # значения, набранные в тексте вручную
    for lang in ('ru', 'en'):
        text = open(os.path.join(ROOT, 'paper', 'src', 'queens_%s.md' % lang), encoding='utf-8').read()
        for n in (22, 23, 24):
            ok = big(A[n], lang).strip('$') in text
            bad += not ok
            print('%s, a(%d) в тексте: %s' % (lang, n, 'совпадает с a099152/b099152.txt' if ok else 'НЕ СОВПАДАЕТ'))
    print('расхождений: %d' % bad)
    return bad


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'print':
        for name, fn in TABLES:
            print('таблица %s\n%s\n' % (name, fn(sys.argv[2])))
    else:
        sys.exit(1 if check() else 0)
