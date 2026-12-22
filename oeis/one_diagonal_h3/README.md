# One diagonal, range 3: permutations with p(i+t) − p(i) ≠ t for t = 1, 2, 3

Candidate OEIS entry, **not submitted**. Terms n = 0, …, 19. Not in the book of Kotesovec (checked 19 December
2026); not found in the OEIS by a search by terms on 18 December 2026. Back to the index:
[`../README.md`](../README.md).

## What it counts

The number of permutations p of {1, …, n} such that p(i + t) − p(i) ≠ t for t = 1, 2, 3 and every i for which both
positions exist. This is the row of [`../one_diagonal_h2/`](../one_diagonal_h2/) with one more forbidden distance.

As a chess problem: n pieces on the n × n board, no two attacking each other, where a piece attacks along its row
and its column and also the squares at distance 1, 2 and 3 along one diagonal direction (both ways along the
diagonal c − r = const).

Example, n = 4 (the permutations are written as p(1)p(2)p(3)p(4)):

Permutations for n = 4 (7): 2413 2431 3142 3241 4132 4213 4321

For n = 4 the range 3 covers the whole diagonal, so these are the 7 semi-queen placements of A099152(4); the
permutation 1324, allowed for range 2, is now excluded because p(4) − p(1) = 3.

## The entry as it would be typed

```text
NAME: Number of permutations p of 1,2,...,n satisfying p(i+t) - p(i) <> t for t = 1, 2, 3 and all 1 <= i <= n-t.
DATA: 1, 1, 1, 3, 7, 23, 104, 625, 4446, 35887, 332695, 3451519, 39474991, 493046217, 6671940717, 97190501908, 1515896926936, 25199348865019, 444675889028552, 8300567134868874
OFFSET: 0
KEYWORD: nonn,more
AUTHOR: Sergii Cherepanov
```

- The DATA line holds all 20 terms (169 characters, the commas and the spaces after them included); no b-file is
  needed. [`data.txt`](data.txt) holds the same terms on one line.
- OFFSET: type `0`; the OEIS shows it as `0,4`.
- The NAME lines in these folders are working drafts prepared with the help of an AI assistant. The OEIS policy on
  the use of AI requires the submitter to check and understand every line and does not allow AI-generated
  comment text, so check the NAME and write the comments yourself.

Cross-references to put in CROSSREFS (look up the numbers once more before submitting): A099152 (all t), A000255
(t = 1 only), A189281 (t = 2 only), A396796 (the same with both directions, range 2), and the rows of this
repository for the other ranges once they have numbers (`../one_diagonal_h2/`, `../one_diagonal_h4/`).

LINKS to the code: `https://github.com/SergeyChere/rook-to-queen/tree/main/range_counts` (a link to a tag or a
commit is safer than `main`).

## Facts that are checked here (write comments in your own words)

- For n ≤ 4 the range covers the whole diagonal, so a(n) = A099152(n); this is compared by
  [`../check_sequences.py`](../check_sequences.py).
- Every extra forbidden distance can only remove permutations: for n ≥ 1, A099152(n) ≤ a(n) ≤ (the row for range 2)(n).
- a(n)/n! tends to exp(−3) = 0.0497… (Proposition 3 of the paper, Appendix C; a special case of the rule in
  Kotesovec's book, Section 12.1). The convergence is slow: at n = 19 the ratio of a(n)/n! to the limit is 1.371.
- A search (`range_counts/guess_recurrence.py`, 19 December 2026) found no linear recurrence of order up to 6 with
  polynomial coefficients of degree up to 5 for this row. That is a statement about the search, not about the
  sequence: a larger recurrence would need more terms.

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
  known row A396796 correctly for two diagonals and range 2.

## A program for the PROG field

A plain brute force that anyone can read; it is slow (n! permutations) and is only for the first terms. The terms
for larger n come from the dynamic program above. `check_sequences.py` runs this text and compares it with the
table for n ≤ 9.

```python
from itertools import permutations
def a(n, h=3):
    return sum(all(p[i+t] - p[i] != t for t in range(1, h+1) for i in range(n-t))
               for p in permutations(range(n)))
```

## Before submitting

1. Run `python3 oeis/search_by_terms.py --only one_diagonal_h3` at home, or search the three windows listed by
   `--print-queries` by hand. Search on 18 December 2026 (by hand): not found. Fresh search: not done yet.
2. Check that the terms in the form are those of `data.txt` (a mistake in one digit is the commonest error).
3. Write NAME, COMMENTS and every note to the editors in your own words: the OEIS policy forbids an AI-written full
   text of comments and AI text in the editors' boxes, and for a translation into English it recommends a
   translation tool, not an AI. Decide which of the new entries you submit first (see the index): the five rows
   come from one program, so send one and ask before sending more.
4. Run the program of the PROG section yourself and be able to say what it does and where it stops: it tries all
   n! permutations (seconds at n = 10, minutes at n = 12), so it reproduces only the first terms. The policy does
   not accept programs that the submitter does not understand, their limits included.
