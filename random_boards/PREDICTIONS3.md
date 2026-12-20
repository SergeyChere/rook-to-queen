> Translated into English on 20 Dec 2026. The Russian original, written before the run, is kept in the git
> history of this file (commit 810655b, 18 Dec 2026, 19:37 UTC−7; the note at the end was added in commit
> c8440cd). The translation changes no number.

# Predictions before the third pass: a diagonal of bounded range (18 Dec 2026)

Written before the run of `ladder3.py range`. The author's idea: check where exactly the diagonal becomes a
problem by letting the piece attack along a diagonal 1 square away, then 2, 3 and so on up to n.

## What is measured

The piece is a rook that attacks along a diagonal at most h squares away; dirs = 1 is one diagonal (c − r),
dirs = 2 both. h = 0 is the rook, h = n − 1 the rook with one diagonal or the queen. An n × n board, each square
is allowed independently with probability p, and n pieces have to be placed. Sizes n = 12, 16, 20, 24;
h = 0, 1, 2, 3, 4, 5, 6, 8, n − 1; p from 0.10 to 0.60 with step 0.025; 100 instances per point (142,800 in
total). The threshold p* is the point where half of the instances are solvable (linear interpolation). An
"invisible" instance is an unsolvable one that neither the local check (L1), nor counting (a linear program),
nor parity rejects. Search steps are the nodes of the program `xc`.

## Grounds

- For rooks the threshold is set by empty lines: 2n(1 − p)^n = ln 2 gives p ≈ 0.256, 0.213, 0.184, 0.162 for
  n = 12, 16, 20, 24 (an estimate, not a measurement).
- The second pass (`LADDER.md`, n = 20): the full single diagonal has threshold 0.225 and 1.9% invisible; queens
  have threshold 0.32 and 32.5% invisible.
- The first moment: the number of placements for small h is about n!·e^(−h) for one diagonal and n!·e^(−2h) for
  two, so the first-moment threshold grows like e^(h/n) and e^(2h/n). For one diagonal it stays below the
  empty-line threshold; for two it overtakes it at h of the order of n/4.
- In the worst case the problem with blocked squares is NP-complete already for h = 1 (the construction and the
  check are in `queens_paper/code/range_reduction.py`, done before this run). The run answers another question:
  when does the diagonal become noticeable on random boards.

## Predictions

| No. | prediction |
|---|---|
| P1 | For each n and each number of directions the threshold p*(h) does not decrease in h (within 0.02). |
| P2 | One diagonal: p*(n − 1) − p*(0) ≤ 0.06 for n = 16, 20, 24 (the threshold hardly moves). |
| P3 | Two diagonals: p*(n − 1) − p*(0) ≥ 0.12 for n = 16, 20, 24; half of this rise is reached for h from 3 to 6 (n = 16 and 20). |
| P4 | Range 1 is statistically invisible: \|p*(1) − p*(0)\| ≤ 0.02 for all n and both numbers of directions; for h = 1 at most 5% of the unsolvable instances at the grid point at the threshold are invisible. |
| P5 | The share of invisible ones at the threshold: two diagonals, full range, n = 20, at least 25%; one diagonal, full range, n = 20, at most 8%; for two diagonals the share does not decrease in h (within 7 percentage points). |
| P6 | The median number of search steps at the point at the threshold: two diagonals, full range, at least 5 times more than for rooks (n = 20 and 24); one diagonal, full range, at most 3 times more. |
| P7 | For h = 0 no unsolvable instance passes counting (this is a theorem; the implementation is checked); for h = 1 the whole run will contain at least one unsolvable instance that passes counting. |

## Separate small experiments (also before the run)

| No. | prediction |
|---|---|
| T1 | The number of placements on the empty board for h = 1: one diagonal gives OEIS A000255 (permutations without p(i+1) = p(i) + 1), two give A002464 (Hertzsprung's problem). Checked by the program `counts_range.c` for n ≤ 12. |
| E1 | Completion for h = 1 (one diagonal): on boards with n ≤ 10, admissible partial placements that cannot be completed exist only for a small number of free rows, at most 5. Ground: a piece of range h closes at most 2h squares in another row; the general estimate via the local lemma gives completability for 64h + 1 free rows, and the true bound must be much lower. |

The failed predictions are reported in the same way as the successful ones.

---

Note of 18 Dec 2026, after the run (the text above did not change): when the repository was prepared for
publication, the folder `queens_paper/code/` became `code/`, and `queens_paper/count/` became `count/`. The
outcome of the predictions is in `LADDER.md`. (Added at the translation: on 20 Dec 2026 `code/` became
`worst_case/`, and `count/` was split into `a099152/` and `range_counts/`.)
