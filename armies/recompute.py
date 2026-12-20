#!/usr/bin/env python3
"""Пересчёт всех чисел раздела 7 статьи и разделов S1.2, S6 дополнительных материалов (армии из ладей
и слонов) и сверка с репозиторием.

Запуск из корня репозитория (или из любой папки, путь к скрипту — любой):

  python3 armies/recompute.py quick     # 2–5 минут: сборка, малые доски, сведение, одна серия случайных досок
  python3 armies/recompute.py counts    # пустая доска до n = 11, полуслоны, слоны дальности h, один слон
  python3 armies/recompute.py random    # случайные доски n = 12, 16, 20, 24: слоны и полуслоны
  python3 armies/recompute.py big       # случайные доски n = 28 и 32
  python3 armies/recompute.py all       # quick, counts, random и big подряд
  python3 armies/recompute.py compare   # только сверка того, что уже лежит в папке вывода

Параметры:
  --threads N   сколько ядер занять (по умолчанию все)
  --out ПАПКА   куда писать (по умолчанию armies/recheck)

Всё посчитанное пишется в папку вывода; файлы репозитория не меняются. Готовые файлы в папке вывода не
пересчитываются, поэтому прерванный запуск можно продолжить той же командой; чтобы начать заново,
удалите папку. Компилятор берётся из переменной CC (по умолчанию gcc). Итог печатается в конце и
сохраняется в report.txt в папке вывода.

Что сверяется. Точные числа (таблицы счёта, ответы на случайных досках, исходы дешёвых проверок, пороги,
доли невидимых досок, журнал проверки сведения) должны совпасть до знака. Число конфликтов решателей
совпадает только при тех же версиях python-sat (CaDiCaL 1.5.3) и OR-Tools, что указаны в
requirements.txt; при других версиях оно отмечается как «отличается», а не как ошибка. Время счёта не
сверяется.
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

REPORT = []          # (состояние, что, подробности); состояние: 'ok', 'diff', 'warn', 'skip'
COMPUTE = True       # False в режиме compare
OUT = THREADS = None


def say(msg=''):
    print(msg, flush=True)


def rel(path):
    return os.path.relpath(path, os.getcwd())


def note(state, what, detail=''):
    REPORT.append((state, what, detail))
    word = {'ok': 'совпало', 'diff': 'РАСХОЖДЕНИЕ', 'warn': 'отличается', 'skip': 'не посчитано'}[state]
    say(f'  [{word}] {what}' + (f' — {detail}' if detail else ''))


def run(cmd, out=None, env=None):
    """Показать и выполнить команду; вывод — в файл out (сначала во временный, потом переименовать)."""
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
        say(f'    ({dt / 60:.1f} мин)')
    return dt


def parallel(jobs):
    """Выполнить независимые однопоточные команды (команда, файл вывода) на всех ядрах сразу."""
    from concurrent.futures import ThreadPoolExecutor
    if not jobs:
        return
    with ThreadPoolExecutor(max_workers=THREADS) as ex:
        for f in [ex.submit(run, cmd, out) for cmd, out in jobs]:
            f.result()


def need(path):
    """Нужно ли считать файл: да, если его нет и мы не в режиме compare."""
    if os.path.exists(path):
        return False
    return COMPUTE


# ---------------------------------------------------------------- сборка программ на C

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
            say('    компилятор не принял -march=native, собираю без него')
            try:
                run([CC, *[f for f in flags if f != '-march=native'], '-o', exe, src])
            except subprocess.CalledProcessError:
                say('Не удалось собрать программу с OpenMP. На macOS поставьте gcc (brew install gcc) и запустите\n'
                    'так: CC=gcc-14 python3 armies/recompute.py ... (номер версии — тот, что поставил brew).')
                sys.exit(1)
    return b


# ---------------------------------------------------------------- сравнения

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
    """Сравнить два текста по строкам. tol — допуск для чисел с точкой; drop — что вырезать из строк (время)."""
    a = [l.rstrip() for l in open(new, encoding='utf-8')]
    b = [l.rstrip() for l in open(ref, encoding='utf-8')]
    if drop:
        a = [re.sub(drop, '', l) for l in a]
        b = [re.sub(drop, '', l) for l in b]
    if len(a) != len(b):
        return False, f'строк {len(a)} против {len(b)}'
    for x, y in zip(a, b):
        if x == y:
            continue
        if tol and NUM.sub('#', x) == NUM.sub('#', y):
            nx, ny = NUM.findall(x), NUM.findall(y)
            if all(u == v or ('.' in u and abs(float(u) - float(v)) <= tol) for u, v in zip(nx, ny)):
                continue
        return False, f'первая разница: «{x[:90]}» против «{y[:90]}»'
    return True, ''


def compare_tables(kind, files, refdir, kinds=('T', 'W')):
    """files — список (n или имя, путь в папке вывода); refdir — папка репозитория с теми же именами."""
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
    what = f'{kind} ({keys[0]} … {keys[-1]}; таблиц: {len(done)})' if len(done) > 1 else f'{kind} ({keys[0]})'
    note('ok' if not bad else 'diff', what, 'не совпали: ' + ', '.join(bad) if bad else '')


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
            bad.append(f'{f}: другой набор досок ({len(set(new) - set(ref))} лишних, {len(set(ref) - set(new))} нет)')
            continue
        boards += len(ref)
        wrong = [k for k in ref if any(new[k][c] != ref[k][c] for c in EXACT)]
        if wrong:
            bad.append(f'{f}: {len(wrong)} досок, например {wrong[0]}')
        # работа решателя сравнима только на досках, которые прошли обе дешёвые проверки
        run_both = [k for k in ref if ref[k]['sep'] == '1' and ref[k]['lp'] == '1']
        both += len(run_both)
        cdiff += sum(1 for k in run_both if (new[k]['conflicts'], new[k]['limit']) != (ref[k]['conflicts'], ref[k]['limit']))
    note('ok' if not bad else 'diff', f'{what}: ответы и исходы проверок (досок: {boards}, файлов: {len(files)})',
         '; '.join(bad))
    note('ok' if not cdiff else 'warn', f'{what}: число конфликтов CaDiCaL на досках, прошедших обе проверки (досок: {both})',
         f'не совпало на {cdiff} (другая версия python-sat?)' if cdiff else '')


EXACT_S = ('pstar', 'boards', 'unsolvable', 'by_sep', 'by_lp', 'invisible', 'inv_share', 'solver_runs',
           'open_median', 'boards_total')
# Столбец limit сводки не сверяется: в парах (20, 1) и (24, 2) архива решатель вызывался и на досках, которые
# отвергает счёт (они посчитаны до второго изменения порядка проверок, см. run.py), и там лимит исчерпали
# 6 досок; сейчас решатель на них не вызывается. Лимит на сравнимых досках сверяет compare_boards.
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
    note('ok' if not bad and not missing else 'diff', f'{what}: пороги и невидимые доски (пар (n, b): {len(a)})', pairs)
    note('ok' if not sol else 'warn', f'{what}: медианы числа конфликтов', f'отличаются в {len(sol)} парах' if sol else '')


# ---------------------------------------------------------------- шаги

def step_reduction():
    say('\nСведение 3-SAT (теорема 5), алгоритм утверждения 4, пример (x) ∧ (¬x)')
    log = os.path.join(OUT, 'army_verify.log')
    if need(log):
        run([PY, os.path.join(ROOT, 'worst_case', 'army_reduction.py'), 'verify', log], out=os.path.join(OUT, 'army_verify.stdout'))
    if os.path.exists(log):
        ok, d = same_text(log, os.path.join(ROOT, 'worst_case', 'army_verify.log'))
        note('ok' if ok else 'diff', 'журнал проверки сведения (таблица S3)', d)
    else:
        note('skip', 'журнал проверки сведения')


def step_counts(nmax_armies, nmax_brute, nmax_semi, range_ns, analyze):
    b = build() if COMPUTE else os.path.join(OUT, 'bin')
    res = os.path.join(OUT, 'count', 'results')
    semi = os.path.join(OUT, 'count', 'results_semi')
    rng = os.path.join(OUT, 'count', 'results_range')
    env = {'OMP_NUM_THREADS': str(THREADS)}
    say(f'\nПустая доска: все составы ладей и слонов при n ≤ {nmax_armies} (armies.c)')
    files = []
    for n in range(1, nmax_armies + 1):
        p = os.path.join(res, f'armies_{n}.txt')
        if need(p):
            run([os.path.join(b, 'armies'), str(n)], out=p, env=env)
        files.append((n, p))
    compare_tables('таблицы armies.c', files, os.path.join(CNT, 'results'))
    say(f'\nВторая программа: перебор по клеткам при n ≤ {nmax_brute} (brute.c)')
    files = []
    for n in range(1, nmax_brute + 1):
        p = os.path.join(res, f'brute_{n}.txt')
        if need(p):
            run([os.path.join(b, 'brute'), str(n)], out=p)
        files.append((n, p))
    compare_tables('таблицы brute.c', files, os.path.join(CNT, 'results'), kinds=('T',))
    pairs = [(n, p) for n, p in files if os.path.exists(p) and os.path.exists(os.path.join(res, f'armies_{n}.txt'))]
    if pairs:
        bad = [n for n, p in pairs if nonzero_T(p) != nonzero_T(os.path.join(res, f'armies_{n}.txt'))]
        note('ok' if not bad else 'diff', f'brute.c против armies.c, n = 1 … {pairs[-1][0]}',
             'не совпали n = ' + ', '.join(map(str, bad)) if bad else '')
    say(f'\nПолуслоны при n ≤ {nmax_semi} (semi.c)')
    files = []
    for n in range(1, nmax_semi + 1):
        p = os.path.join(semi, f'semi_{n}.txt')
        if need(p):
            run([os.path.join(b, 'semi'), str(n)], out=p, env=env)
        files.append((n, p))
    compare_tables('таблицы semi.c', files, os.path.join(CNT, 'results_semi'), kinds=('T',))
    say(f'\nСлоны дальности h, главный срез при n = {", ".join(map(str, range_ns))} (brute_range.c)')
    files, jobs = [], []
    for n in range_ns:
        for d in (1, 2):
            for h in range(1, n):
                p = os.path.join(rng, f'range_n{n}_d{d}_h{h}.txt')
                if need(p):
                    jobs.append(([os.path.join(b, 'brute_range'), str(n), str(d), str(h), '1'], p))
                files.append((f'n{n} d{d} h{h}', p))
    parallel(jobs)                     # программа однопоточная: запуски идут на всех ядрах сразу
    compare_tables('таблицы brute_range.c', files, os.path.join(CNT, 'results_range'), kinds=('T',))
    if not analyze:
        return
    say('\nПроверки таблиц: края по OEIS, симметрия цветов, две программы, полуслоны и дальность h')
    a = os.path.join(res, 'analysis.md')
    if COMPUTE:
        run([PY, os.path.join(CNT, 'analyze.py'), res], out=a)
    if os.path.exists(a):
        txt = open(a, encoding='utf-8').read()
        note('ok' if 'Все проверки прошли.' in txt else 'diff', 'analyze.py на пересчитанных таблицах',
             '' if 'Все проверки прошли.' in txt else 'см. ' + rel(a))
    w = os.path.join(OUT, 'count', 'results_weak.md')
    if COMPUTE and os.path.isdir(semi) and os.path.isdir(rng):
        run([PY, os.path.join(CNT, 'analyze_weak.py'), os.path.join(OUT, 'count')], out=w)
    if os.path.exists(w):
        ok, d = same_text(w, os.path.join(CNT, 'results_weak.md'))
        note('ok' if ok else 'diff', 'analyze_weak.py: проверки и срезы для полуслонов и дальности h', d)
    say('\nОдин слон: точная формула (утверждение 5) и доля при больших n (one_bishop.py, около двух минут)')
    o = os.path.join(res, 'one_bishop.txt')
    if need(o) and os.path.exists(os.path.join(res, f'armies_{nmax_armies}.txt')):
        run([PY, os.path.join(CNT, 'one_bishop.py'), res], out=o)
    if os.path.exists(o):
        ok, d = same_text(o, os.path.join(CNT, 'results', 'one_bishop.txt'), tol=2e-6)
        note('ok' if ok else 'diff', 'формула для одного слона и доли M(n, 1)/(n·n!)', d)
    else:
        note('skip', 'формула для одного слона')


def step_random(name, sizes, extra, env, ref_summary, cpsat=None):
    d = os.path.join(OUT, 'random', name)
    if COMPUTE:
        run([PY, os.path.join(RND, 'run.py'), d, str(THREADS), sizes, *extra], env=env)
    compare_boards(f'случайные доски, {name}', d, os.path.join(RND, name))
    s = os.path.join(OUT, 'random', os.path.basename(ref_summary))
    if COMPUTE and os.path.isdir(d):
        run([PY, os.path.join(RND, 'summarize.py'), d, s], out=s + '.md')
    compare_summary(f'сводка {os.path.basename(ref_summary)}', s, ref_summary)
    if cpsat:
        csizes, cref = cpsat
        c = os.path.join(OUT, 'random', os.path.basename(cref))
        if COMPUTE and os.path.isdir(d):
            run([PY, os.path.join(RND, 'cpsat_compare.py'), d, csizes, c], out=c + '.stdout')
        if os.path.exists(c):
            new = [l for l in open(c, encoding='utf-8')]
            ref = {l.split(':')[0]: l for l in open(cref, encoding='utf-8')}
            cut = r'; время CP-SAT.*'
            bad = [l.split(':')[0] for l in new if re.sub(cut, '', ref.get(l.split(':')[0], '')).strip() != re.sub(cut, '', l).strip()]
            note('ok' if not bad else 'warn', f'CP-SAT на тех же досках, без учёта времени (строк: {len(new)})',
                 'отличаются: ' + '; '.join(bad) if bad else '')


def stage_quick():
    say('=== quick: быстрая проверка ===')
    step_reduction()
    step_counts(nmax_armies=9, nmax_brute=7, nmax_semi=8, range_ns=(6,), analyze=False)
    say('\nСлучайные доски: одна серия, n = 12, составы b = 0, 6, 12')
    step_random('data', '12', [], {'ARMY_COMPS': 'edges+half'}, os.path.join(RND, 'summary.csv'),
                cpsat=('12', os.path.join(RND, 'cpsat_compare.txt')))
    say('\nТаблицы статьи против данных репозитория (paper/tables.py)')
    t = os.path.join(OUT, 'paper_tables.txt')
    if COMPUTE:
        run([PY, os.path.join(ROOT, 'paper', 'tables.py')], out=t)
    if os.path.exists(t):
        ok = 'расхождений: 0' in open(t, encoding='utf-8').read()
        note('ok' if ok else 'diff', 'таблица 4 статьи и таблицы S6, S7, S10, S14–S18 совпадают с данными', '' if ok else 'см. ' + rel(t))


def stage_counts():
    say('=== counts: пустая доска ===')
    step_counts(nmax_armies=11, nmax_brute=8, nmax_semi=10, range_ns=(6, 7, 8), analyze=True)


def stage_random():
    say('=== random: случайные доски n = 12, 16, 20, 24 ===')
    say('\nСлоны, девять составов')
    step_random('data', '12,16,20,24', [], {}, os.path.join(RND, 'summary.csv'),
                cpsat=('12,16,20,24', os.path.join(RND, 'cpsat_compare.txt')))
    b = os.path.join(OUT, 'random', 'compare_b0_b1.txt')
    if COMPUTE and all(os.path.exists(os.path.join(OUT, 'random', 'data', f'n{n}_b{x}.csv')) for n in (12, 16, 20, 24) for x in (0, 1)):
        run([PY, os.path.join(RND, 'compare_b0_b1.py'), os.path.join(OUT, 'random', 'data')], out=b)
    if os.path.exists(b):
        ok, d = same_text(b, os.path.join(RND, 'compare_b0_b1.txt'))
        note('ok' if ok else 'diff', 'один слон против одних ладей на 6060 общих досках', d)
    say('\nПолуслоны, те же доски')
    step_random('data_semi', '12,16,20,24', ['one_dir'], {}, os.path.join(RND, 'summary_semi.csv'))


def stage_big():
    say('=== big: случайные доски n = 28 и 32 ===')
    step_random('data_big', '28,32', [], {'ARMY_NFINE': '40', 'ARMY_COMPS': 'edges+half'},
                os.path.join(RND, 'summary_big.csv'), cpsat=('28,32', os.path.join(RND, 'cpsat_compare_big.txt')))


def main():
    global COMPUTE, OUT, THREADS
    ap = argparse.ArgumentParser(description='Пересчёт армий из ладей и слонов и сверка с репозиторием')
    ap.add_argument('stage', choices=['quick', 'counts', 'random', 'big', 'all', 'compare'])
    ap.add_argument('--threads', type=int, default=os.cpu_count() or 2)
    ap.add_argument('--out', default=os.path.join(ARM, 'recheck'))
    a = ap.parse_args()
    OUT, THREADS = os.path.abspath(a.out), max(1, a.threads)
    COMPUTE = a.stage != 'compare'
    os.makedirs(OUT, exist_ok=True)
    t0 = time.time()
    say(f'Папка вывода: {rel(OUT)}; ядер: {THREADS}; Python: {sys.version.split()[0]}; компилятор: {CC}')
    stages = {'quick': [stage_quick], 'counts': [stage_counts], 'random': [stage_random], 'big': [stage_big],
              'all': [stage_quick, stage_counts, stage_random, stage_big],
              'compare': [stage_quick, stage_counts, stage_random, stage_big]}[a.stage]
    try:
        for st in stages:
            st()
            say()
    except subprocess.CalledProcessError as e:
        say(f'\nКоманда завершилась с ошибкой (код {e.returncode}): {" ".join(map(str, e.cmd))}')
        say('Сообщение об ошибке напечатано выше. Посчитанное сохранено; после исправления запустите ту же команду.')
        sys.exit(2)
    # итог
    seen, uniq = set(), []
    for r in REPORT:                                 # одна строка на проверку: последняя по времени
        key = r[1]
        if key in seen:
            uniq = [u for u in uniq if u[1] != key]
        seen.add(key)
        uniq.append(r)
    cnt = {k: sum(1 for r in uniq if r[0] == k) for k in ('ok', 'diff', 'warn', 'skip')}
    out = [f'Итог ({a.stage}, {time.strftime("%Y-%m-%d %H:%M")}, {(time.time() - t0) / 60:.1f} мин): '
           f'совпало {cnt["ok"]}, расхождений {cnt["diff"]}, отличается работа решателя {cnt["warn"]}, '
           f'не посчитано {cnt["skip"]}']
    for state, what, detail in uniq:
        word = {'ok': 'совпало', 'diff': 'РАСХОЖДЕНИЕ', 'warn': 'отличается', 'skip': 'не посчитано'}[state]
        out.append(f'  [{word}] {what}' + (f' — {detail}' if detail else ''))
    say('\n'.join(out))
    with open(os.path.join(OUT, 'report.txt'), 'a', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n\n')
    sys.exit(1 if cnt['diff'] else 0)


if __name__ == '__main__':
    main()
