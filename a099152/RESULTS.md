# Results of the count of A099152 (18–19 Dec 2026)

The program is `sqcount.c`; the method is described at the start of that file, in Section 6.1 of the paper and in
Sections S4.2 and S4.5 of the Supplement. The forecast recorded before the run is `PREDICTIONS.md`. Machine:
2 cores, 7 GB of memory.

## Summary

| n | a(n) | status |
|---|---|---|
| 1…22 | agree with the OEIS | all 22 known terms reproduced |
| 23 | 2452698322587379741 | **new term**; confirmed by a separately written program (Meta AI) and by a repeated count on the author's server; checks below |
| 24 | 38599821607389728249 | **new term**, computed on 19 Dec 2026 on the author's server; checks in the section "a(24)" near the end of this file. On the cloud machine the first count was stopped at round s = 81 of 276 (section "For the local count of a(24)"); on 20 Dec 2026 the count was repeated there in full with the same result (section "Repeated count of a(24)") |

a(23)/a(22) = 15.08235. The value a(23) is less than 2⁶³; the counters did not overflow.

## Costs

| n | states | largest bucket | time on two cores | memory | disk |
|---|---|---|---|---|---|
| 14 | 102,531 | | 0.1 s | | |
| 15 | 402,909 | | 0.2 s | | |
| 16 | 920,158 | | 0.3 s | | |
| 17 | 3,684,059 | | | | |
| 18 | 8,461,552 | | | | |
| 19 | 34,358,082 | | | | |
| 20 | 79,182,736 | | | | |
| 21 | 325,107,650 | 15,751,824 | 174 s (first version) | 1.1 GB | 2.5 GB |
| 22 | 751,032,453 | 23,262,266 | 266 s | up to 3.0 GB | 2.3 GB |
| 23 | 3,111,473,537 | 136,713,572 | 1981 s (33 min) | up to 1.1 GB | buckets up to 6.5 GB, folder up to 9.3 GB |

For n = 23 the buckets were split into 8 parts (so less memory is needed than for n = 22), and the time was
measured while other computations (the range ladder) were running on the same machine. Empty cells of the
table were not measured.

## Checks

| No. | what was checked | outcome |
|---|---|---|
| 1 | known terms: the first version of the program gave a(1)…a(21), the working version a(22) | all 22 agree |
| 2 | partial sums (the number of pieces above the main diagonal, the sum of their offsets, whether there is a piece on the main diagonal) against an independent enumeration of all placements `brute_sums.c`, n = 4, 7–12 | agree |
| 3 | the first version, the working version without splitting the buckets, and the working version with a split into 8 parts and a threshold of 2000 records: partial sums for n = 1, 2, 3, 5, 8, 11, 13–17 | agree |
| 4 | the build without the use of symmetry (`-DNOSYM`) against the usual one: partial sums for n = 1–5, 8, 11–16; for n = 12 also against the enumeration | agree |
| 5 | the sum of the partial sums in `results/result_22.txt` (252 lines) and `results/result_23.txt` (290 lines) equals the total | yes |
| 6 | the check modulo 4 by a separate program `sym_mod4.c` (see below) | agrees for n = 1…24 (n = 24 on the author's server and again on 20 Dec 2026) |
| 7 | the forecast of the ratio a(23)/a(22) recorded before the run: 15.08 ± 0.02 | obtained 15.0824 |
| 8 | recount of a(23) by the build without the use of symmetry: the same method, but all states are stored, not one of each pair of symmetric ones | finished: the same value a(23), the same 290 partial sums and the same accumulated sums by rounds (`results/result_23_nosym.txt`); 6,222,804,995 states, largest bucket 273,424,605, 62 minutes on a busy machine, memory up to 1.1 GB, buckets on disk up to 13.1 GB |

### The check modulo 4

The problem has four symmetries: the identity, the transposition T, the rotation by 180° R and their product A
(the reflection in the anti-diagonal). A preserves every diagonal c − r, so the only placement fixed by A is
the one on the anti-diagonal. The placements that are not fixed by any symmetry fall into groups of four,
hence

a(n) ≡ fixT + fixR − 1 (mod 4),

where fixT and fixR are the numbers of placements symmetric under T and under R. They are counted by the
enumeration `sym_mod4.c`, which has nothing in common with `sqcount.c`. The table is `sym_mod4.txt`. For
n = 1…22 the residue agreed with the residue of the known a(n). For n = 23: fixT = 4,815,002,197,
fixR = 861,237,693, residue 1; the symmetric placements were counted when the value of a(23) was not yet
known, and the residue of a(23) is also 1.

The check catches an error with probability 3/4 if the error is random; it does not replace a full recount.

## Outcome of the forecast

| forecast | outcome |
|---|---|
| P1. The recount of a(22) will agree with the OEIS | came true |
| P2. a(23) = 2.45·10¹⁸ within 0.5%, ratio 15.08 ± 0.02 | came true: 2.4527·10¹⁸, ratio 15.0824 |
| P3. a(24) = 3.86·10¹⁹ within 1%, ratio 15.74 ± 0.04 | came true (19 Dec 2026): 3.8600·10¹⁹, ratio 15.73770 |
| P5 (19 Dec 2026). a(24)/a(23) between 15.7369 and 15.7383, from the growth rate in the preprint of Oakwood | came true: 15.73770 |
| P4. For n = 23 about 3·10⁹ states, 40–90 minutes, up to 30 GB on disk | the number of states and the disk came true (3.11·10⁹; 9.3 GB); the time did not: 33 minutes, faster than forecast |

## Agreement with the growth rate (19 Dec 2026)

On 12 Dec 2026 the preprint of Oakwood (certXiv:2612.00063) appeared: it claims a(n) = n!·exp(nV + o(n)),
ρ = e^V = 0.6554531858683474… The preprint was produced with the help of AI and is not refereed; details and
status are in `../literature/range_search.md`. Our search of 18 Dec missed it; the author pointed it out.

The check of the agreement of the known terms and of a(23) with this value is `growth_check.py`, output in
`growth_check.txt`:

| n | a(n)/a(n − 1) | minus nρ | n²·(a(n)/(nρ·a(n − 1)) − 1) | C(n) = a(n)/(n!·ρ^n) |
|----|---------|---------|---------|---------|
| 20 | 13.117320 | 0.0083 | 0.252 | 1.570499 |
| 21 | 13.771910 | 0.0074 | 0.237 | 1.571342 |
| 22 | 14.427299 | 0.0073 | 0.246 | 1.572141 |
| 23 | 15.082353 | 0.0069 | 0.243 | 1.572864 |

The extrapolation of C(n) under the assumption C(n) = C + d/n from neighbouring pairs for n from 16 to 23 gives
1.5867 to 1.5897; the numerical estimate of the factor on the website Piece of DIY (October 2026) is 1.59. The
step 0.655 of the increments of the ratios, on which the forecast P2 is built, is ρ.

What this means. The agreement is an argument for a(23): an error in the leading digits would be visible. It
does not catch an error in the trailing digits and does not replace an independent recount. In the other
direction it is also only agreement: we did not check the theorem of the preprint.

The forecast P5 for a(24) was written in `PREDICTIONS.md` and pushed to the repository before the result was
obtained.

## For the local count of a(24)

The count of a(24) on the working machine was started and stopped at round s = 81 of 276: by the author's
decision of 18 Dec 2026 he computes a(24) on his own machine. What the finished part of the count gave:

| what | value |
|---|---|
| command | `./sqcount 24 work24 2 16`: two threads, the buckets are split into 16 parts |
| states in the rounds up to s = 81 | 3,354,530,221; for n = 23 about a third of the count was done at this point, so about 9–10 billion in total are expected (estimate) |
| largest bucket | 200,509,587 records |
| memory | up to 2.2 GB |
| disk | buckets up to 20.8 GB; the folder with temporary files at least 21.5 GB (the measurements were rare). It is worth having 40 GB of free space |
| time | the rounds up to s = 81 took 38 minutes on a busy machine; the estimate for the whole count is about two hours on two cores |
| first partial sums | `results/result_24_partial.txt`, rounds s = 78…81 (up to s = 77 all sums are zero) |
| forecast of the value | a(24) ≈ 3.86·10¹⁹ within 1%, ratio a(24)/a(23) = 15.74 ± 0.04; refined forecast of 19 Dec 2026: ratio between 15.7369 and 15.7383 (`PREDICTIONS.md`) |
| residue modulo 4 | not finished here; `./sym_mod4 24 24` computes it on one core, by estimate in about an hour (for n = 20, 21, 22 the count took 14 s, 39 s and 3.6 min) |

Comparison with the saved partial sums can be done right after the first rounds, without waiting for the end
of the count:

```
grep -v "DONE 0$" work24/result_24.txt | head -12 | diff - results/result_24_partial.txt
```

What is worth knowing in advance:

- The value a(24) is greater than 2⁶⁴. The program keeps the total in 128 bits and prints it in full; the
  64-bit state counters are checked for overflow, and on overflow the program stops.
- The program is weakly parallel: in every round one bucket is much larger than the others, and one thread
  processes it. More threads hardly speed up the count. More parts (the fourth parameter) reduce the memory
  use.
- The count can be interrupted: repeating the same command continues it from the last finished round.
- a(25) needs about four times more: of the order of 40 billion states and 100 GB on disk (an estimate from the
  growth of the number of states on the step to an odd n).

## Caveats

1. The value a(23) was obtained by two separately written programs of one method (`sqcount.c` and the
   program of Meta AI, section below); all 290 partial sums agree. Checks 1–7, the recount without the use of
   symmetry (check 8) and the repeated count on the author's server also support it. On 20 Dec 2026 the
   program of Meta AI (the variant with less memory, `recount_meta_ai/a24/`) also confirmed a(24): all 328
   partial sums agree with `results/result_24.txt`. There is no recount by another method: an error in the
   method itself would be common to both programs. The natural way is a direct transfer of ColorSplit to one
   diagonal (`experiments/semi_cs.c`, another algorithm and other code) on a graphics accelerator. By the
   measurements of the prototype it is much more expensive: for n = 14 it needs 15 times more search steps
   than the same prototype for queens, for n = 12 eight times more.
2. Checks 2–4 were done for small n. An error that shows only for large n (for example, an overflow) is not
   caught by them; overflow is guarded by the check in the program itself, and for n = 23 the value a(n)
   still fits into 63 bits.
3. How the terms a(19)–a(22) in the OEIS were obtained could not be established from open sources; for them,
   the agreement with our program is the only cross-check known to us.

## How to reproduce

```
gcc -O3 -march=native -fopenmp -o sqcount sqcount.c
./sqcount 22 work22 2            # 5 minutes, 3 GB of memory, 3 GB on disk
./sqcount 23 work23 2 8          # about half an hour, 1.1 GB of memory, up to 10 GB on disk
diff <(grep -v ROUND work23/result_23.txt) <(grep -v ROUND results/result_23.txt)
```

## Recount of a(23) on the author's server (19 Dec 2026)

The same program on another machine (DigitalOcean, 8 vCPUs), with a different number of threads and bucket
parts: `./sqcount 23 work23 8 16`. The result is the same: a(23) = 2452698322587379741. The number of states
3,111,473,537 and the largest bucket 136,713,572 agree with the cloud run. A full comparison of the result file
by the command `diff work23/result_23.txt results/result_23.txt` found no difference: all lines agree, 290
partial sums, 254 round lines and the total.
The output of the command was not saved (the server had been deleted by then); the author reported the result
on 19 Dec 2026. This is reproducibility on another machine, not an independent recount.

## Recount of a(23) by a separately written program (Meta AI, 19 Dec 2026)

At the author's request the Meta AI agent wrote its own program of the same method and used it to compute
a(21), a(22) and a(23) on its own virtual machine. The program, the logs and our comparison are in the folder
`recount_meta_ai/` (description: `recount_meta_ai/README.md`).

| check | outcome |
|---|---|
| the program for n = 2…17 against the known terms | agree |
| a(21), a(22), a(23) in the logs | agree with the known ones and with ours |
| partial sums by (j, s): 252 for n = 22 and 290 for n = 23 against our `results/result_22.txt`, `results/result_23.txt` | all agree |
| our run of this program for n = 22 in full against its log | all numbers agree |
| our run for n = 23, the first 20 layers of 22, against its log | agree |

The program is organised differently (sorted arrays instead of hash tables, without the symmetry trick, its
own pruning), so this is a check of the implementation. The method is the same: it does not protect against
an error in the method itself.

## a(24) (19 Dec 2026, the author's server: DigitalOcean, 8 vCPUs, 16 GB)

**a(24) = 38599821607389728249.** Count `./sqcount 24 work24 2 16`: 7,201,186,222 states, largest bucket
200,509,587, disk up to 20.85 GB, 5587 s. The log of the rounds is `results/a24_droplet.log`.

Checks:

| check | outcome |
|---|---|
| residue modulo 4 by a separate program: fixT = 2430145085, fixR = 9106121793, residue 1 (count on the author's server; on 20 Dec 2026 repeated on the cloud machine in 51 minutes with the same numbers, the line was added to `sym_mod4.txt`) | a(24) mod 4 = 1, agrees |
| rounds s = 78…81: the number of states and the largest bucket agree with the cloud run | agrees |
| P3: ratio a(24)/a(23) = 15.74 ± 0.04 | came true: 15.73770 |
| P5: ratio between 15.7369 and 15.7383 (recorded before the result, commit c58f238) | came true: 15.73770, k(24) = 0.250 |

C(24) = a(24)/(24!·ρ²⁴) = 1.57355. There is no recount by another method. On 19 Dec 2026 we planned to do one
before submitting to the OEIS; on 20 Dec 2026 the author decided to submit the terms with a plain statement
that both programs use one method (see `OEIS_DRAFT.md`).

## Repeated count of a(24) (20 Dec 2026, cloud machine: 2 cores, 8 GB)

Done during the full recheck of the work (`../notes/RECHECK.md`). The program was built from a clean copy of
the repository.

**a(24) = 38599821607389728249, the same value.** Count `./sqcount 24 w24 2 32` (32 bucket parts instead of
16): 7,201,186,222 states, largest bucket 200,509,587, buckets on disk up to 20.85 GB, 5241 s (87 min; other
checks were running on the machine too), memory up to 1.2 GB (measured every 30 seconds, starting from round
s = 80).

| what was compared | outcome |
|---|---|
| total | agrees with the first count |
| number of states, largest bucket, size of the buckets on disk | agree with the first count |
| numbers of states by rounds (`results/a24_recheck.log` against `results/a24_droplet.log`) | agree in all rounds |
| partial sums of the rounds s = 78…81 against `results/result_24_partial.txt` | agree |
| the sum of all 328 partial sums | equals the total |

All partial sums are in `results/result_24.txt`: from the first count on the author's server there is no such
file in the repository, and now other programs have something to compare with. This is a check of
reproducibility on another machine and with another split of the data, not an independent recount: the program
is the same. A recount by a second program was done by Meta AI (`recount_meta_ai/a24/`, all 328 partial sums
agree); there is no recount of a(24) without the use of symmetry.
