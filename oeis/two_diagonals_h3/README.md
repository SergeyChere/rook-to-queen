# Two diagonals, range 3: permutations with |p(i+t) − p(i)| ≠ t for t = 1, 2, 3

Candidate OEIS entry, **not submitted**. Terms n = 0, …, 19. The same kind of entry as A396796 (range 2), with
one more forbidden distance. Not in the book of Kotesovec (checked 19 December 2026); not found in the OEIS by a
search by terms on 18 December 2026. Back to the index: [`../README.md`](../README.md).

## What it counts

The number of permutations p of {1, …, n} such that |p(i + t) − p(i)| ≠ t for t = 1, 2, 3 and every i for which
both positions exist.

As a chess problem: n pieces on the n × n board, no two attacking each other, where a piece attacks along its row
and its column and also the squares at distance 1, 2 and 3 along both diagonals. A396796 is the same with
distances 1 and 2, A002464 with distance 1 only (Hertzsprung's problem), and A000170 (queens) with all distances.

Example, n = 4 (the permutations are written as p(1)p(2)p(3)p(4)):

Permutations for n = 4 (2): 2413 3142

For n ≤ 4 the range 3 covers the whole diagonal, so a(n) is the number of queens placements A000170(n): 1, 1, 0, 0, 2.

## The entry as it would be typed

```text
NAME: Number of permutations p of 1,2,...,n satisfying |p(i+t) - p(i)| <> t for t = 1, 2, 3 and all 1 <= i <= n-t.
DATA: 1, 1, 0, 0, 2, 10, 24, 96, 612, 4268, 32100, 285268, 2937150, 34040108, 435427406, 6074760940, 91561906608, 1480891461918, 25557754647426, 468480032026130
OFFSET: 0
KEYWORD: nonn,more
AUTHOR: Sergii Cherepanov
```

- An alternative NAME in the wording of A396796: "Number of ways to place n nonattacking rook-plus-range-3-diagonal
  pieces on an n X n chessboard with rotations and reflections counted separately." Open A396796 and copy its
  wording exactly if you choose this form; the permutation form above is the one that can be checked at a glance.
- The DATA line holds all 20 terms (154 characters, the commas and the spaces after them included); no b-file is
  needed. [`data.txt`](data.txt) holds the same terms on one line.
- OFFSET: type `0`; the OEIS shows it as `0,5` (the first term greater than 1 is a(4) = 2, the fifth term).
- The NAME lines in these folders are working drafts prepared with the help of an AI assistant. The OEIS policy on
  the use of AI requires the submitter to check and understand every line and does not allow AI-generated
  comment text, so check the NAME and write the comments yourself.

Cross-references to put in CROSSREFS (look up the numbers once more before submitting): A000170 (queens, all t),
A002464 (t = 1 only), A396796 (t ≤ 2), and the other rows of this repository once they have numbers
(`../two_diagonals_h4/`, and the one-diagonal rows `../one_diagonal_h2/` … `../one_diagonal_h4/`).

LINKS to the code: `https://github.com/SergeyChere/rook-to-queen/tree/main/range_counts` (a link to a tag or a
commit is safer than `main`).

## Facts that are checked here (write comments in your own words)

- For n ≤ 4 the range covers the whole diagonal, so a(n) = A000170(n); this is compared by
  [`../check_sequences.py`](../check_sequences.py).
- a(n) is even for n ≥ 2: the reflection p(i) → n + 1 − p(i) maps an allowed permutation to an allowed one and
  has no fixed point for n ≥ 2 (A396796 has the same comment). All terms agree with this.
- Every extra forbidden distance can only remove permutations: for n ≥ 1, A000170(n) ≤ a(n) ≤ A396796(n).
- a(n)/n! tends to exp(−6) = 0.00247… (Proposition 3 of the paper, Appendix C; a special case of the rule in
  Kotesovec's book, Section 12.1). The convergence is slow: at n = 19 the ratio of a(n)/n! to the limit is 1.554.

## How the terms were obtained and checked

- n ≤ 11: an exhaustive search (`range_counts/counts_range.c`) and a dynamic program over rows
  (`range_counts/counts_range_dp.c`) agree. n = 12–14: the dynamic program agrees with a separate backtracking
  count (`time_range.c`). n = 15–19: the dynamic program, run on the author's server.
- 20 December 2026: recomputed by a newly written program of the same scheme, `range_counts/recheck/trange.c`
  (exact for n ≤ 14, modulo 2^64 for n = 15–22; all terms of this row are below 2^64). No discrepancy.
- 22 December 2026: a brute force written separately from the definition (`independent_checks/counts/`) agrees
  with the table for n ≤ 12; this folder's `check_sequences.py` repeats a brute force for n ≤ 9 and a different
  count with the squares marked on the board for n ≤ 8.
- **There is no independent source for this row** (it is not in the book and not in the OEIS). For n ≥ 15 all our
  programs use one scheme, so their agreement checks the programs, not the scheme. The same program gives the
  known row A396796 (range 2) correctly for n ≤ 23, which supports the scheme but is not a check of this row.

## A program for the PROG field

A plain brute force that anyone can read; it is slow (n! permutations) and is only for the first terms. The terms
for larger n come from the dynamic program above. `check_sequences.py` runs this text and compares it with the
table for n ≤ 9.

```python
from itertools import permutations
def a(n, h=3):
    return sum(all(abs(p[i+t] - p[i]) != t for t in range(1, h+1) for i in range(n-t))
               for p in permutations(range(n)))
```

## Before submitting

1. Run `python3 oeis/search_by_terms.py --only two_diagonals_h3` at home, or search the three windows listed by
   `--print-queries` by hand. Search on 18 December 2026 (by hand): not found. Fresh search: not done yet.
2. Check that the terms in the form are those of `data.txt` (a mistake in one digit is the commonest error).
3. Write NAME, COMMENTS and every note to the editors in your own words: the OEIS policy forbids an AI-written full
   text of comments and AI text in the editors' boxes, and for a translation into English it recommends a
   translation tool, not an AI. Decide which of the new entries you submit first (see the index): the five rows
   come from one program, so send one and ask before sending more.
4. Run the program of the PROG section yourself and be able to say what it does and where it stops: it tries all
   n! permutations (seconds at n = 10, minutes at n = 12), so it reproduces only the first terms. The policy does
   not accept programs that the submitter does not understand, their limits included.
