> Translated into English on 20 Dec 2026. The Russian original, written before the runs, is kept in the git
> history of this file: P5–P10 in commit 44e4f0b (19 Dec 2026, 15:28 UTC−7), the addition P11 in commit 0146941
> (19 Dec 2026, 15:43 UTC−7). The translation changes no number.

# Armies of rooks and bishops: predictions for steps 2–4 (19 Dec 2026)

Written before the runs: random boards, semi-bishops, the limit for one bishop, the check of the worst-case
construction. The failed predictions will be reported in the same way as the successful ones. The results of
step 1 (the count on the empty board) are known by this time: `RESULTS1.md`.

## Random boards: what will be measured

An n×n board, each square is open independently with probability p. The problem (n, b): put n − b rooks and b
bishops on open squares so that no piece attacks another.

- Sizes n = 12, 16, 20, 24. Compositions b = 0, 1, 2, n/4, n/2, 3n/4, n − 2, n − 1, n.
- For each pair (n, b): a coarse pass over p = 0.02, 0.04, …, 0.30 (30 boards per point), then a fine one, 9
  values of p with step 0.005 around the place where half of the boards are solvable (100 boards per point). The
  threshold p* is the point where the share of solvable boards crosses 50% (linear interpolation on the fine
  grid).
- For each board: the exact answer (the SAT solver CaDiCaL; variables "rook on a square" and "bishop on a
  square", bans on attacks, the conditions "at least n − b rooks" and "at least b bishops"); the number of
  solver conflicts; two cheap checks:
  - *separately*: n − b rooks fit without the bishops and b bishops fit without the rooks (two matchings);
  - *counting*: a linear program in which pieces may be placed "in parts" (for each line and each square on it:
    the sum of rooks on the line plus a bishop on the square is at most 1, for rows and columns; the sum of
    bishops on the line plus a rook on the square is at most 1, for diagonals).
- An *invisible* board: there is no solution, but both checks let it through.
- If time remains: sizes 32 and 40 for the compositions b = 0, n/2, n.

The plan may change after trial runs (computing time); the changes will be named.

## Predictions

**P5 (thresholds).** (a) For n = 24 the threshold for rooks alone lies between 0.16 and 0.18 (in the paper on
queens, 0.168 for rooks). (b) One bishop does not make the problem easier: p*(1) ≥ p*(0) − 0.01 for every n.
Argument: the bishop gets the only square at the intersection of the free row and column; it must be open and
free of rooks along its diagonals. (c) Bishops alone are much easier than rooks alone: p*(n) ≤ 0.6·p*(0) for
every n.

**P6 (invisible boards).** At the edges (b = 0 and b = n) there are no invisible boards by construction: the
check "separately" is exact there. For b = 1 and n = 24 invisible boards make up at least 50% of the unsolvable
boards at the threshold: both checks are weak against a condition on one square. For b = n/2 the share of
invisible boards is positive for every n.

**P7 (work of the solver).** The median number of CaDiCaL conflicts at the threshold is less than 1000 for all
(n, b). For n = 24 the largest median is for a composition inside (0 < b < n), not at an edge.

**P8 (semi-bishops: the bishop attacks along the diagonals of one direction).** At the edge b = n the number of
placements equals OEIS A187235 (this is a check). Prediction: for n = 8 the ratio of the number of placements of
n semi-bishops to the number of placements of n bishops (22,522,960) lies between 5 and 50.

**P9 (one bishop and n − 1 rooks).** An exact formula via rook polynomials (a sum over the square of the bishop)
reproduces the numbers of step 1 for n ≤ 11 (a check). The share M(n, 1)/(n·n!) for n = 200, 500, 1000 decreases
towards 2/e² ≈ 0.27067 and for n = 1000 differs from this number by less than 0.001.

**P10 (worst case).** The hypothesis from the plan: the problem with blocked squares is NP-complete when both
numbers of pieces grow. The construction is from 3-SAT: the rooks choose the values of the variables (two squares
in a column), the bishop of each clause stands on one of three squares of a common diagonal, the square of a
literal lies in a row attacked by the rook of the "false" value; a "ballast" of three bishops in each column of a
clause keeps the rooks off the squares of the bishops. Expected: on random formulas there are no discrepancies
with a search over the values; without the ballast there are false solutions (for example, for the formula
(x) ∧ (¬x)).

## Addition (19 Dec 2026, before the run with semi-bishops)

Written after the first results for bishops (sizes 12–20), before the runs with semi-bishops.

**P11 (semi-bishops on random boards).** The same experiment (n = 12…24, the same compositions and boards), but
the bishop attacks along the diagonals of one direction. Expected: (a) the thresholds for b ≥ n/2 are lower than
for bishops (semi-bishops need less room); (b) the share of invisible boards for b = n/2 is positive, but
smaller than for bishops, for every n; (c) the median number of conflicts for b = n/2 is smaller than for
bishops, for every n.
