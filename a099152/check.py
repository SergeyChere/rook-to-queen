#!/usr/bin/env python3
"""Quick check of the A099152 program and of the stored results (about 40 seconds on two cores).

    python3 a099152/check.py          the program is run for n <= 20
    python3 a099152/check.py 22       ... for n <= 22 (about 10 minutes on two cores, up to 3 GB of memory)

Every check prints PASS or FAIL; the exit code is 0 when all of them pass.
  1. sqcount.c reproduces the terms a(1)..a(N) of b099152.txt (the OEIS entry has a(0)..a(22));
  2. its partial sums agree with an exhaustive enumeration of all placements (brute_sums.c), n = 4..11;
  3. a(n) mod 4 from an independent count of the placements symmetric under transposition and under
     the half-turn (sym_mod4.c) agrees with b099152.txt for n <= N; the stored table sym_mod4.txt
     (computed up to n = 24) agrees as well;
  4. the stored partial sums results/result_22.txt, result_23.txt, result_24.txt (252, 290 and 328
     sums) add up to a(22), a(23), a(24) of b099152.txt;
  5. the logs of the separately written program of Meta AI (recount_meta_ai/) give the same partial
     sums for n = 22, 23 and 24.
Needs gcc with OpenMP and Python 3. The programs are built and run in a temporary folder.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
N = int(sys.argv[1]) if len(sys.argv) > 1 else 20
SUM = re.compile(r'^SUM j=(\d+) s=(\d+) (\d+) (\d+)', re.M)

A = {}
for line in open(os.path.join(HERE, 'b099152.txt')):
    p = line.split()
    if len(p) == 2 and p[0].isdigit():
        A[int(p[0])] = int(p[1])

passed = []


def report(name, ok, detail=''):
    passed.append(ok)
    print('%s  %s%s' % ('PASS' if ok else 'FAIL', name, '  (%s)' % detail if detail else ''))
    sys.stdout.flush()


def sums(text):
    """{(j, s): (A, B)} from the lines "SUM j=… s=… A B"; entries with A = B = 0 are dropped."""
    return {(int(j), int(s)): (int(a), int(b)) for j, s, a, b in SUM.findall(text) if int(a) or int(b)}


def run(cmd):
    return subprocess.run(cmd, check=True, capture_output=True, text=True).stdout


tmp = tempfile.mkdtemp(prefix='a099152_check_')
try:
    def build(src, omp=False):
        out = os.path.join(tmp, os.path.splitext(os.path.basename(src))[0])
        subprocess.run(['gcc', '-O3', '-march=native'] + (['-fopenmp'] if omp else []) +
                       ['-o', out, os.path.join(HERE, src)], check=True)
        return out

    sqcount, brute, symmod4 = build('sqcount.c', omp=True), build('brute_sums.c'), build('sym_mod4.c')

    # 1 and 2: the program against the known terms and against exhaustive enumeration
    got, part_ok, part_n = {}, True, []
    for n in range(1, N + 1):
        work = os.path.join(tmp, 'work%d' % n)
        run([sqcount, str(n), work, '2'])
        text = open(os.path.join(work, 'result_%d.txt' % n)).read()
        m = re.search(r'RESULT n=%d a\(n\)=(\d+)' % n, text)
        got[n] = int(m.group(1)) if m else None
        if 4 <= n <= 11:
            part_ok &= sums(text) == sums(run([brute, str(n)]))
            part_n.append(n)
        shutil.rmtree(work)
    bad = [n for n in got if got[n] != A[n]]
    report('sqcount.c reproduces a(1)..a(%d) of b099152.txt' % N, not bad, 'differ at n = %s' % bad if bad else '')
    report('partial sums agree with exhaustive enumeration (brute_sums.c), n = %d..%d' % (part_n[0], part_n[-1]),
           part_ok)

    # 3: a(n) mod 4 from symmetric placements
    pat = re.compile(r'n=(\d+) .*a\(n\) mod 4 = (\d)')
    mod = {int(n): int(r) for n, r in pat.findall(run([symmod4, str(N)]))}
    bad = [n for n in mod if mod[n] != A[n] % 4]
    report('a(n) mod 4 from symmetric placements (sym_mod4.c) agrees, n = 1..%d' % N,
           sorted(mod) == list(range(1, N + 1)) and not bad, 'differ at n = %s' % bad if bad else '')
    stored = {int(n): int(r) for n, r in pat.findall(open(os.path.join(HERE, 'sym_mod4.txt')).read())}
    bad = [n for n in stored if stored[n] != A[n] % 4]
    report('stored table sym_mod4.txt agrees with b099152.txt, n = 1..%d' % max(stored), not bad,
           'differ at n = %s' % bad if bad else '')

    # 4: stored partial sums of the long runs
    for n, count in ((22, 252), (23, 290), (24, 328)):
        text = open(os.path.join(HERE, 'results', 'result_%d.txt' % n)).read()
        lines = SUM.findall(text)
        total = sum(int(a) + int(b) for _, _, a, b in lines)
        m = re.search(r'RESULT n=%d a\(n\)=(\d+)' % n, text)
        ok = len(lines) == count and total == A[n] and m is not None and int(m.group(1)) == A[n]
        report('results/result_%d.txt: %d partial sums add up to a(%d) = %d' % (n, len(lines), n, A[n]), ok)

    # 5: the separately written program of Meta AI
    out = run([sys.executable, os.path.join(HERE, 'recount_meta_ai', 'compare.py')])
    report('Meta AI logs, n = 21..23: same partial sums (recount_meta_ai/compare.py)',
            re.search(r'^discrepancies: 0$', out, re.M) is not None)
    out = subprocess.run([sys.executable, os.path.join(HERE, 'recount_meta_ai', 'a24', 'compare24.py')],
                         capture_output=True, text=True)
    m = re.search(r'Meta AI (\d+), ours (\d+); discrepancies (\d+)', out.stdout)
    report('Meta AI log, n = 24: same 328 partial sums (recount_meta_ai/a24/compare24.py)',
           out.returncode == 0 and m is not None and m.group(1) == m.group(2) == '328' and m.group(3) == '0')
finally:
    shutil.rmtree(tmp, ignore_errors=True)

print('%d of %d checks passed' % (sum(passed), len(passed)))
sys.exit(0 if all(passed) else 1)
