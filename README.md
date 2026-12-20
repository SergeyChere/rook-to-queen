# Queens between P and NP-completeness: where the hardness appears

Paper, proofs, programs and data. Preprint, version 3.3 (20 December 2026).

**Main conclusion: the worst case and typical boards diverge.** In the worst case NP-completeness
appears at the first step away from the rook: blocked squares are NP-complete already for a rook that
attacks one neighbouring square along a diagonal of one direction, and completion is NP-complete for
the whole diagonal of one direction while polynomial for every fixed range. On random boards one
diagonal stays easy at every range, and hardness becomes noticeable only near the queen. Joining the
rook and the bishop in one piece is not needed: rooks and bishops as separate pieces on one board are
already NP-complete with blocked squares (Section 8 of the paper).

The paper (24 pages in English, 25 in Russian) contains the setting, the results with the numbers, the full proofs and the
conclusion. The checks by programs, the details of the counting and of the measurements, the full tables
and the literature review are in a separate file, the Supplement (25 pages in English, 26 in Russian).

- English: [`paper/Queens_P_NP_EN.pdf`](paper/Queens_P_NP_EN.pdf), Supplement: [`paper/Queens_P_NP_Supplement_EN.pdf`](paper/Queens_P_NP_Supplement_EN.pdf)
- Russian: [`paper/Queens_P_NP_RU.pdf`](paper/Queens_P_NP_RU.pdf), Supplement: [`paper/Queens_P_NP_Supplement_RU.pdf`](paper/Queens_P_NP_Supplement_RU.pdf)
- Русское описание репозитория: [`README.ru.md`](README.ru.md)

A queen is a rook plus two diagonal directions. For rooks, placement problems with extra input
(blocked squares, completion of a partial placement) are easy; for queens they are NP-complete
(Gent, Jefferson, Nightingale, 2017). The paper asks where between rooks and queens the hardness
appears, and walks from the rook to the queen in two ways: by adding diagonal directions and by
lengthening the diagonal. Nothing is claimed about P versus NP.

## Results

**Worst case (proved in the paper, checked by code on small instances).**

| piece | blocked squares | completion |
|---|---|---|
| rook | P | P |
| rook + diagonal of any fixed range h ≥ 1 (one or two directions) | NP-complete (Theorem 4) | P (Proposition 2) |
| rook + one whole diagonal ("semi-queen") | NP-complete (Theorem 2) | NP-complete (Theorem 3) |
| queen | NP-complete (Gent et al., 2017) | NP-complete (Gent et al., 2017) |
| rooks and bishops on one board as separate pieces (an army, Section 7) | NP-complete (Theorem 5) | open |

For the semi-queen on a *sub-board* with excluded diagonals the hardness is known in other terms
(binary tomography with three directions: Brunetti, Del Lungo, Gritzmann, de Vries, 2008). We did not
find the whole-board statements in the literature; this does not prove that they are new. After a
separate search on 19 December 2026 we did not find Theorem 4 either; the closest results are listed in
Section 3.4 of the paper and Section S7 of the Supplement. The qualitative part of Proposition 2 follows from a known theorem (Coulson,
Perarnau, 2017); what remains ours there is the explicit constants and the exhaustive search on small
boards.

**Counting.**

- New terms of [OEIS A099152](https://oeis.org/A099152) (placements of n semi-queens on the empty
  board): **a(23) = 2,452,698,322,587,379,741** and **a(24) = 38,599,821,607,389,728,249** (a(24) was
  computed by the author on a rented server; it agrees modulo 4 and with the forecast committed before
  the run). The program reproduces all 22 known terms. a(23) was confirmed by a separately written
  program of the same method, written and run by Meta AI (`count/recount_meta_ai/`): all 290 partial
  sums agree with ours. The same 290 partial sums came out of the repeated computation of a(23) on the
  author's server and of a recount without the symmetry trick; a check modulo 4 by a separate program
  agrees for both terms. a(24) was confirmed by the same separately written program of Meta AI (all 328 partial sums agree,
  `count/recount_meta_ai/a24/`) and by a repeated run on another machine; neither value has been
  recomputed by a different method yet. The values agree with the growth rate 0.65545… claimed in
  the preprint of Oakwood (certXiv:2612.00063, December 2026; not refereed): `count/growth_check.txt`.
- T(n, h), the number of placements of n rooks whose diagonal attack reaches h squares, for all
  n ≤ 14, and for h = 2, 3, 4 up to n = 23, 19, 17 (`count/range_all.txt`). The rows h = 1 and h = n − 1 are known sequences, the row h = 2 with
  two diagonals is [A396796](https://oeis.org/A396796); the rows h = 2, 3, 4 with one diagonal and
  h = 3, 4 with two were not found in the OEIS on 18 December 2026. The row h = 2 with one diagonal is in the
  book of Kotesovec (2013) up to n = 16; its new terms are those for n from 17 to 23.
- For a fixed range h the share T(n, h)/n! tends to e^(−h) with one diagonal and to e^(−2h) with two
  (Proposition 3; a standard argument, a special case of a general rule in the book of Kotesovec, 2013). 90% of the effect of the whole diagonal is reached at a range
  of 0.54–0.70 of the side of the board; this is explained by counting pairs of squares: 90% of the
  pairs of squares of one diagonal lie at a distance of at most 0.54 of the side
  (`count/pair_count.txt`).

**Measurements on random boards** (three "ladders", predictions recorded before the runs): one diagonal
stays easy for solvers at every range; with two diagonals hardness builds up gradually as the range
becomes comparable with the side of the board.

**Armies of rooks and bishops** (Section 7 and Appendix D, details in Supplement S6; added last, see "What is verified").
An army is a set of rooks and bishops on one board in which no piece attacks another.

- Worst case: with blocked squares, the question "is there an army of r rooks and b bishops" is
  NP-complete (Theorem 5, a reduction from 3-SAT), although for rooks alone and for bishops alone it is
  solved by a matching. It stays NP-complete for bishops that attack along one diagonal direction, and
  it is polynomial while the pieces of one kind are at most a fixed number (Proposition 4). In the
  literature we found, mixed armies occur only as problems about the largest number of pieces; we found
  neither a complexity result nor counts. This does not prove that they are new.
- Counting on the empty board: the armies of all compositions, split by the colours of the bishops,
  for n ≤ 11. For 8 × 8 the numbers of armies of 8 − b rooks and b bishops are 40320, 88488, 294296,
  1001736, 2938536, 7107240, 14086608, 22084888, 22522960. From n = 9 on, one rook and n − 1 bishops
  give more placements than bishops only. No army has more than 2n − 2 pieces (2 ≤ n ≤ 11). On 8 × 8
  four rooks and nine bishops fit (56 armies), and the product r·b never exceeds 36.
- One bishop: an exact formula for the number of armies of n − 1 rooks and one bishop
  (Proposition 5); its share among the n·n! pairs "placement of n rooks, chosen rook" tends to
  2/e² ≈ 0.2707.
- Random boards (n = 12–24, nine compositions, about 94 thousand boards): one bishop changes nothing;
  the instances that both cheap checks miss occur only for mixed compositions (up to 32% of the
  unsolvable boards); the work of the SAT solver CaDiCaL peaks at the half-and-half composition, while
  the solver CP-SAT answers the same boards in tens of conflicts. Two of the predictions recorded
  before the runs failed; they are reported in Supplement S6.5 and in `armies/RESULTS.md`.

## Layout

| path | what it is |
|---|---|
| `paper/` | the paper and the Supplement (PDF, English and Russian), their source text `src/`, the typesetting template `tex/`, the fonts `fonts/`, the figures `figures/`, the build script `build.py` and the check of the tables against the data `tables.py` |
| `code/` | the reductions of Theorems 2–5 and their verification, with logs |
| `count/` | counting: A099152 (`sqcount.c`, results, partial sums, the forecast recorded before the run; the Meta AI recount in `recount_meta_ai/`) and T(n, h) (`counts_range*.c`, `range_all.txt`; the second check by newly written programs in `recheck/`); drafts of the OEIS entries; `LOCAL_RUN.md` — how to extend the computations |
| `queens/` | the measurement ladders: programs, data (CSV), predictions and the report `LADDER.md` |
| `armies/` | armies of rooks and bishops: the counts on the empty board (`count/`), the experiments on random boards (`random/`), the predictions recorded before the runs and the report `RESULTS.md` |
| `literature/` | literature reviews, the report of the full literature check (18 December) and the separate search for the bounded-range diagonal and the growth of A099152 (`range_search.md`, 19 December) |
| `lib/` | shared modules `cform.py` and `army.py`, and the exact cover solver `xc.c` |
| `zenodo/` | metadata for the Zenodo record and the script that builds the archive |
| `RECHECK.md` | report on the full recheck of the work of 20 December 2026 (in Russian): what was checked, what was corrected, what remains unverified |

The paper is in English and in Russian. The working notes inside the folders (`README.md`,
`RESULTS.md`, `LADDER.md`, the literature reports) are in Russian.

## Reproducing

Requirements: gcc; Python 3 with the packages of `requirements.txt` (`pip install -r requirements.txt`);
pandoc and XeLaTeX from TeX Live (only to rebuild the PDFs; the fonts and the Russian hyphenation
patterns are in `paper/`).

All numbers of Section 7 (armies) are recomputed and compared with the archive by one command,
`python3 armies/recompute.py all` (about 45 minutes on two cores; `quick` takes a minute). Instructions:
`armies/LOCAL_RUN.md` (in Russian).

```
python3 code/reduction.py verify              # reductions of Theorems 2 and 3, about 10 s
python3 code/range_reduction.py verify        # reduction of Theorem 4, a few seconds
python3 queens/ladder3.py check               # the board builder of the range ladder, a few seconds
python3 code/army_reduction.py verify         # reduction of Theorem 5 and Proposition 4, about 20 s

cd count
gcc -O3 -march=native -fopenmp -o sqcount sqcount.c
./sqcount 20 work20 2                         # A099152(20), about a minute
./sqcount 23 work23 2 8                       # a(23): about half an hour, 1.1 GB of memory, 10 GB of disk
gcc -O3 -march=native -o counts_range_dp counts_range_dp.c
./counts_range_dp 4 14 2 2 2                  # T(n, 2) with two diagonals, compare with A396796
python3 recheck/check_range.py small          # all T(n, h) for n <= 14 by two other programs, about 9 minutes
python3 recheck/check_dense.py                # the row h = 2 up to n = 23 by a third program, about 4 minutes, 3.2 GB of memory
cd ..

cd armies/count
gcc -O3 -march=native -fopenmp -o armies armies.c
./armies 8                                    # all armies on the 8 x 8 board, well under a second
python3 one_bishop.py                         # the formula for one bishop, about two minutes
cd ../..

python3 paper/tables.py                       # Table 4 and Tables S6, S7, S10, S14-S18 are checked against the data
python3 paper/figures/make_figures.py && python3 paper/build.py   # the figures and all four PDFs
```

Details: `count/README.md`, `count/RESULTS.md`, `count/LOCAL_RUN.md`, `queens/LADDER.md`,
`armies/README.md`, `armies/RESULTS.md`, `armies/LOCAL_RUN.md`.

## What is verified and what is not

- Theorems 2–4: every step of the reductions is implemented and compared with exhaustive search or a
  SAT solver on thousands of small instances (`code/verify.log`, `code/range_verify.log`); no
  discrepancies. The proofs have not been independently refereed.
- Proposition 2: proof in the text (local lemma); the exhaustive search on small boards
  (`count/complete_range_*.txt`) agrees with it, and the true bound is much lower than the proved one.
- Proposition 3: proof in the text; it agrees with the exact terms of A396796 up to n = 24 and with a
  Monte Carlo count on boards up to 400 × 400 (`count/pair_count.txt`, `count/mc_limit.txt`).
- a(23), a(24): see above; `count/RESULTS.md` lists every check and its outcome.
- T(n, h): exhaustive search for n ≤ 11, a dynamic program for n = 12–14, cross-checked by a second
  exhaustive search; the row h = 2 with two diagonals agrees with A396796 up to n = 23, and with one
  diagonal with the book of Kotesovec (2013) up to n = 16. In the recheck of 20 December 2026 all values
  were recomputed by newly written programs (`count/recheck/`): exactly for n ≤ 14, for n from 15 to 22
  by a second program of the same dynamic programming scheme, modulo 2⁶⁴, and the whole row h = 2 up to
  n = 23 also by a third program, exactly; no discrepancies. All these programs use one scheme; there
  is no other independent confirmation for n ≥ 15 (Supplement S3.4).
- Literature: part of the sources was read only as abstracts or through secondary sources; the level
  of verification of every source is marked in `literature/`.
- Armies (Section 7): the reduction of Theorem 5 and the algorithm of Proposition 4 are compared with
  a SAT solver and with exhaustive search on thousands of small instances (`code/army_verify.log`); no
  discrepancies. The counts were made by two programs for n ≤ 8 and by one for n = 9–11; the edges
  agree with OEIS A002465, A274106, A378590 and A187235. A recount from a clean copy of the repository
  with `armies/recompute.py all` reproduced every number. This section was written in one day: it was
  not recomputed by the second AI system or by the author, the proofs have not been independently
  refereed, and the sequences have not been searched for in the OEIS by their terms.
- Predictions that failed are reported like the ones that held (`queens/LADDER.md`,
  `armies/RESULTS.md`).
- Open questions: Section 9 of the paper and Section S8 of the Supplement.

## How this work was done

The work went through four stages (details in Section 10.3 of the paper).

1. **Hypotheses** were tested by the author together with Claude, an AI model by Anthropic. The
   direction and the central ideas are the author's: to go from the simple to the hard and find the
   step where NP-completeness appears; to shorten the diagonal to 1, 2, …, n squares; to look at how
   the number of placements depends on the range; to carry ColorSplit over to one diagonal and extend
   A099152; to put rooks and bishops on one board as separate pieces. The literature search, the
   reductions and the proofs are Claude's.
2. **Computations with Claude.** The author decided what to compute; Claude wrote the programs and
   computed A099152 up to n = 23 and T(n, h) up to n = 14 on a cloud machine.
3. **A separate check by another AI.** Meta AI recomputed a(21)–a(23) with its own program of the same
   method; all partial sums agree (`count/recount_meta_ai/`).
4. **The author's own check.** On a rented server (DigitalOcean) the author computed a(24) and T(n, h)
   for n > 14 and repeated the computation of a(23), comparing all partial sums. The author searched
   the OEIS for the rows T(n, h) himself and himself found the preprint on the growth rate of A099152,
   which Claude's search had missed.

Section 7 on armies was added on 19 December 2026, after these stages. The idea and the setting are
the author's; Claude did the reduction, the proofs, the programs, the counts and the experiments in one
day. Stages 3 and 4 were not carried out for this section.

## Related work of the author

ColorSplit: counting n-queens solutions by splitting the board into colors,
[doi:10.5281/zenodo.23901119](https://doi.org/10.5281/zenodo.23901119). The counting method of
Section 6 is ColorSplit carried over from queens to one diagonal; the programs and values of that work
are not used here.

## Version history

- 1.x (18 December 2026): the first versions.
- 2.0: restructured; a short main text with figures, the proofs, checks and literature in Appendices A–F.
- 2.1: the recount of a(23) by Meta AI and by the author's server; the section on how the work was
  done split into stages; Fig. 1 with all combinations of range and directions.
- 2.2: a short remark on bishops (Section 3.1).
- 3.0: Section 7 on rooks and bishops on one board as separate pieces (armies).
- 3.1: shortened from 48 to 24 pages with a main conclusion (Section 8); the checks, details, full tables
  and the literature review moved to the Supplement. The statements and their numbers did not change;
  the old and the new numbers of sections, tables and figures are matched in `literature/README.md`.
- 3.2: the book of Kotesovec, Non-attacking chess pieces (6th ed., 2013), checked in full. Proposition 3
  is a special case of a general rule given there (Section 12.1 of the book), now cited in Section 5,
  Section 1.3, Appendix C and Section S3.2; the row h = 2 for one diagonal is in the book up to n = 16
  (all 16 numbers agree with ours; the new terms are those for n from 17 to 23); the approximation for
  semi-queens in S4.4 is now cited from the book itself; two numbers of Table S16 are confirmed by the
  book. The theorems and all numbers did not change.
- 3.3 (20 December 2026): a full recheck of the repository, the computations, the text and the
  conclusion; the report is [`RECHECK.md`](RECHECK.md) (in Russian). All programs were rerun on a clean
  copy of the repository, the numbers T(n, h) were recomputed by newly written programs, and the
  computation of a(24) was repeated on another machine (same value, same number of states); a(24)
  was also confirmed by the separately written program of Meta AI (all 328 partial sums agree).
  Corrected: in Table 2 the row "part of the second diagonal" gave the share of invisible instances
  over the whole grid, not at the threshold as the other rows do (now 3–87% instead of 2–33%); the
  value 0.944 for queens was attributed to Simkin alone (the digits are from Nobel, Agrawal, Boyd);
  the matching problem had two different names in the English text; typos, outdated references to
  sections, inexact rounding. The paper was also rearranged so that the argument runs without
  interruption: the worst case (Section 3), random boards (Section 4), the counts on the empty board
  (Sections 5 and 6), armies (Section 7); the introduction got a short guide to the paper, the
  conclusion is written as a list of boundaries, and the reference list stands at the end. The
  theorems and the computed numbers did not change. Section and table numbers in this history are
  those of the current version.

## License

Code: MIT (see `LICENSE`). Text and figures of the paper: CC BY 4.0.

Third-party files needed only to build the PDFs: the STIX Two fonts in `paper/fonts/` (SIL Open Font
License 1.1, see `paper/fonts/OFL.txt`) and the Russian hyphenation patterns
`paper/tex/hyph/hyph-ru.tex` from the hyph-utf8 package (A. I. Lebedev, LPPL 1.2 or later).
