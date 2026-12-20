# Step 1: rooks and bishops together on the empty board: results (19 Dec 2026)

We counted the placements of r rooks and b bishops on the empty n×n board in which no piece attacks another,
for all compositions and separately by the colours of the bishops, for n = 1…11. The predictions were recorded
before the count: `PREDICTIONS1.md` (saved in the author's working repository at 14:07; the count came after).
Programs and data: the folder `count/`; the full analysis: `count/results/analysis.md`.

This is the detailed report on the first step, written right after the count. The summary of all steps and the
comparison with all predictions is `RESULTS.md`. The figures `figures/slice.png` and `figures/work.png` are not
in the repository: they are built by the command `python3 count/plots.py count/results figures`; the main slice
is shown in Fig. S2 of the Supplement.

Labels: the numbers are **computed** (two programs for n ≤ 8, one for n = 9…11 plus checks against the OEIS);
the estimates and explanations are heuristics, not proofs. On novelty: the literature found (step 0) has no
such count; we can only write "not found in the literature".

## 1. How we counted and how we checked

`count/armies.c` goes over the placements of the rooks and for each counts the bishops on the free squares
separately by colour (bishops of different colours do not attack each other, so their numbers multiply).
`count/brute.c` is a separate program of a simple search over the squares; it checks attacks directly against
the pieces already placed. Colours: the corner square (0, 0) is black, as in OEIS A274106.

Checks, all passed (`count/analyze.py`):

- for n = 1…8 both programs give identical tables in full (for n = 8, 319 numbers);
- rooks only: C(n, r)²·r! for all r;
- bishops only: the sums agree with A002465 (n bishops, n ≤ 11), A378590 (k bishops, n ≤ 4), and bishops on
  white squares only with A274106 (n ≤ 11);
- for even n the colour splits (k, b − k) and (b − k, k) agree;
- the 8×8 board has placements of 5 rooks and 7 bishops (48 of them), an example from the literature.

## 2. The main slice: n pieces, b bishops and n − b rooks

The number of placements M(n, b) for b = 0, 1, …, n (b = 0: rooks only, n!; b = n: bishops only, A002465):

```
n = 2:  2, 0, 4
n = 3:  6, 4, 4, 26
n = 4:  24, 24, 36, 120, 260
n = 5:  120, 168, 340, 872, 2016, 3368
n = 6:  720, 1184, 2860, 7672, 19004, 39176, 53744
n = 7:  5040, 9668, 27860, 85288, 224280, 491204, 871288, 1022320
n = 8:  40320, 88488, 294296, 1001736, 2938536, 7107240, 14086608, 22084888, 22522960
n = 9:  362880, 894964, 3362084, 12878872, 41738064, 111545960, 245689728, 443856576, 627386436,
        565532992
n = 10: 3628800, 9944400, 41552364, 175941088, 629714352, 1860504136, 4548450932, 9218596704,
        15307054956, 19700766368, 15915225216
n = 11: 39916800, 120208564, 552565644, 2579120124, 10140877080, 32942543572, 88767086712,
        199557385344, 374085842044, 574612107460, 679435499072, 496911749920
```

What is visible (figure `figures/slice.png`):

- Replacing a rook by a bishop almost always increases the number of placements, and strongly: for n = 11, from
  rooks only to the best composition, by a factor of 17 thousand.
- The largest number for n ≤ 8 is for bishops only, and for n = 9, 10, 11 for the composition "1 rook and n − 1
  bishops": on larger boards one rook instead of a bishop gives more placements.
- Small boards have dips: for n = 2 one rook and one bishop do not fit at all, for n = 3 the number first falls
  (6, 4, 4), for n = 4 the first two numbers are equal (24 and 24).
- One bishop and n − 1 rooks: the share M(n, 1)/(n·n!) is almost constant: 0.2741, 0.2740, 0.2743, 0.2740,
  0.2740, 0.2738 for n = 6…11.

## 3. Colours of the bishops

For even n the numbers are symmetric, for odd n they are not. Examples (white + black; black is the colour of the
corners):

```
n = 8, b = 3:  0+3: 98160    1+2: 402708     2+1: 402708     3+0: 98160
n = 8, b = 8:  1+7: 512      2+6: 224992     3+5: 4798464    4+4: 12475024   5+3: 4798464
               6+2: 224992   7+1: 512        (0+8 and 8+0 are impossible)
n = 9, b = 1:  0+1: 450388   1+0: 444576
n = 9, b = 9:  1+8: 1280     2+7: 1108960    3+6: 45680640   4+5: 246776752
               5+4: 233081664  6+3: 38099680  7+2: 783360    8+1: 656
```

On an odd board the compositions with more bishops on black squares have more placements (there is one more
black square, and all corners are black); at the edges the difference is almost twofold (1 + 8: 1280 against
8 + 1: 656 for n = 9). The most even splits have the most placements. All splits are in
`count/results/analysis.md`.

## 4. What fits

The largest number of bishops with r rooks (r = 0, 1, …, n) and the largest number of pieces:

```
n = 8:  14, 13, 11, 10, 9, 7, 4, 1, 0              : 14 pieces for r = 0, 1
n = 9:  16, 15, 14, 13, 11, 10, 8, 4, 1, 0         : 16 pieces for r = 0…3
n = 10: 18, 17, 15, 15, 14, 12, 11, 8, 4, 1, 0     : 18 pieces for r = 0, 1, 3, 4
n = 11: 20, 19, 18, 17, 16, 15, 14, 12, 9, 4, 1, 0 : 20 pieces for r = 0…6
```

- More than 2n − 2 pieces (the number of bishops alone that fit) do not fit with any composition
  (2 ≤ n ≤ 11), but an army of 2n − 2 pieces can also contain rooks: for n = 11, any number of rooks from 0 to 6.
- **4 rooks and 9 bishops on the 8×8 board.** Such placements exist; there are 56 of them (both programs and a
  separate pairwise check). The product 4·9 = 36 is larger than 5·7 = 35, the result for rooks with bishops in
  Jelliss's table for the problem of the largest product (step 0, from the page of the journal). Perhaps the
  page has a different rule or old data; this needs to be checked against the primary source. An example:

```
. R . . . . . .
. . . . R . . .
. . . R . . . .
B . . . . B . B
B . . . . . . .
. . . . . . R .
B . . . . . . .
B . B . . B . B
```

## 5. Predictions

- **P1: came true within the given band.** M(n, 1)/(n·n!) lies between 0.85·E(n) and 1.05·E(n) for n = 6…10
  (the ratio to the Poisson estimate is 0.90, 0.91, 0.93, 0.94, 0.94) and, as expected, below E(n). But no trend
  towards the limit 2/e² ≈ 0.271 is visible for these n: the share stays near 0.274 (0.2738 for n = 11). What
  the limit really is remains open; it can be checked by a fast separate count for one bishop for large n.
- **P2: came true, except for one caveat.** Growth up to b = n − 2 for n ≥ 5: yes; the largest value at b = n
  (n = 5…8) or b = n − 1 (n = 9…11): yes; for n = 8 the maximum is larger than 8! by a factor of 559 (predicted
  10²–10⁴): yes. "M(n, 1) > M(n, 0) for n ≥ 4" did not come true: for n = 4 the numbers are equal (24 and 24); for
  n ≥ 5 it holds.
- **P3: came true.** For n = 2 only "1 rook + 1 bishop" does not fit; for n = 3…11 every composition with
  r + b = n fits.
- **P4: came true in part.** The table for n = 10 was computed in 30 s (predicted: less than an hour). The growth
  of the time: 0.15 → 1.98 → 29.7 → 523.6 s for n = 8…11, that is by factors of 13, 15 and 18; the last step is
  larger than the predicted 13–15. And n = 11 was computed here in 9 minutes, not on the server.

## 6. How the difficulty of the count grows

The time grows by a factor of about 13–18 for each square of the side of the board, like the number of rook
placements that the program goes over (partial permutations). Within one board most of the work goes to the
middle compositions, about n/2 rooks, and the least to the edges (figure `figures/work.png`): this is the same
"hill" that is expected in the worst case too (step 2). This is a property of our method, not a proved
difficulty of the problem.

| n | 8 | 9 | 10 | 11 |
|---|---|---|---|---|
| time (2 cores) | 0.15 s | 2.0 s | 29.7 s | 523.6 s |

By this growth the 12×12 board will take about 2.5 hours here, less than an hour on a server with 8 cores.

## 7. For the OEIS search

The OEIS search by numbers is closed to automatic access, so it has to be done by hand. Rows for the search:

- all armies of any composition (n = 1…11): 3, 15, 127, 1545, 22959, 422075, 9492207, 252606925,
  7834286935, 278133225667, 11228736281327;
- one bishop and n − 1 rooks (n = 1…11): 1, 0, 4, 24, 168, 1184, 9668, 88488, 894964, 9944400, 120208564;
- two bishops and n − 2 rooks (n = 2…11): 4, 4, 36, 340, 2860, 27860, 294296, 3362084, 41552364, 552565644;
- the row n = 8 of the main slice: 40320, 88488, 294296, 1001736, 2938536, 7107240, 14086608, 22084888,
  22522960.

## 8. What next

- One bishop: a fast separate count for large n (this is a problem about permutations that avoid two lines), to
  check the limit 2/e² from P1.
- The 12×12 board on the author's server (`count/armies.c`, about an hour on 8 cores).
- Step 2: the worst case (the "hill" hypothesis); step 3: random boards.
