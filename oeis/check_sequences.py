#!/usr/bin/env python3
"""Check the folders of the candidate OEIS entries: no network, no compiler, about half a minute.

    python3 oeis/check_sequences.py            every check, a few seconds; the exit status is 0 when all pass
    python3 oeis/check_sequences.py --full     deeper brute force (n = 10 and 9), about half a minute

What is checked, for each of the five rows:
  1. data.txt (and bfile.txt, where the terms do not all fit into the DATA field) equal the row built from
     range_counts/range_all.txt;
  2. the terms for n <= 9 equal a brute force from the definition (permutations with p(i+t) - p(i) <> t, and with
     |p(i+t) - p(i)| <> t for two diagonals), and the terms for n <= 8 equal a second count that puts the pieces on
     the board and marks the squares each of them attacks (a differently shaped program);
  3. the terms for n <= h + 1 equal A099152 (one diagonal) or A000170 (two diagonals), because the range then
     covers the whole diagonal; the row lies between that sequence and the row with the range one smaller;
     for two diagonals every term from n = 2 on is even (the reflection p -> n + 1 - p);
  4. README.md of the folder holds the DATA line (the longest prefix that fits into 260 characters), its length,
     the range of n, the OFFSET, the list of the permutations for n = 4, the ratio of the last term to the
     limit, and a program that gives the table when it is run for n <= 9.
Then:
  5. a099152/b099152.txt, the table in a099152/README.md and the edit in a099152/OEIS_DRAFT.md hold the same
     a(23) and a(24); the first 23 terms are those of the list in range_counts/range_tools.py, which was copied
     from the OEIS (A099152 had 23 terms on 22 December 2026);
  6. army_series.txt holds the numbers of armies/RESULTS.md, Section 4, and the three series that the table of
     armies/count/results/analysis.md contains agree with it.
"""
import itertools
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seqdata  # noqa: E402

FAILED = []
BRUTE_N, BRUTE_N_FULL = 9, 10        # the brute force over permutations
BOARD_N, BOARD_N_FULL = 8, 9          # the count with the squares marked on the board
PROG_N = 9                            # the program of the README


def report(name, ok, detail=''):
    print('%s  %s%s' % ('PASS' if ok else 'FAIL', name, '  (%s)' % detail if detail else ''))
    if not ok:
        FAILED.append(name)


def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


# --- the definition ----------------------------------------------------------------------------------------------

def allowed(p, dirs, h):
    """p is a tuple, a permutation of 0..n-1: no p[i+t] - p[i] = t (and, for two diagonals, = -t), 1 <= t <= h."""
    n = len(p)
    for t in range(1, min(h, n - 1) + 1):
        for i in range(n - t):
            d = p[i + t] - p[i]
            if d == t or (dirs == 2 and d == -t):
                return False
    return True


def count_permutations(n, dirs, h):
    return sum(allowed(p, dirs, h) for p in itertools.permutations(range(n)))


def attacked(r, c, n, dirs, h):
    """The squares attacked by a piece on (r, c): its row and column, and the squares at distance at most h on the
    diagonal c - r = const (and on c + r = const for two directions)."""
    sq = set()
    for k in range(n):
        sq.add((r, k))
        sq.add((k, c))
    for t in range(1, h + 1):
        steps = [(t, t), (-t, -t)] + ([(t, -t), (-t, t)] if dirs == 2 else [])
        for dr, dc in steps:
            if 0 <= r + dr < n and 0 <= c + dc < n:
                sq.add((r + dr, c + dc))
    sq.discard((r, c))
    return sq


def count_on_board(n, dirs, h):
    """n pieces on the n x n board, none on a square attacked by another. The pieces are put row by row; the
    attacked squares of each piece are marked as a set."""
    marks = {}

    def att(r, c):
        if (r, c) not in marks:
            marks[(r, c)] = attacked(r, c, n, dirs, h)
        return marks[(r, c)]

    def place(r, pieces):
        if r == n:
            return 1
        total = 0
        for c in range(n):
            if all((r, c) not in att(pr, pc) for pr, pc in pieces):
                total += place(r + 1, pieces + [(r, c)])
        return total

    return place(0, [])


def perms_text(n, dirs, h):
    """The permutations that count, as strings of digits 1..n, sorted."""
    return sorted(''.join(str(v + 1) for v in p) for p in itertools.permutations(range(n)) if allowed(p, dirs, h))


def a000255(nmax):
    a = [1, 1]
    for n in range(2, nmax + 1):
        a.append(n * a[n - 1] + (n - 1) * a[n - 2])
    return a[:nmax + 1]


# --- the checks ---------------------------------------------------------------------------------------------------

def readme_program(readme):
    """The function a(n) defined by the first python block of the README."""
    m = re.search(r'```python\n(.*?)```', readme, re.S)
    if not m:
        return None
    ns = {}
    exec(compile(m.group(1), 'the program in README.md', 'exec'), ns)   # our own file, a plain function
    return ns.get('a')


def check_rows(full):
    table = seqdata.load_table()
    sys.path.insert(0, os.path.join(seqdata.ROOT, 'range_counts'))
    import range_tools
    for folder, (dirs, h) in seqdata.CANDIDATES.items():
        d = os.path.join(seqdata.HERE, folder)
        terms = seqdata.row_terms(table, dirs, h)
        last = len(terms) - 1
        name = '%s (%s, h = %d)' % (folder, 'one diagonal' if dirs == 1 else 'two diagonals', h)

        # 1. the files
        report(name + ': data.txt equals the table of range_counts',
               os.path.exists(os.path.join(d, 'data.txt')) and seqdata.read_terms_file(os.path.join(d, 'data.txt')) == terms,
               '%d terms, n = 0..%d' % (len(terms), last))
        cut = seqdata.data_prefix(terms)
        bpath = os.path.join(d, 'bfile.txt')
        if len(cut) < len(terms):
            report(name + ': bfile.txt has every term, in the format "n a(n)"',
                   os.path.exists(bpath) and seqdata.read_bfile(bpath) == list(enumerate(terms)))
        else:
            report(name + ': all terms fit into the DATA field, so there is no b-file', not os.path.exists(bpath))

        # 2. the definition
        nmax = BRUTE_N_FULL if full else BRUTE_N
        brute = [count_permutations(n, dirs, h) for n in range(nmax + 1)]
        report(name + ': brute force over permutations, n <= %d' % nmax, brute == terms[:nmax + 1],
               ', '.join(map(str, brute[:7])) + ', ...')
        bmax = BOARD_N_FULL if full else BOARD_N
        board = [count_on_board(n, dirs, h) for n in range(bmax + 1)]
        report(name + ': pieces on the board with the marked squares, n <= %d' % bmax, board == terms[:bmax + 1])

        # 3. the whole diagonal for small n, the bounds, the parity
        ref = range_tools.A099152 if dirs == 1 else range_tools.A000170
        refname = 'A099152' if dirs == 1 else 'A000170'
        m = h + 1
        report(name + ': a(n) = %s(n) for n <= %d' % (refname, m), terms[:m + 1] == ref[:m + 1])
        upper = seqdata.row_terms(table, dirs, h - 1)
        ok = all(ref[n] <= terms[n] <= upper[n] for n in range(1, min(len(terms), len(upper), len(ref))))
        report(name + ': %s(n) <= a(n) <= the row for range %d, n >= 1' % (refname, h - 1), ok,
               'compared for n = 1..%d' % (min(len(terms), len(upper), len(ref)) - 1))
        if dirs == 2:
            report(name + ': a(n) is even for n >= 2', all(v % 2 == 0 for v in terms[2:]))

        # 4. the README
        rpath = os.path.join(d, 'README.md')
        if not os.path.exists(rpath):
            report(name + ': README.md exists', False)
            continue
        readme = read(rpath)
        lines = readme.splitlines()
        report(name + ': README has the DATA line (%d terms)' % len(cut), 'DATA: ' + seqdata.join_terms(cut) in lines)
        m2 = re.search(r'DATA line holds (?:all )?(\d+) terms \((\d+) characters', readme)
        report(name + ': README states the length of the DATA line (%d characters)' % len(seqdata.join_terms(cut)),
               bool(m2) and int(m2.group(1)) == len(cut) and int(m2.group(2)) == len(seqdata.join_terms(cut)))
        m3 = re.search(r'Terms n = 0, …, (\d+)\.', readme)
        report(name + ': README says n = 0, ..., %d' % last, bool(m3) and int(m3.group(1)) == last)
        report(name + ': README has OFFSET 0', 'OFFSET: 0' in lines)
        report(name + ': README has KEYWORD nonn,more and the author', 'KEYWORD: nonn,more' in lines
               and 'AUTHOR: Sergii Cherepanov' in lines)
        m4 = re.search(r'^Permutations for n = 4 \((\d+)\): (.*)$', readme, re.M)
        listed = sorted(m4.group(2).split()) if m4 else None
        report(name + ': README lists the permutations for n = 4', bool(m4) and listed == perms_text(4, dirs, h)
               and int(m4.group(1)) == terms[4], '%d of them' % terms[4])
        m5 = re.search(r'at n = (\d+) the ratio of a\(n\)/n! to the limit is ([0-9]+\.[0-9]+)', readme)
        ratio = terms[last] / math.factorial(last) / math.exp(-dirs * h)
        report(name + ': README gives the ratio of the last term to the limit (%.3f at n = %d)' % (ratio, last),
               bool(m5) and int(m5.group(1)) == last and m5.group(2) == '%.3f' % ratio)
        report(name + ': README says that it is not submitted', 'not submitted' in readme)
        fields = [ln for ln in lines if re.match(r'(NAME|DATA|OFFSET|KEYWORD|AUTHOR):', ln)]
        report(name + ': the NAME, DATA, OFFSET, KEYWORD, AUTHOR lines are ASCII and NAME ends with a period',
               len(fields) == 5 and all(all(ord(ch) < 128 for ch in ln) for ln in fields)
               and next(ln for ln in fields if ln.startswith('NAME:')).endswith('.'))
        prog = readme_program(readme)
        report(name + ': the program in README gives the table for n <= %d' % PROG_N,
               prog is not None and [prog(n) for n in range(PROG_N + 1)] == terms[:PROG_N + 1])


def check_a099152():
    root = seqdata.ROOT
    b = seqdata.read_bfile(os.path.join(root, 'a099152', 'b099152.txt'))
    terms = [v for _, v in sorted(b)]
    report('A099152: the b-file has n = 0..24 in order', [n for n, _ in sorted(b)] == list(range(25)))
    sys.path.insert(0, os.path.join(root, 'range_counts'))
    import range_tools
    report('A099152: the first 23 terms are those of the list copied from the OEIS (a(0)..a(22))',
           terms[:23] == range_tools.A099152[:23])
    a23, a24 = 2452698322587379741, 38599821607389728249
    report('A099152: a(23) and a(24) in the b-file', terms[23] == a23 and terms[24] == a24)
    report('A099152: range_tools.py has a(23) too', range_tools.A099152[23] == a23)
    readme = read(os.path.join(root, 'a099152', 'README.md'))
    report('A099152: the README table has a(23) and a(24)', ('| 23 | %d |' % a23) in readme and ('| 24 | %d |' % a24) in readme)
    draft = read(os.path.join(root, 'a099152', 'OEIS_DRAFT.md'))
    report('A099152: OEIS_DRAFT.md appends a(23), a(24) to the DATA line', ', %d, %d' % (a23, a24) in draft)
    length = len(seqdata.join_terms(terms))
    report('A099152: the DATA line after the edit has %d characters, within the limit %d and as the draft says'
           % (length, seqdata.DATA_LIMIT), length <= seqdata.DATA_LIMIT and ('%d characters' % length) in draft)


def parse_results_section4(path):
    """[(label, [numbers])] from Section 4 of armies/RESULTS.md: the bullets, with their continuation lines."""
    text = read(path)
    sec = text[text.index('## 4. Series for the OEIS search'):text.index('## 5.')]
    items = []
    for block in re.split(r'\n(?=- )', sec):
        if not block.startswith('- '):
            continue
        flat = ' '.join(block[2:].split())
        label, _, rest = flat.partition(':')
        rest = re.sub(r'\([^)]*\)', '', rest)
        items.append((label, [int(x) for x in re.findall(r'\d+', rest.replace(',', ' '))]))
    return items


def check_armies():
    series = {}
    with open(os.path.join(seqdata.HERE, 'army_series.txt'), encoding='utf-8') as f:
        for line in f:
            if line.startswith('#') or not line.strip():
                continue
            label, _what, terms = [x.strip() for x in line.split('|')]
            series[label] = [int(x) for x in terms.split(',')]
    sec = parse_results_section4(os.path.join(seqdata.ROOT, 'armies', 'RESULTS.md'))
    labels = ['all_compositions', 'one_bishop', 'two_bishops', 'one_semi_bishop', 'row_n8']
    report('armies/RESULTS.md, Section 4 has five series', len(sec) == 5 and sorted(series) == sorted(labels))
    for label, (heading, nums) in zip(labels, sec):
        report('army_series.txt: %s equals the series of armies/RESULTS.md, Section 4' % label,
               series.get(label) == nums, '%d terms; "%s"' % (len(nums), heading[:48]))
    rows = {}
    for line in read(os.path.join(seqdata.ROOT, 'armies', 'count', 'results', 'analysis.md')).splitlines():
        if line.startswith('## Split of the bishops'):
            break
        m = re.match(r'^n = (\d+): ([\d, ]+)$', line)
        if m:
            rows[int(m.group(1))] = [int(x) for x in m.group(2).split(',')]
    report('analysis.md: the column b = 1 (n = 1..11) equals the first terms of "one_bishop"',
           [rows[n][1] for n in range(1, 12)] == series['one_bishop'][:11])
    report('analysis.md: the column b = 2 (n = 2..11) equals "two_bishops"',
           [rows[n][2] for n in range(2, 12)] == series['two_bishops'])
    report('analysis.md: the row n = 8 equals "row_n8"', rows[8] == series['row_n8'])


def check_known_rows():
    table = seqdata.load_table()
    h1 = seqdata.row_terms(table, 1, 1)
    f = a000255(len(h1))
    report('one diagonal, h = 1 equals A000255(n-1) from its recurrence, n = 1..%d' % (len(h1) - 1),
           all(h1[n] == f[n - 1] for n in range(1, len(h1))))
    a396796 = seqdata.row_terms(table, 2, 2)
    report('two diagonals, h = 2 starts as A396796 (1, 1, 0, 0, 2, 10, 32, 164, 1290)',
           a396796[:9] == [1, 1, 0, 0, 2, 10, 32, 164, 1290], '%d terms in the table' % len(a396796))


def main(argv):
    full = '--full' in argv
    check_known_rows()
    check_rows(full)
    check_a099152()
    check_armies()
    print()
    print('all checks passed' if not FAILED else '%d check(s) FAILED: %s' % (len(FAILED), '; '.join(FAILED)))
    return 1 if FAILED else 0


if __name__ == '__main__':
    try:
        sys.stdout.reconfigure(errors='replace')     # a Windows console may not know every character
    except Exception:
        pass
    sys.exit(main(sys.argv[1:]))
