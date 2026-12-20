#!/usr/bin/env python3
"""Вторая проверка чисел T(n, h) из ../range_all.txt двумя программами, написанными заново
(полная перепроверка 20.12.2026): trange.c (динамика по строкам) и brute.c (перебор с возвратом).

    python3 check_range.py small      все n <= 14, точный счёт: около 9 минут на двух ядрах
    python3 check_range.py big        n от 15 до 22, сравнение по модулю 2^64: около 40 минут, до 4,5 ГБ памяти
    python3 check_range.py big 23     то же вместе с n = 23 (нужно больше 8 ГБ памяти; эти два значения
                                      проверяет и check_dense.py, которому хватает 3,2 ГБ)

n <= 14: при h <= 4 динамика в 128 битах, иначе перебор. n >= 15: динамика, значения по модулю 2^64.
Программы собираются здесь же (нужен gcc с OpenMP).  Код выхода 0 — расхождений нет.
"""
import math
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
stage = sys.argv[1] if len(sys.argv) > 1 else 'small'
nmax = int(sys.argv[2]) if len(sys.argv) > 2 else 22
cc = os.environ.get('CC', 'gcc')
for out, src, extra in (('trange', 'trange.c', []), ('trange_exact', 'trange.c', ['-DEXACT']), ('brute', 'brute.c', [])):
    subprocess.run([cc, '-O3', '-march=native', '-fopenmp'] + extra + ['-o', os.path.join(HERE, out), os.path.join(HERE, src)], check=True)

rows = []
for line in open(os.path.join(HERE, '..', 'range_all.txt'), encoding='utf-8'):
    if line.startswith('#') or not line.strip():
        continue
    d, n, h, t = line.split()
    rows.append((int(d), int(n), int(h), int(t)))


def run(prog, n, h, d, threads=None):
    cmd = [os.path.join(HERE, prog), str(n), str(h), str(d)] + ([str(threads)] if threads else [])
    return subprocess.run(cmd, capture_output=True, text=True)


ok = bad = skipped = 0
t00 = time.time()
for d, n, h, t in rows:
    if (stage == 'small') != (n <= 14):
        continue
    t0 = time.time()
    if h == 0:
        good, how = (t == math.factorial(n)), 'n!'
    elif n <= 14 and h <= 4:
        good, how = (int(run('trange_exact', n, h, d, 2).stdout.split()[3]) == t), 'динамика, точно'
    elif n <= 14:
        good, how = (int(run('brute', n, h, d).stdout.split()[3]) == t), 'перебор'
    elif n > nmax:
        print('пропущено   dirs=%d n=%d h=%d: нужно больше памяти (запустите: check_range.py big %d)' % (d, n, h, n), flush=True)
        skipped += 1
        continue
    else:
        r = run('trange', n, h, d, 2)
        out = r.stdout.split()
        if len(out) < 4:
            print('НЕ ПОСЧИТАНО dirs=%d n=%d h=%d: %s' % (d, n, h, r.stderr.strip()), flush=True)
            bad += 1
            continue
        good, how = (int(out[3]) == t % (1 << 64)), 'динамика по модулю 2^64, %s' % out[5]
    ok += good
    bad += not good
    if not good or n >= 13:
        print('%s dirs=%d n=%d h=%d T=%d [%s, %.0f с]' % ('совпало    ' if good else 'РАСХОЖДЕНИЕ', d, n, h, t, how, time.time() - t0), flush=True)
print('ИТОГ %s: совпало %d, расхождений %d, пропущено %d, время %.0f с' % (stage, ok, bad, skipped, time.time() - t00), flush=True)
sys.exit(1 if bad else 0)
