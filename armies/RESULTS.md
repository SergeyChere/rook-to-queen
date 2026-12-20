# Armies of rooks and bishops: results (19 Dec 2026)

An army is a set of rooks and bishops on one board in which no piece attacks another. The full account is in
Section 7 and Appendix D of the paper and in Sections S1.2 and S6 of the Supplement. This file collects the
summary, the comparison with all predictions and what did not go into the paper. The predictions were recorded
before the runs: `PREDICTIONS1.md` (the count on the empty board) and `PREDICTIONS2.md` (the rest).

Labels: **proved**, the proof is in Appendix D of the paper and the construction was checked by a program on
small instances; **computed**, exact numbers, with checks; **measured**, experiments on random boards. On
novelty: in the literature found, armies appear only as problems on the largest number of pieces; we can only
write "not found in the literature".

## 1. What was obtained

**Worst case (proved).** The problem "given the allowed squares and numbers r, b, is there an army of r rooks
and b bishops" is NP-complete (Theorem 5; a reduction from 3-SAT, `worst_case/army_reduction.py`). It remains
NP-complete for semi-bishops. If there are at most a fixed number k of pieces of one kind, the problem is solved
in polynomial time (Proposition 4). Check: 1500 random formulas for bishops and 1500 for semi-bishops, no
discrepancies; without the ballast the construction gives an army for 495 of 692 unsatisfiable formulas
(`worst_case/army_verify.log`).

**Count on the empty board (computed).** Armies of all compositions (r, b) with a split by the colours of the
bishops for n ≤ 11: `count/armies.c`, tables in `count/results/`, analysis in `count/results/analysis.md`. Two
programs for n ≤ 8; the edges were compared with OEIS A002465, A274106, A378590.

- The main slice (n pieces: n − b rooks and b bishops) grows with the number of bishops; the largest number is for
  bishops only for n ≤ 8 and for the composition "1 rook and n − 1 bishops" for n = 9, 10, 11.
- More than 2n − 2 pieces do not fit with any composition (2 ≤ n ≤ 11).
- On the 8×8 board 4 rooks and 9 bishops fit (56 armies); the product r·b is at most 36. In the problem of
  Jelliss (2005) for rooks and bishops the result 5 × 7 = 35 is given as the best found.
- Computing time: 0.15 s, 2 s, 30 s, 524 s for n = 8…11; n = 12 by estimate about 2.5 hours on two cores (not
  computed).

**One bishop (proved and computed).** An exact formula for the number of armies of n − 1 rooks and one bishop via
rook polynomials (Proposition 5; `count/one_bishop.py`); it agrees with the tables for n ≤ 11. The share
M(n, 1)/(n·n!) tends to 2/e² ≈ 0.27067: 0.27377 for n = 11, 0.27114 for n = 100, 0.27072 for n = 1000, 0.270695
for n = 2000 (2/e² = 0.270671…); the difference decreases like 0.048/n.

**Random boards (measured).** n = 12, 16, 20, 24; nine compositions; 47,430 boards with bishops and 46,230 with
semi-bishops (`random/run.py`, summaries in `random/summary.csv`, `random/summary_semi.csv`).

- One bishop changes nothing: an army of n − 1 rooks and a bishop exists only where n rooks fit, and on 6060
  common boards the answers differed on one.
- The threshold falls from rooks to bishops by about a factor of two (0.165 → 0.084 for n = 24).
- Boards invisible to both cheap checks occur only for mixed compositions: up to 32% of the unsolvable boards
  (a quarter bishops), about 20–29% for the "half" composition, 0% for one bishop.
- The number of CaDiCaL conflicts is largest in the middle and grows with the size: medians 233, 743, 2651, 6574
  for n = 12…24 and the "half" composition. CP-SAT solves the same boards in 10–44 conflicts (medians): this is a
  difficulty for resolution, not for the problem.
- With semi-bishops the hill is lower: 2.5–7.5% invisible for the "half" composition, a median of 617 conflicts
  for n = 24.
- In addition, n = 28 and 32, the edges and the "half" composition, 40 boards per point (`random/data_big/`,
  `random/summary_big.csv`, 3930 boards). For the "half" composition: thresholds 0.069 and 0.062; invisible 20%
  and 25% (17 of 84 and 19 of 77); median CaDiCaL conflicts 25,687 and 36,393, CP-SAT 65 and 79
  (`random/cpsat_compare_big.txt`). Six boards exhausted the limit of a million CaDiCaL conflicts; CP-SAT gave
  the answer for them.

**Weak bishops (computed).** Semi-bishops: armies of all compositions for n ≤ 10 (`count/semi.c`,
`count/results_semi/`); the edge b = n agrees with OEIS A187235. Bishops of range h: the main slice for n = 6, 7,
8 (`count/brute_range.c`, `count/results_range/`). Analysis: `count/results_weak.md`.

## 2. Comparison with the predictions

The count on the empty board (`PREDICTIONS1.md`):

- **P1: came true within the given band.** M(n, 1)/(n·n!) lies between 0.85·E(n) and 1.05·E(n) for n = 6…10 (the
  ratio to the Poisson estimate is 0.90, 0.91, 0.93, 0.94, 0.94) and below E(n). The limit 2/e² was confirmed
  later by the exact formula (P9).
- **P2: came true, except for one caveat.** Growth up to b = n − 2 for n ≥ 5: yes; the largest value at b = n
  (n = 5…8) or b = n − 1 (n = 9…11): yes; for n = 8 the maximum is larger than 8! by a factor of 559 (expected
  10²–10⁴): yes. "M(n, 1) > M(n, 0) for n ≥ 4" did not come true: for n = 4 the numbers are equal (24 and 24).
- **P3: came true.** For n = 2 only "1 rook + 1 bishop" does not fit; for n = 3…11 every composition with
  r + b = n fits.
- **P4: came true in part.** The table for n = 10 was computed in 30 s (expected: less than an hour). The growth
  of the time is by factors of 13, 15 and 18 per step (expected 13–15); n = 11 was computed here in 9 minutes,
  not on the server.

The rest (`PREDICTIONS2.md`):

- **P5 (thresholds): came true.** (a) p*(0) = 0.165 for n = 24 (expected 0.16–0.18). (b) p*(1) = p*(0) for every
  n. (c) p*(n)/p*(0) = 0.56, 0.54, 0.56, 0.51 for n = 12…24 (expected at most 0.6).
- **P6 (invisible boards): half.** Did not come true: for b = 1 and n = 24 at least 50% invisible boards were
  expected, but there are none at all: counting rejects all unsolvable boards. Came true: for b = n/2 there are
  invisible boards for every n (23, 24, 29 and 20%).
- **P7 (work of the solver): half.** Did not come true: the median number of conflicts was expected to be less
  than 1000 for all (n, b), but it is 1336 and 2651 for n = 20 (b = 5, 10) and 3198, 6574, 1438 for n = 24
  (b = 6, 12, 18). Came true: for n = 24 the largest median is for a composition inside (b = 12).
- **P8 (semi-bishops, count): came true.** The edge b = n agrees with A187235; the ratio for n = 8 is 17.4
  (expected 5–50).
- **P9 (one bishop): came true.** The formula agrees with the tables; the share decreases towards 2/e² and for
  n = 1000 differs from it by 0.00005 (expected less than 0.001).
- **P10 (worst case): came true.** No discrepancies; without the ballast there are false solutions, including for
  the formula (x) ∧ (¬x).
- **P11 (semi-bishops on random boards): came true.** The thresholds for b ≥ n/2 are lower than for bishops; there
  are fewer invisible boards for b = n/2 (4, 8, 5, 3% against 23, 24, 29, 20%); the median number of conflicts is
  smaller (85, 248.5, 384, 617 against 233, 743, 2651, 6574).

## 3. Changes of the plan during the work

- The SAT solver is called only if both cheap checks let the board through. The reason: on boards where the rooks
  lack a matching, CaDiCaL spent millions of conflicts. The pairs n = 12, 16, 20 and n = 24 with b = 0, 2 were
  computed before the second change (the solver was called after the check "separately"); the answers do not
  depend on the order, and the number of conflicts in the summary is taken only over the boards that passed both
  checks.
- The plan had sizes 32 and 40 for the edges and the middle. Sizes 28 and 32 were computed, with 40 boards per
  point instead of 100; size 40 was not computed.
- The comparison with CP-SAT was added after the main experiment, without a prediction.

## 4. Series for the OEIS search

Automatic search by terms on the OEIS website is closed; the search has to be done by hand.

- All armies of any composition (n = 1…11): 3, 15, 127, 1545, 22959, 422075, 9492207, 252606925, 7834286935,
  278133225667, 11228736281327.
- One bishop and n − 1 rooks (n = 1…20): 1, 0, 4, 24, 168, 1184, 9668, 88488, 894964, 9944400, 120208564,
  1573256664, 22139347684, 333689248832, 5359506228852, 91440571682568, 1650806463898980, 31453423252269488,
  630551718303142964, 13271353470135063480 (for n ≥ 12 by the formula of Proposition 5).
- Two bishops and n − 2 rooks (n = 2…11): 4, 4, 36, 340, 2860, 27860, 294296, 3362084, 41552364, 552565644.
- One semi-bishop and n − 1 rooks (n = 1…10): 1, 2, 11, 54, 337, 2398, 19455, 176942, 1784261, 19760358.
- The row n = 8 of the main slice: 40320, 88488, 294296, 1001736, 2938536, 7107240, 14086608, 22084888,
  22522960.

## 5. What has not been done

- The complexity of the completion of an army; a construction with few bishops and many rooks; the complexity
  for bishops of bounded range.
- A proof of the bound 2n − 2 on the number of pieces for all n.
- The count for n = 12 (`count/armies.c`, about 2.5 hours on two cores).
- A separate check by another program for n = 9…11 and an independent check of the proofs.
- Literature: when this file was written the book of Kotesovec could not be opened (it was checked later, for
  version 3.2: `../literature/kotesovec_check.md`); the papers of Jelliss and the book of Watkins have not been
  looked at in the original; the OEIS search by terms has not been done.
