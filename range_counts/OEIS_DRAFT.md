# Draft of new OEIS entries: a rook with a diagonal of bounded range (not submitted)

**Status on 22 Dec 2026.** The version of each entry that is meant for submission is in [`../oeis/`](../oeis/): one
folder with a README for each row, with ASCII NAME lines, the DATA field cut to the 260 characters that the
OEIS Style Sheet asks for (for the first row that is 23 terms; a(23) goes into a b-file), `data.txt`, `bfile.txt`,
and the rules of the OEIS that matter (sending a draft for review, editing slots, the policy on the use of AI).
This file is the earlier combined draft; its term lists are still checked against `range_all.txt` by
`check.py`, and so they give all the terms of each row, also where they do not fit into DATA. The wording here was
drafted with the help of an AI assistant: the OEIS policy on AI asks the submitter to write comments himself and
to understand every line, so treat it as notes.

The model for the layout is A396796 ("Number of ways to place n nonattacking rook-plus-range-2-diagonal pieces on
an n X n chessboard with rotations and reflections counted separately", offset 0). The DATA terms for n ≥ 15
were computed on 19 Dec 2026 on the author's server by the same program (`results/range_droplet/`); the row
A396796 for n ≤ 23 agreed with the b-file of the entry. On 20 Dec 2026 all terms were recomputed by newly
written programs of the same dynamic program (`recheck/`): the terms up to n = 22 by a second program, and both
rows h = 2 up to n = 23 also by a third one, exactly; there are no discrepancies. The quick check of all five
rows against `range_all.txt` and the known sequences is `python3 range_counts/check.py`. Before submission,
check once more with an OEIS search that the rows are not there: the topic is new, A396796 appeared on
2 Sep 2026.

Definition of the piece. A rook with a diagonal of range h attacks along its row and column, and along a
diagonal only the squares at distance at most h. For two diagonals: permutations p with |p(i+t) − p(i)| ≠ t
for 1 ≤ t ≤ h. For one diagonal: p(i+t) − p(i) ≠ t for 1 ≤ t ≤ h. For n ≤ h + 1 the restriction covers the
whole diagonal, so a(n) equals A099152(n) or A000170(n).

## One diagonal, h = 2

NAME: Number of permutations p of [n] such that p(i+t) − p(i) <> t for t = 1, 2 (nonattacking rooks that
also attack up to 2 squares along one diagonal direction).

Terms (n = 0..23; the DATA field takes the first 23 of them, see [`../oeis/one_diagonal_h2/`](../oeis/one_diagonal_h2/)):
1, 1, 1, 3, 8, 30, 157, 1048, 7929, 68251, 660232, 7069407, 82948157, 1058074881,
14574813942, 215575225911, 3407132220806, 57297666954631, 1021483869401190, 19241858439177545,
381867237059332778, 7963188457134665417, 174076897218450173977, 3980526409884799058207

CROSSREFS: A000255 (t = 1 only, offset shifted), A189281 (t = 2 only), A099152 (all t), A396796.

What is already published. The terms a(1)…a(16) of this row are in the book of V. Kotesovec, Non-attacking
chess pieces, 6th ed., 2013, p. 647 (the rook with a semi-fers and a semi-alfil; in the book the row starts at
n = 1); all 16 numbers agree with ours. Only a(17)…a(23) are new. The entry needs a reference to the book
(REFERENCES or LINKS), and EXTENSIONS or the note for the editors should say that the terms up to n = 16 are
taken from the book and confirmed, and the later ones were computed anew. The rows h = 3 and h = 4 (for one
and for two diagonals) are not in the book (checked on 19 Dec 2026).

## One diagonal, h = 3

DATA (n = 0..19): 1, 1, 1, 3, 7, 23, 104, 625, 4446, 35887, 332695, 3451519, 39474991, 493046217,
6671940717, 97190501908, 1515896926936, 25199348865019, 444675889028552, 8300567134868874

## One diagonal, h = 4

DATA (n = 0..17): 1, 1, 1, 3, 7, 23, 86, 452, 2819, 21283, 187514, 1867270, 20645594, 250445635,
3305519528, 47134354131, 721722431285, 11806182209759

## Two diagonals, h = 3 (the range-3 analogue of A396796)

NAME: Number of ways to place n nonattacking rook-plus-range-3-diagonal pieces on an n X n chessboard.

DATA (n = 0..19): 1, 1, 0, 0, 2, 10, 24, 96, 612, 4268, 32100, 285268, 2937150, 34040108, 435427406,
6074760940, 91561906608, 1480891461918, 25557754647426, 468480032026130

## Two diagonals, h = 4

DATA (n = 0..17): 1, 1, 0, 0, 2, 10, 8, 56, 304, 1820, 12000, 88712, 830700, 8989664, 108701428,
1443294456, 20812451098, 324156199246

## Common to all

- FORMULA (for all rows): a(n)/n! → exp(−h) for one diagonal and exp(−2h) for two. This is a special case of
  the general rule from the book of Kotesovec (2013, Section 12.1, pp. 622–624): a rook with leapers that
  together attack m squares gives the limit exp(−m/2); the entry should cite it (for us m = 2h and m = 4h; the
  proof of our case is Appendix C of the paper). The convergence is slow: for n = 23 and h = 2 the ratio to the
  limit is 1.14 and 1.10.

- Program: `counts_range_dp.c` (a dynamic program over the rows; the state is the occupied columns and the
  columns of the last h rows); the comparison is done by `range_tools.py`.
- A triangular entry T(n, h) for all h at once is possible (on the model of A333706, where only the distance
  exactly k is forbidden); it is worth proposing together with the separate rows or instead of them.
- The author of the entries is Sergii Cherepanov. The LINKS field is a link to the folder of the repository
  (the repository was renamed on 20 Dec 2026 from `test` to `rook-to-queen`; a link to a specific commit or tag
  is safer):

  ```
  Sergii Cherepanov, <a href="https://github.com/SergeyChere/rook-to-queen/tree/main/range_counts">Programs and checks for T(n, h)</a>, 2026.
  ```

- What is missing, and what is worth saying plainly: for n ≥ 15 all programs compute by one scheme (a dynamic
  program over the rows); their agreement checks the implementation, not the scheme. Only the row h = 2 has
  an independent confirmation: A396796 for two diagonals and the book of Kotesovec up to n = 16 for one.
