#!/usr/bin/env python3
"""Recomputation of all numbers of Section 7 of the paper and of Sections S1.2, S6 of the Supplement (armies of rooks
and bishops) and comparison with the repository.

Run from the repository root (or from any folder; any path to the script works):

  python3 armies/recompute.py quick     # 2-5 minutes: build, small boards, the reduction, one series of random boards
  python3 armies/recompute.py counts    # the empty board up to n = 11, semi-bishops, bishops of range h, one bishop
  python3 armies/recompute.py random    # random boards n = 12, 16, 20, 24: bishops and semi-bishops
  python3 armies/recompute.py big       # random boards n = 28 and 32
  python3 armies/recompute.py all       # quick, counts, random and big in a row
  python3 armies/recompute.py compare   # only compare what is already in the output folder

Options:
  --threads N   how many cores to use (all by default)
  --out FOLDER  where to write (armies/recheck by default)

Everything computed is written to the output folder; the files of the repository are not changed. Finished files in the
output folder are not recomputed, so an interrupted run can be continued with the same command; to start again,
delete the folder. The compiler is taken from the variable CC (gcc by default). The result is printed at the end and
saved in report.txt in the output folder.

What is compared. Exact numbers (counting tables, answers on random boards, outcomes of the cheap checks, thresholds,
shares of invisible boards, the log of the check of the reduction) must agree to the last digit. The number of solver
conflicts agrees only with the same versions of python-sat (CaDiCaL 1.5.3) and OR-Tools as given in
requirements.txt; with other versions it is marked as "differs", not as an error. The running time is not
compared.
"""
import argparse
import csv
import os
import re
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARM = os.path.join(ROOT, 'armies')
CNT = os.path.join(ARM, 'count')
RND = os.path.join(ARM, 'random')
PY = sys.executable
CC = os.environ.get('CC', 'gcc')

REPORT = []          # (state, what, details); state: 'ok', 'diff', 'warn', 'skip'
COMPUTE = True       # False in the mode compare
OUT = THREADS = None


def say(msg=''):
    print(msg, flush=True)


def rel(path):
    return os.path.relpath(path, os.getcwd())


def note(state, what, detail=''):
    REPORT.append((state, what, detail))
    word = {'ok': 'agree', 'diff': 'DISCREPANCY', 'warn': 'differs', 'skip': 'not computed'}[state]
    say(f'  [{word}] {what}' + (f' — {detail}' if detail else ''))


def run(cmd, out=None, env=None):
    """Show and run a command; the output goes to the file out (first to a temporary file, then renamed)."""
    shown = ['python3' if c == PY else rel(c) if os.path.isabs(c) else c for c in cmd]
    say('  $ ' + ' '.join(shown) + (f' > {rel(out)}' if out else ''))
    e = dict(os.environ)
    e.update(env or {})
    t0 = time.time()
    if out:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out + '.tmp', 'w', encoding='utf-8') as f:
            subprocess.run(cmd, stdout=f, check=True, env=e)
        os.replace(out + '.tmp', out)
    else:
        subprocess.run(cmd, check=True, env=e)
    dt = time.time() - t0
    if dt > 20:
        say(f'    ({dt / 60:.1f} min)')
    return dt


def parallel(jobs):
    """Run independent single-threaded commands (command, output file) on all cores at once."""
    from concurrent.futures import ThreadPoolExecutor
    if not jobs:
        return
    with ThreadPoolExecutor(max_workers=THREADS) as ex:
        for f in [ex.submit(run, cmd, out) for cmd, out in jobs]:
            f.result()


def need(path):
    """Whether a file must be computed: yes if it does not exist and we are not in the mode compare."""
    if os.path.exists(path):
        return False
    return COMPUTE


# ---------------------------------------------------------------- building the C programs

def build():
    b = os.path.join(OUT, 'bin')
    os.makedirs(b, exist_ok=True)
    progs = (('armies', ['-O3', '-march=native', '-fopenmp']), ('semi', ['-O3', '-march=native', '-fopenmp']),
             ('brute', ['-O2']), ('brute_range', ['-O2']))
    for name, flags in progs:
        exe = os.path.join(b, name)
        src = os.path.join(CNT, name + '.c')
        if os.path.exists(exe) and os.path.getmtime(exe) >= os.path.getmtime(src):
            continue
        try:
            run([CC, *flags, '-o', exe, src])
        except subprocess.CalledProcessError:
            if '-march=native' not in flags:
                raise
            say('    the compiler did not accept -march=native, building without it')
            try:
                run([CC, *[f for f in flags if f != '-march=native'], '-o', exe, src])
            except subprocess.CalledProcessError:
                say('Could not build the program with OpenMP. On macOS install gcc (brew install gcc) and run\n'
                    'like this: CC=gcc-14 python3 armies/recompute.py ... (the version number is the one brew installed).')
                sys.exit(1)
    return b


# ---------------------------------------------------------------- comparisons

def lines(path, kinds):
    return sorted(' '.join(l.split()) for l in open(path, encoding='utf-8') if l.split() and l.split()[0] in kinds)


def nonzero_T(path):
    d = {}
    for l in open(path, encoding='utf-8'):
        p = l.split()
        if p and p[0] == 'T' and int(p[4]):
            d[(int(p[1]), int(p[2]), int(p[3]))] = int(p[4])
    return d


NUM = re.compile(r'[-+]?\d+(?:\.\d+)?')


def same_text(new, ref, tol=0.0, drop=None):
    """Compare two texts line by line. tol is the tolerance for numbers with a point; drop is what to cut from the lines (time)."""
    a = [l.rstrip() for l in open(new, encoding='utf-8')]
    b = [l.rstrip() for l in open(ref, encoding='utf-8')]
    if drop:
        a = [re.sub(drop, '', l) for l in a]
        b = [re.sub(drop, '', l) for l in b]
    if len(a) != len(b):
        return False, f'lines {len(a)} against {len(b)}'
    for x, y in zip(a, b):
        if x == y:
            continue
        if tol and NUM.sub('#', x) == NUM.sub('#', y):
            nx, ny = NUM.findall(x), NUM.findall(y)
            if all(u == v or ('.' in u and abs(float(u) - float(v)) <= tol) for u, v in zip(nx, ny)):
                continue
        return False, f'first difference: "{x[:90]}" against "{y[:90]}"'
    return True, ''


def compare_tables(kind, files, refdir, kinds=('T', 'W')):
    """files is a list (n or name, path in the output folder); refdir is the repository folder with the same names."""
    done = [(k, p) for k, p in files if os.path.exists(p)]
    if not done:
        note('skip', kind)
        return
    bad = []
    for k, p in done:
        ref = os.path.join(refdir, os.path.basename(p))
        if lines(p, kinds) != lines(ref, kinds):
            bad.append(str(k))
    keys = [str(k) for k, _ in done]
    what = f'{kind} ({keys[0]} … {keys[-1]}; tables: {len(done)})' if len(done) > 1 else f'{kind} ({keys[0]})'
    note('ok' if not bad else 'diff', what, 'do not agree: ' + ', '.join(bad) if bad else '')


EXACT = ('n', 'b', 'open', 'sat', 'rook_match', 'bishop_match', 'sep', 'lp')


def compare_boards(what, newdir, refdir):
    files = sorted(f for f in os.listdir(newdir) if f.endswith('.csv')) if os.path.isdir(newdir) else []
    if not files:
        note('skip', what)
        return
    boards = both = cdiff = 0
    bad = []
    for f in files:
        new = {(r['phase'], r['p'], r['idx']): r for r in csv.DictReader(open(os.path.join(newdir, f)))}
        ref = {(r['phase'], r['p'], r['idx']): r for r in csv.DictReader(open(os.path.join(refdir, f)))}
        if set(new) != set(ref):
            bad.append(f'{f}: a different set of boards ({len(set(new) - set(ref))} extra, {len(set(ref) - set(new))} missing)')
            continue
        boards += len(ref)
        wrong = [k for k in ref if any(new[k][c] != ref[k][c] for c in EXACT)]
        if wrong:
            bad.append(f'{f}: {len(wrong)} boards, for example {wrong[0]}')
        # the work of the solver is comparable only on boards that pass both cheap checks
        run_both = [k for k in ref if ref[k]['sep'] == '1' and ref[k]['lp'] == '1']
        both += len(run_both)
        cdiff += sum(1 for k in run_both if (new[k]['conflicts'], new[k]['limit']) != (ref[k]['conflicts'], ref[k]['limit']))
    note('ok' if not bad else 'diff', f'{what}: answers and outcomes of the checks (boards: {boards}, files: {len(files)})',
         '; '.join(bad))
    note('ok' if not cdiff else 'warn', f'{what}: number of CaDiCaL conflicts on the boards that pass both checks (boards: {both})',
         f'differs on {cdiff} (another version of python-sat?)' if cdiff else '')


EXACT_S = ('pstar', 'boards', 'unsolvable', 'by_sep', 'by_lp', 'invisible', 'inv_share', 'solver_runs',
           'open_median', 'boards_total')
# The column limit of the summary is not compared: in the pairs (20, 1) and (24, 2) of the archive the solver was also called on boards that
# counting rejects (they were computed before the second change of the order of the checks, see run.py), and there the limit was
# exhausted on 6 boards; now the solver is not called on them. The limit on comparable boards is compared by compare_boards.
SOLVER_S = ('conf_median', 'conf_max', 'conf_median_unsolvable')


def compare_summary(what, new, ref):
    if not os.path.exists(new):
        note('skip', what)
        return
    a = {(r['n'], r['b']): r for r in csv.DictReader(open(new))}
    b = {(r['n'], r['b']): r for r in csv.DictReader(open(ref))}
    missing = [k for k in a if k not in b]
    bad = [k for k in a if k in b and any(a[k][c] != b[k][c] for c in EXACT_S)]
    sol = [k for k in a if k in b and any(a[k][c] != b[k][c] for c in SOLVER_S)]
    pairs = ', '.join(f'({n}, {bb})' for n, bb in (bad + missing)[:6])
    note('ok' if not bad and not missing else 'diff', f'{what}: thresholds and invisible boards (pairs (n, b): {len(a)})', pairs)
    note('ok' if not sol else 'warn', f'{what}: medians of the number of conflicts', f'differ in {len(sol)} pairs' if sol else '')


# ---------------------------------------------------------------- stages

def step_reduction():
    say('\nThe reduction from 3-SAT (Theorem 5), the algorithm of Proposition 4, the example (x) ∧ (¬x)')
    log = os.path.join(OUT, 'army_verify.log')
    if need(log):
        run([PY, os.path.join(ROOT, 'worst_case', 'army_reduction.py'), 'verify', log], out=os.path.join(OUT, 'army_verify.stdout'))
    if os.path.exists(log):
        ok, d = same_text(log, os.path.join(ROOT, 'worst_case', 'army_verify.log'))
        note('ok' if ok else 'diff', 'log of the check of the reduction (Table S3)', d)
    else:
        note('skip', 'log of the check of the reduction')


def step_counts(nmax_armies, nmax_brute, nmax_semi, range_ns, analyze):
    b = build() if COMPUTE else os.path.join(OUT, 'bin')
    res = os.path.join(OUT, 'count', 'results')
    semi = os.path.join(OUT, 'count', 'results_semi')
    rng = os.path.join(OUT, 'count', 'results_range')
    env = {'OMP_NUM_THREADS': str(THREADS)}
    say(f'\nThe empty board: all compositions of rooks and bishops for n ≤ {nmax_armies} (armies.c)')
    files = []
    for n in range(1, nmax_armies + 1):
        p = os.path.join(res, f'armies_{n}.txt')
        if need(p):
            run([os.path.join(b, 'armies'), str(n)], out=p, env=env)
        files.append((n, p))
    compare_tables('tables of armies.c', files, os.path.join(CNT, 'results'))
    say(f'\nThe second program: search over squares for n ≤ {nmax_brute} (brute.c)')
    files = []
    for n in range(1, nmax_brute + 1):
        p = os.path.join(res, f'brute_{n}.txt')
        if need(p):
            run([os.path.join(b, 'brute'), str(n)], out=p)
        files.append((n, p))
    compare_tables('tables of brute.c', files, os.path.join(CNT, 'results'), kinds=('T',))
    pairs = [(n, p) for n, p in files if os.path.exists(p) and os.path.exists(os.path.join(res, f'armies_{n}.txt'))]
    if pairs:
        bad = [n for n, p in pairs if nonzero_T(p) != nonzero_T(os.path.join(res, f'armies_{n}.txt'))]
        note('ok' if not bad else 'diff', f'brute.c against armies.c, n = 1 … {pairs[-1][0]}',
             'do not agree for n = ' + ', '.join(map(str, bad)) if bad else '')
    say(f'\nSemi-bishops for n ≤ {nmax_semi} (semi.c)')
    files = []
    for n in range(1, nmax_semi + 1):
        p = os.path.join(semi, f'semi_{n}.txt')
        if need(p):
            run([os.path.join(b, 'semi'), str(n)], out=p, env=env)
        files.append((n, p))
    compare_tables('tables of semi.c', files, os.path.join(CNT, 'results_semi'), kinds=('T',))
    say(f'\nBishops of range h, the main slice for n = {", ".join(map(str, range_ns))} (brute_range.c)')
    files, jobs = [], []
    for n in range_ns:
        for d in (1, 2):
            for h in range(1, n):
                p = os.path.join(rng, f'range_n{n}_d{d}_h{h}.txt')
                if need(p):
                    jobs.append(([os.path.join(b, 'brute_range'), str(n), str(d), str(h), '1'], p))
                files.append((f'n{n} d{d} h{h}', p))
    parallel(jobs)                     # the program is single-threaded: the runs go on all cores at once
    compare_tables('tables of brute_range.c', files, os.path.join(CNT, 'results_range'), kinds=('T',))
    if not analyze:
        return
    say('\nChecks of the tables: edges against the OEIS, colour symmetry, two programs, semi-bishops and range h')
    a = os.path.join(res, 'analysis.md')
    if COMPUTE:
        run([PY, os.path.join(CNT, 'analyze.py'), res], out=a)
    if os.path.exists(a):
        txt = open(a, encoding='utf-8').read()
        note('ok' if 'All checks passed.' in txt else 'diff', 'analyze.py on the recomputed tables',
             '' if 'All checks passed.' in txt else 'see ' + rel(a))
    w = os.path.join(OUT, 'count', 'results_weak.md')
    if COMPUTE and os.path.isdir(semi) and os.path.isdir(rng):
        run([PY, os.path.join(CNT, 'analyze_weak.py'), os.path.join(OUT, 'count')], out=w)
    if os.path.exists(w):
        ok, d = same_text(w, os.path.join(CNT, 'results_weak.md'))
        note('ok' if ok else 'diff', 'analyze_weak.py: checks and slices for semi-bishops and range h', d)
    say('\nOne bishop: the exact formula (Proposition 5) and the share for large n (one_bishop.py, about two minutes)')
    o = os.path.join(res, 'one_bishop.txt')
    if need(o) and os.path.exists(os.path.join(res, f'armies_{nmax_armies}.txt')):
        run([PY, os.path.join(CNT, 'one_bishop.py'), res], out=o)
    if os.path.exists(o):
        ok, d = same_text(o, os.path.join(CNT, 'results', 'one_bishop.txt'), tol=2e-6)
        note('ok' if ok else 'diff', 'formula for one bishop and the shares M(n, 1)/(n·n!)', d)
    else:
        note('skip', 'formula for one bishop')


def step_random(name, sizes, extra, env, ref_summary, cpsat=None):
    d = os.path.join(OUT, 'random', name)
    if COMPUTE:
        run([PY, os.path.join(RND, 'run.py'), d, str(THREADS), sizes, *extra], env=env)
    compare_boards(f'random boards, {name}', d, os.path.join(RND, name))
    s = os.path.join(OUT, 'random', os.path.basename(ref_summary))
    if COMPUTE and os.path.isdir(d):
        run([PY, os.path.join(RND, 'summarize.py'), d, s], out=s + '.md')
    compare_summary(f'summary {os.path.basename(ref_summary)}', s, ref_summary)
    if cpsat:
        csizes, cref = cpsat
        c = os.path.join(OUT, 'random', os.path.basename(cref))
        if COMPUTE and os.path.isdir(d):
            run([PY, os.path.join(RND, 'cpsat_compare.py'), d, csizes, c], out=c + '.stdout')
        if os.path.exists(c):
            new = [l for l in open(c, encoding='utf-8')]
            ref = {l.split(':')[0]: l for l in open(cref, encoding='utf-8')}
            cut = r'; CP-SAT time.*'
            bad = [l.split(':')[0] for l in new if re.sub(cut, '', ref.get(l.split(':')[0], '')).strip() != re.sub(cut, '', l).strip()]
            note('ok' if not bad else 'warn', f'CP-SAT on the same boards, ignoring time (lines: {len(new)})',
                 'differ: ' + '; '.join(bad) if bad else '')


def stage_quick():
    say('=== quick: the quick check ===')
    step_reduction()
    step_counts(nmax_armies=9, nmax_brute=7, nmax_semi=8, range_ns=(6,), analyze=False)
    say('\nRandom boards: one series, n = 12, compositions b = 0, 6, 12')
    step_random('data', '12', [], {'ARMY_COMPS': 'edges+half'}, os.path.join(RND, 'summary.csv'),
                cpsat=('12', os.path.join(RND, 'cpsat_compare.txt')))
    say('\nTables of the paper against the data of the repository (paper/tables.py)')
    t = os.path.join(OUT, 'paper_tables.txt')
    if COMPUTE:
        run([PY, os.path.join(ROOT, 'paper', 'tables.py')], out=t)
    if os.path.exists(t):
        ok = 'discrepancies: 0' in open(t, encoding='utf-8').read()
        note('ok' if ok else 'diff', 'Table 4 of the paper and Tables S6, S7, S10, S14–S18 agree with the data', '' if ok else 'see ' + rel(t))


def stage_counts():
    say('=== counts: the empty board ===')
    step_counts(nmax_armies=11, nmax_brute=8, nmax_semi=10, range_ns=(6, 7, 8), analyze=True)


def stage_random():
    say('=== random: random boards n = 12, 16, 20, 24 ===')
    say('\nBishops, nine compositions')
    step_random('data', '12,16,20,24', [], {}, os.path.join(RND, 'summary.csv'),
                cpsat=('12,16,20,24', os.path.join(RND, 'cpsat_compare.txt')))
    b = os.path.join(OUT, 'random', 'compare_b0_b1.txt')
    if COMPUTE and all(os.path.exists(os.path.join(OUT, 'random', 'data', f'n{n}_b{x}.csv')) for n in (12, 16, 20, 24) for x in (0, 1)):
        run([PY, os.path.join(RND, 'compare_b0_b1.py'), os.path.join(OUT, 'random', 'data')], out=b)
    if os.path.exists(b):
        ok, d = same_text(b, os.path.join(RND, 'compare_b0_b1.txt'))
        note('ok' if ok else 'diff', 'one bishop against rooks alone on 6060 common boards', d)
    say('\nSemi-bishops, the same boards')
    step_random('data_semi', '12,16,20,24', ['one_dir'], {}, os.path.join(RND, 'summary_semi.csv'))


def stage_big():
    say('=== big: random boards n = 28 and 32 ===')
    step_random('data_big', '28,32', [], {'ARMY_NFINE': '40', 'ARMY_COMPS': 'edges+half'},
                os.path.join(RND, 'summary_big.csv'), cpsat=('28,32', os.path.join(RND, 'cpsat_compare_big.txt')))


def main():
    global COMPUTE, OUT, THREADS
    ap = argparse.ArgumentParser(description='Recomputation of armies of rooks and bishops and comparison with the repository')
    ap.add_argument('stage', choices=['quick', 'counts', 'random', 'big', 'all', 'compare'])
    ap.add_argument('--threads', type=int, default=os.cpu_count() or 2)
    ap.add_argument('--out', default=os.path.join(ARM, 'recheck'))
    a = ap.parse_args()
    OUT, THREADS = os.path.abspath(a.out), max(1, a.threads)
    COMPUTE = a.stage != 'compare'
    os.makedirs(OUT, exist_ok=True)
    t0 = time.time()
    say(f'Output folder: {rel(OUT)}; cores: {THREADS}; Python: {sys.version.split()[0]}; compiler: {CC}')
    stages = {'quick': [stage_quick], 'counts': [stage_counts], 'random': [stage_random], 'big': [stage_big],
              'all': [stage_quick, stage_counts, stage_random, stage_big],
              'compare': [stage_quick, stage_counts, stage_random, stage_big]}[a.stage]
    try:
        for st in stages:
            st()
            say()
    except subprocess.CalledProcessError as e:
        say(f'\nThe command ended with an error (code {e.returncode}): {" ".join(map(str, e.cmd))}')
        say('The error message is printed above. What was computed is saved; after fixing, run the same command.')
        sys.exit(2)
    # result
    seen, uniq = set(), []
    for r in REPORT:                                 # one line per check: the latest one
        key = r[1]
        if key in seen:
            uniq = [u for u in uniq if u[1] != key]
        seen.add(key)
        uniq.append(r)
    cnt = {k: sum(1 for r in uniq if r[0] == k) for k in ('ok', 'diff', 'warn', 'skip')}
    out = [f'Result ({a.stage}, {time.strftime("%Y-%m-%d %H:%M")}, {(time.time() - t0) / 60:.1f} min): '
           f'agree {cnt["ok"]}, discrepancies {cnt["diff"]}, solver work differs {cnt["warn"]}, '
           f'not computed {cnt["skip"]}']
    for state, what, detail in uniq:
        word = {'ok': 'agree', 'diff': 'DISCREPANCY', 'warn': 'differs', 'skip': 'not computed'}[state]
        out.append(f'  [{word}] {what}' + (f' — {detail}' if detail else ''))
    say('\n'.join(out))
    with open(os.path.join(OUT, 'report.txt'), 'a', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n\n')
    sys.exit(1 if cnt['diff'] else 0)


if __name__ == '__main__':
    main()
