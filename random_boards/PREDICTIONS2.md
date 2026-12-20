> Translated into English on 20 Dec 2026. The Russian original, written before the run, is kept in the git
> history of this file (commit f3dc500, 18 Dec 2026, 09:46 UTC−7; the correction at the end was added in commit
> a074d4b). The translation changes no number.

# The queens ladder, second pass: predictions before the run (18 Dec 2026)

Written before the run of `ladder2.py`. The first pass: `PREDICTIONS.md` and `LADDER.md`. The parameter p is
everywhere the share of **allowed** squares. A "blind" instance: there is no solution, but the local check L1,
counting (a linear program) and parity do not reject it.

## New rungs

- **Torus, d = 3** (`d3t`): rows, columns and diagonals (c − r) mod n; all three kinds of lines are mandatory
  (exactly one piece on each). This is an exact cover with three columns, as in the main class of the paper.
- **Torus, d = 4** (`d4t`): the diagonals (c + r) mod n are added, also mandatory.
- **Excluded diagonals**: squares are not blocked one by one; whole diagonals are blocked (the problem from the
  work of Gent, Jefferson, Nightingale, 2017). The parameter x = the number of excluded diagonals / n. For d = 4
  the diagonals are taken from both directions (4n − 2 in total), for d = 3 from one (2n − 1). The difference
  from that work: we have no rule for discarding instances with an almost empty row or column.
- **Between d = 3 and d = 4** (`between`): the second diagonal does not act everywhere; each diagonal r + c is
  active with probability q. For q = 0 this is the rung d = 3, for q = 1 queens.
- **Growth for d = 4** up to n = 64, blocked squares, p = c / n, a search limit of 20 million steps.

## Predictions

**Torus**

T0 (a statement, not a prediction; checked by code). On the torus for even n there is no placement for d = 3.
Counting does not see this (a fractional solution: 1/n on every square), and L1 does not see it. Parity sees it
for n ≡ 2 (mod 4) and is blind for n ≡ 0 (mod 4); in the second case there is a contradiction only modulo 4.

T1. The threshold (half of the instances have a solution) on the torus is higher than on the ordinary board. An
estimate by the first moment (the number of solutions × p^n = 1; the numbers of solutions are the OEIS sequences
A006717 and A007705):

| n | 11 | 13 | 17 | 19 | 23 |
|---|---|---|---|---|---|
| d3t, threshold p | 0.40–0.48 | 0.36–0.44 | 0.30–0.38 | 0.28–0.36 | 0.24–0.32 |
| d4t, threshold p | 0.68–0.80 | 0.53–0.65 | 0.50–0.60 | 0.49–0.58 | 0.45–0.54 |

T2. On both toroidal rungs at the threshold (the two grid points nearest to the threshold) the blind ones make up
at least half of the unsolvable ones. Parity rejects what L1 and counting do not see in less than 5% of the
unsolvable instances.

T3. The median number of search steps at the threshold grows with n on both rungs: for d4t at n = 23 it is larger
than at n = 13 by a factor of at least 10; for d3t by a factor of at least 3 (on the ordinary board for d = 3
there was no growth).

**Excluded diagonals**

E1. For d = 4 the threshold lies near x = 1 (in the work of Gent et al., near 1 for n up to 21, with discarding);
for us, without discarding, between 0.8 and 1.1 for n = 12, 16, 20.

E2. For d = 4 at the threshold the blind ones make up at least 20% of the unsolvable ones.

E3. For d = 3 the threshold lies between x = 0.5 and x = 0.9; the blind ones make up at most 5% of the unsolvable
ones.

**Between d = 3 and d = 4**

B1. The threshold in p grows with q monotonically; for n = 20: about 0.22 for q = 0, about 0.32 for q = 1, for
q = 0.5 between 0.25 and 0.29.

B2. The share of blind ones among the unsolvable ones (over all p together) grows with q monotonically: for q = 0
from 0.5 to 4% (1.5% in the first pass), for q = 1 from 15 to 30% (22% in the first pass), for q = 0.5 from 5 to
15%.

B3. There is no jump: each step of q by 0.25 changes the share of blind ones by less than 12 percentage points.

The points q = 0 and q = 1 are computed on new random instances, so this is also an independent repetition of the
first pass.

**Growth for d = 4**

S1. The threshold keeps the form p ≈ c / n with c between 6.4 and 7.2 for n = 40, 44, 48, 56, 64 (in the first
pass p·n ≈ 6.7–7.0 for n = 24…36).

S2. The median number of search steps at the threshold keeps growing by a factor of 2–3 for every four squares of
the side: for n = 48 between 10⁵ and 10⁶, for n = 56 between 5·10⁵ and 5·10⁶, for n = 64 more than 5·10⁶. For
n = 64 from 20 to 60% of the instances at the threshold hit the limit of 20 million steps, for n = 48 less than
10%.

S3. CaDiCaL solves all instances up to n = 64 in at most 2 million conflicts.

**What stronger checks see on the blind layer for d = 4**

PR0 (a statement). Projections onto any two coordinates (for example, only rows and columns) see nothing beyond
counting: if the linear program is feasible, every projection has a matching. This follows from the integrality of
the bipartite matching polytope; it is checked by code on blind instances.

PR1. Counting with probing (fix one candidate, recompute the linear program; remove a candidate for which it is
infeasible; repeat until a fixed point) rejects more than 80% of the blind instances for n = 12 and noticeably
fewer for n = 20 (at least 10 percentage points fewer).

## What counts as a refutation

T0: any discrepancy. T1: a threshold outside the given interval by more than 0.03. T2: fewer than half blind ones.
T3: growth smaller than stated. E1–E3, B1–B3, S1–S3, PR1: going beyond the given bounds. The failed predictions
will be reported in the same way as the successful ones.

---

*Correction of 18 Dec 2026 (the text of the predictions above did not change).* In the justification of T0 the
phrase "in the second case there is a contradiction only modulo 4" is inaccurate: for n divisible by 8, the
modulus 4 is not enough. The exact condition is that the modulus must be divisible by the largest power of two
dividing n (see `LADDER.md`). This does not affect the predictions themselves.
