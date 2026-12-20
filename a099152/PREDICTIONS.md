> Translated into English on 20 Dec 2026. The Russian original was written before the runs and is kept in
> the git history of this file: the first forecast in commit ab46aca (18 Dec 2026, 19:26 UTC−7), the
> refined forecast in commit c58f238 (19 Dec 2026, 01:40 UTC−7). The translation changes no number.

# Forecast before the count of new terms of A099152 (18 Dec 2026)

Written before the first run of the program `sqcount` for n = 23 and n = 24.

## What is known at this point

- OEIS A099152 (the number of permutations p for which all differences p(i) − i are distinct; it is also the
  number of placements of n rooks with one diagonal on an n × n board): on 18 Dec 2026 the entry has 23 terms,
  n = 0…22; the last one, a(22) = 162620408199641115, was added on 5 Dec 2026 (Vladeta Jovovic). Checked on
  the OEIS page on 18 Dec 2026.
- The program `sqcount.c` (the version of this commit) reproduced a(1)…a(21). For n ≤ 12 its partial sums
  by (the number of queens above the main diagonal, the sum of their offsets, whether there is a queen on the
  main diagonal) agreed with an independent enumeration of all placements (`brute_sums.c`).
- a(22) has not yet been recomputed by this version of the program; the recount is first in the queue.

## Forecast

Ratios of neighbouring terms: a(19)/a(18) = 12.4625, a(20)/a(19) = 13.1173, a(21)/a(20) = 13.7719,
a(22)/a(21) = 14.4273. Increments of the ratios: 0.6548, 0.6546, 0.6554.

| what | forecast | basis |
|---|---|---|
| P1. a(22), recount | 162620408199641115 (will agree with the OEIS) | the program agreed for all smaller n |
| P2. a(23) | 2.45·10¹⁸ within 0.5% (ratio 15.08 ± 0.02) | increment of the ratio ≈ 0.655 |
| P3. a(24) | 3.86·10¹⁹ within 1% (ratio 15.74 ± 0.04) | the same |
| P4. amount of work for n = 23 | about 3·10⁹ states, 40–90 minutes on two cores, up to 30 GB on disk | n = 21: 3.25·10⁸ states, 174 s, 2.5 GB; growth by a factor of 9.2 over two steps |

The forecast for a(23) and a(24) is only a check for a gross error: it does not replace an independent
recount. If P1 does not agree, the values for n = 23 and 24 are not published until the cause is found.

---

# Refined forecast for a(24) (19 Dec 2026, 01:40 author's time, UTC−7)

Written before the result of the count of a(24) was known: at this point we have only the rounds
s = 78…81 of 276 of the cloud run (`results/result_24_partial.txt`) and the same rounds from the author's
server.

**Where the refinement comes from.** On 12 Dec 2026 the preprint of Oakwood (certXiv:2612.00063) appeared;
it claims the growth rate of the sequence: a(n) = n!·exp(nV + o(n)), ρ = e^V = 0.6554531858683474…
The preprint was produced with the help of AI and is not refereed (details: `literature/range_search.md`).
The step 0.655 of the increments of the ratios, on which the forecast above is built, is exactly ρ: the ratio
a(n)/a(n − 1) is close to nρ.

**What the known terms show** (`growth_check.py`, output in `growth_check.txt`):

| n | a(n)/a(n − 1) − nρ | k(n) = n²·(a(n)/(nρ·a(n − 1)) − 1) | C(n) = a(n)/(n!·ρⁿ) |
|----|---------|---------|---------|
| 17 | 0.0086 | 0.224 | 1.5673 |
| 18 | 0.0082 | 0.226 | 1.5684 |
| 19 | 0.0089 | 0.258 | 1.5695 |
| 20 | 0.0083 | 0.252 | 1.5705 |
| 21 | 0.0074 | 0.237 | 1.5713 |
| 22 | 0.0073 | 0.246 | 1.5721 |
| 23 | 0.0069 | 0.243 | 1.5729 |

For n from 17 to 23 the value k(n) lies between 0.224 and 0.258.

**Forecast P5.** If ρ from the preprint is correct and k(24) lies in the interval from 0.22 to 0.27, then

- a(24)/a(23) lies between 15.7369 and 15.7383;
- a(24) lies between 38,597,830,906,852,937,043 and 38,601,180,133,789,424,230
  (that is, a(24) = 3.8599·10¹⁹ with a relative accuracy of about 5·10⁻⁵).

The earlier forecast P3 (ratio 15.74 ± 0.04) remains in force; P5 is forty times narrower. P5 checks two
things at once: the count of a(24) and the agreement with the growth rate from the preprint. If a(24) falls
within P3 but not within P5, this is not an error of the count: it means that the correction k(n) behaves
differently than for n ≤ 23, or that the value of ρ is inaccurate. As before, the forecast is a check for a
gross error and does not replace an independent recount.

**Forecast P6 (the constant factor).** The extrapolation of C(n) under the assumption C(n) = C + d/n from
neighbouring pairs for n from 16 to 23 gives values from 1.5867 to 1.5897. For n = 24 we expect C(24) between
1.5734 and 1.5737 (this is the same statement as P5, written differently). The existence of a constant factor
C is not proved; the numerical estimate 1.59 was published on the website Piece of DIY in October 2026.
