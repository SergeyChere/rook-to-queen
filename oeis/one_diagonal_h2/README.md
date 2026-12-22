# One diagonal, range 2: permutations with p(i+t) − p(i) ≠ t for t = 1, 2

Candidate OEIS entry, **not submitted**. Terms n = 0, …, 23. The terms up to n = 16 are also in the book of
V. Kotesovec (2013) and agree with it; a(17), …, a(23) are new. Back to the index: [`../README.md`](../README.md).

## What it counts

The number of permutations p of {1, …, n} such that p(i + 1) − p(i) ≠ 1 and p(i + 2) − p(i) ≠ 2 for every i for
which both positions exist: no two neighbours hold consecutive values in increasing order, and no two positions
at distance 2 hold values at distance 2 in increasing order.

As a chess problem: n pieces on the n × n board, no two attacking each other, where a piece attacks along its row
and its column and also the squares at distance 1 and 2 along one diagonal direction (both ways along
the diagonal c − r = const). The row of the piece in column p(i) is i.

Example, n = 4 (the permutations are written as p(1)p(2)p(3)p(4)):

Permutations for n = 4 (8): 1324 2413 2431 3142 3241 4132 4213 4321

The other 16 permutations of {1, 2, 3, 4} contain a pair of neighbours with p(i+1) = p(i) + 1 or a pair at
distance 2 with p(i+2) = p(i) + 2.

## The entry as it would be typed

```text
NAME: Number of permutations p of 1,2,...,n satisfying p(i+t) - p(i) <> t for t = 1, 2 and all 1 <= i <= n-t.
DATA: 1, 1, 1, 3, 8, 30, 157, 1048, 7929, 68251, 660232, 7069407, 82948157, 1058074881, 14574813942, 215575225911, 3407132220806, 57297666954631, 1021483869401190, 19241858439177545, 381867237059332778, 7963188457134665417, 174076897218450173977
OFFSET: 0
KEYWORD: nonn,more
AUTHOR: Sergii Cherepanov
```

- The DATA line holds 23 terms (239 characters, the commas and the spaces after them included); the OEIS
  Style Sheet asks for about 260. The 24th term, **a(23) = 3980526409884799058207**, does not fit and goes into a
  b-file: [`bfile.txt`](bfile.txt) (n = 0, …, 23). The OEIS names it `bNNNNNN.txt` after the number it assigns; it is
  uploaded in the Links section of the edit page (<https://oeis.org/SubmitB.html>). The page does not say whether
  this is possible while the entry is still a draft, so if it is not, add the file after the entry is approved.
- OFFSET: type `0`; the OEIS shows it as `0,4` (the second number is the position of the first term greater
  than 1, and is added by the system).
- [`data.txt`](data.txt) holds all 24 terms on one line.
- NAME follows the wording of A189281 (the same condition for t = 2 only). The NAME lines in these folders are
  working drafts prepared with the help of an AI assistant. The OEIS policy on the use of AI requires the
  submitter to check and understand every line and does not allow AI-generated comment text, so check the NAME
  and write the comments yourself.

Cross-references to put in CROSSREFS (look up the numbers once more before submitting): A000255 (the condition
for t = 1 only; our a(n) for h = 1 is A000255(n−1)), A189281 (t = 2 only), A099152 (all t), A396796 (the same
with both diagonal directions), A002464.

REFERENCES or LINKS: V. Kotesovec, *Non-attacking chess pieces*, 6th ed., 2013, p. 647 (the rook with a semi-fers
and a semi-alfil; in the book this row starts at n = 1 and ends at n = 16). The book's link is already on the
page of A099152.

LINKS to the code: `https://github.com/SergeyChere/rook-to-queen/tree/main/range_counts` (a link to a tag or a
commit is safer than `main`).

EXTENSIONS: a(17)–a(23) are new; say in the entry that the terms up to a(16) agree with the book.

## Facts that are checked here (write comments in your own words)

- For n ≤ 3 the range covers the whole diagonal, so a(n) = A099152(n); this is compared by
  [`../check_sequences.py`](../check_sequences.py).
- Every extra forbidden pair can only remove permutations: for n ≥ 1, A099152(n) ≤ a(n) ≤ A000255(n−1) ≤ n!.
- a(n)/n! tends to exp(−2) = 0.1353… (Proposition 3 of the paper, Appendix C; a special case of the rule in
  Kotesovec's book, Section 12.1). The convergence is slow: at n = 23 the ratio of a(n)/n! to the limit is 1.138.
- A search (`range_counts/guess_recurrence.py`, 19 December 2026) found no linear recurrence of order up to 6 with
  polynomial coefficients of degree up to 5 for this row. That is a statement about the search, not about the
  sequence: a larger recurrence would need more terms.

## How the terms were obtained and checked

- n ≤ 11: an exhaustive search (`range_counts/counts_range.c`) and a dynamic program over rows
  (`range_counts/counts_range_dp.c`) agree. n = 12–14: the dynamic program agrees with a separate backtracking
  count (`time_range.c`). n ≥ 15: the dynamic program, run on the author's server.
- 20 December 2026: recomputed by two newly written programs of the same scheme: `range_counts/recheck/trange.c`
  (exact for n ≤ 14, modulo 2^64 for n = 15–22) and `range_counts/recheck/trange_dense.c` (the whole row, exactly,
  up to n = 23). No discrepancy.
- 22 December 2026: a brute force written separately from the definition (`independent_checks/counts/`) agrees
  with the table for n ≤ 12; this folder's `check_sequences.py` repeats a brute force for n ≤ 9 and a different
  count with the squares marked on the board for n ≤ 8.
- **Independent confirmation exists only for this row:** the book of Kotesovec, n ≤ 16, and the same row with two
  diagonals (A396796), which agrees with our table for n ≤ 23. For n ≥ 15 all our programs use one scheme, so
  their agreement checks the programs, not the scheme.

## A program for the PROG field

A plain brute force that anyone can read; it is slow (n! permutations) and is only for the first terms. The terms
for larger n come from the dynamic program above. `check_sequences.py` runs this text and compares it with the
table for n ≤ 9.

```python
from itertools import permutations
def a(n, h=2):
    return sum(all(p[i+t] - p[i] != t for t in range(1, h+1) for i in range(n-t))
               for p in permutations(range(n)))
```

## Before submitting

1. Run `python3 oeis/search_by_terms.py --only one_diagonal_h2` at home, or search the three windows listed by
   `--print-queries` by hand. Search on 18 December 2026 (by hand): not found. Fresh search: not done yet.
2. Check that the terms in the form are those of `data.txt` (a mistake in one digit is the commonest error).
3. Write NAME, COMMENTS and every note to the editors in your own words: the OEIS policy forbids an AI-written full
   text of comments and AI text in the editors' boxes, and for a translation into English it recommends a
   translation tool, not an AI. Decide which of the new entries you submit first (see the index): the five rows
   come from one program, so send one and ask before sending more.
4. Run the program of the PROG section yourself and be able to say what it does and where it stops: it tries all
   n! permutations (seconds at n = 10, minutes at n = 12), so it reproduces only the first terms. The policy does
   not accept programs that the submitter does not understand, their limits included.
