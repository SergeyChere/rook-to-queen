> Translated into English on 20 Dec 2026. The Russian original, written before the count, is kept in the git
> history of this file (commit 44e4f0b). The translation changes no number.

# Step 1: predictions before the count (19 Dec 2026)

Written before the first runs of the counting program. The failed predictions will be reported in the same way
as the successful ones. The file was first saved on 19 Dec 2026 at 14:07 (UTC−7) in the author's private working
repository, before the count (the first tables were computed after that); it was moved here without changes.

## What will be counted

M(n; r, b_white, b_black) is the number of placements on the empty n×n board of r rooks, b_white bishops on white
and b_black bishops on black squares, in which no piece attacks another. Colours: the square (0, 0) in the upper
left corner is black, as in OEIS A274106; the white squares are those whose row and column numbers have an odd
sum. For odd n there are (n² + 1)/2 black squares, and all four corners are black.

The main slice is n pieces: M(n, b) = the sum of M(n; n − b, b_white, b_black) over b_white + b_black = b,
b = 0…n.

Method: a search over the placements of the rooks (partial permutations); for each, a count of the bishops on
the free squares (outside the rows and columns of the rooks and outside their diagonals), separately by colour,
by a dynamic program over the diagonals of one direction with a mask of the occupied diagonals of the other.
Check: a separate program of a simple search over the squares for n ≤ 6.

Checks, not predictions: for b = 0 the number equals n!; for r = 0 the sums agree with OEIS A002465 (n bishops),
A378590 (k bishops), A274106 (k bishops on white squares); for even n the splits (k, b − k) and (b − k, k) give
the same number; for n = 8, r = 5, b = 7 placements exist (the example of Jelliss and Ylikarjula).

## Predictions

**P1. One bishop and n − 1 rooks.** There are n·n! placements of the rooks, and there is one free square for the
bishop. The bishop fits if no rook stands on its diagonals. The Poisson estimate: the share of fitting ones is
E(n) = (1/n²)·Σ over the squares exp(−m/(n − 1)), where m is the number of other squares on the two diagonals of
the square. Hence M(n, 1) ≈ E(n)·n·n!, where

| n | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|
| E(n) | 0.305 | 0.300 | 0.296 | 0.293 | 0.291 |

Prediction: the exact share M(n, 1)/(n·n!) lies between 0.85·E(n) and 1.05·E(n), more likely below E(n) (for
the similar ménage problem the exact share for n = 8 is about 13% below the Poisson estimate). The limit as
n → ∞ by the same estimate is 2/e² ≈ 0.271; for n ≤ 10 it cannot be checked, only the trend.

**P2. The shape of the slice.** For n ≥ 5 the number M(n, b) grows with b at least up to b = n − 2; the largest
value is at b = n − 2, n − 1 or n. For n = 8 it is larger than 8! by a factor of 10²–10⁴. For n ≥ 4,
M(n, 1) > M(n, 0) (follows from P1).

**P3. What fits.** For n = 2 only the composition "1 rook + 1 bishop" does not fit. For n ≥ 3 every composition
r + b = n has a placement.

**P4. Time.** The full table for n = 10 is computed here (2 cores) in less than an hour; for each next n the time
grows by a factor of about 13–15, like the number of partial permutations, so n = 11 is already for the author's
server.
