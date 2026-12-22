"""Shared helpers for the candidate OEIS entries of this repository.

The terms of the five new rows come from one table, range_counts/range_all.txt (lines "dirs n h T").
Everything else in this folder (data.txt and bfile.txt of every sequence, the checks, the search of the
OEIS) is derived from it, so that a value is stored in one place only.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RANGE_ALL = os.path.join(ROOT, 'range_counts', 'range_all.txt')

# The five candidate rows: folder -> (number of diagonal directions, range h).
CANDIDATES = {
    'one_diagonal_h2': (1, 2),
    'one_diagonal_h3': (1, 3),
    'one_diagonal_h4': (1, 4),
    'two_diagonals_h3': (2, 3),
    'two_diagonals_h4': (2, 4),
}

# Rows that are in the OEIS already; the search script uses them to test that it reads the answers correctly.
KNOWN_ROWS = {
    (1, 1): 'A000255',    # permutations without successions, offset shifted by one
    (2, 1): 'A002464',    # Hertzsprung's problem
    (2, 2): 'A396796',    # rook plus range-2 diagonals (Duc Ngo, September 2026)
}

# The OEIS Style Sheet asks for about three lines of DATA, roughly 260 characters; the count includes the commas
# and the spaces after them (checked on 22 Dec 2026). Terms that do not fit go into a b-file.
DATA_LIMIT = 260


def console_safe():
    """Make the program print a character that the console cannot show as "?" instead of stopping.

    A Windows console, a redirected output (python3 script.py > log.txt) or a terminal with the C locale can be
    an 8-bit one, and the answer of the OEIS holds names with accents. The messages of our own programs are ASCII.
    """
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors='replace')
        except Exception:
            pass


def load_table(path=RANGE_ALL):
    """{(dirs, n, h): T(n, h)} from range_all.txt."""
    table = {}
    with open(path, encoding='utf-8') as f:
        for line in f:
            if line.startswith('#') or not line.strip():
                continue
            d, n, h, v = map(int, line.split())
            table[(d, n, h)] = v
    return table


def row_terms(table, dirs, h):
    """a(0), a(1), ... of the row (dirs, h): the number of ways to place n rooks with a diagonal of range h.

    For n <= h + 1 the range covers the whole diagonal, so the value is the one of the full range
    h = n - 1 (A099152 for one direction, A000170 for two); a(0) = 1. The row ends at the first n for which
    the table has no value (the same rule as range_counts/range_tools.py)."""
    terms = []
    n = 0
    while True:
        hh = min(h, max(n - 1, 0))
        if n == 0:
            terms.append(1)
        elif (dirs, n, hh) in table:
            terms.append(table[(dirs, n, hh)])
        else:
            break
        n += 1
    return terms


def join_terms(terms, sep=', '):
    return sep.join(str(v) for v in terms)


def data_prefix(terms, limit=DATA_LIMIT):
    """The longest prefix of the terms that fits into the DATA field: "a, b, c" with the spaces, at most `limit`
    characters."""
    k = 0
    while k < len(terms) and len(join_terms(terms[:k + 1])) <= limit:
        k += 1
    return terms[:k]


def read_terms_file(path):
    """The terms of a data.txt: one line, comma separated."""
    with open(path, encoding='ascii') as f:
        text = f.read().strip()
    return [int(x) for x in text.split(',') if x.strip()]


def read_bfile(path):
    """[(n, a(n))] from a b-file: lines "n a(n)"; lines starting with # are ignored."""
    out = []
    with open(path, encoding='ascii') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            n, v = line.split()
            out.append((int(n), int(v)))
    return out


def bfile_text(terms, offset=0):
    return ''.join('%d %d\n' % (offset + i, v) for i, v in enumerate(terms))
