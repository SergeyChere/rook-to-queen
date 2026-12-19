"""Таблицы статьи, которые считаются из данных: 2, 5, 11 и 12.

    python3 paper/tables.py          проверить, что таблицы в paper/src/queens_{ru,en}.md совпадают с данными
    python3 paper/tables.py print ru напечатать таблицы в разметке исходного текста (ru или en)

Источники: count/range_all.txt (числа T(n, h)) и count/b099152.txt (члены A099152).
Таблица 5 считается с показателем роста из препринта Oakwood (2026), 26 знаков.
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
for line in open(os.path.join(ROOT, 'count', 'range_all.txt')):
    if line.startswith('#') or not line.strip():
        continue
    d, n, h, v = map(int, line.split()[:4])
    T[(d, n, h)] = v

A = {}
for line in open(os.path.join(ROOT, 'count', 'b099152.txt')):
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


TABLES = (('2', table_2), ('5', table_5), ('11', table_11), ('12', table_12))


def check():
    bad = 0
    for lang in ('ru', 'en'):
        text = open(os.path.join(ROOT, 'paper', 'src', 'queens_%s.md' % lang), encoding='utf-8').read()
        for name, fn in TABLES:
            ok = fn(lang) in text
            bad += not ok
            print('%s, таблица %-2s %s' % (lang, name, 'совпадает с данными' if ok else 'НЕ СОВПАДАЕТ'))
    # те же пять строк в черновике для OEIS
    draft = os.path.join(ROOT, 'count', 'OEIS_RANGE_DRAFT.md')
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
            print('%s, a(%d) в тексте: %s' % (lang, n, 'совпадает с count/b099152.txt' if ok else 'НЕ СОВПАДАЕТ'))
    print('расхождений: %d' % bad)
    return bad


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'print':
        for name, fn in TABLES:
            print('таблица %s\n%s\n' % (name, fn(sys.argv[2])))
    else:
        sys.exit(1 if check() else 0)
