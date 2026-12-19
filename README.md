# Queens between P and NP-completeness: where the hardness appears

Paper, proofs, programs and data. Preprint, version 2.2 (19 December 2026).

In version 2.0 the paper was restructured: the main text (17 pages) contains the results, the ideas of
the proofs, the numbers and the figures; the full proofs, the checks by programs, the details of the
measurements and the literature review are in Appendices A–F. The statements of the theorems and the
numbers did not change. Version 2.1 adds the recount of a(23) by a separately written program (Meta AI)
and the full comparison of the repeated computation of a(23) on the author's server; the section on
how the work was done is split into stages; Fig. 1 shows all combinations of range and diagonal
directions. Version 2.2 adds a short remark on bishops (Section 3.1): a queen is a rook and a bishop in one
piece; each of them alone is easy, and the hardness appears when their lines are joined.

- English: [`paper/Queens_P_NP_EN.pdf`](paper/Queens_P_NP_EN.pdf)
- Russian: [`paper/Queens_P_NP_RU.pdf`](paper/Queens_P_NP_RU.pdf)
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

For the semi-queen on a *sub-board* with excluded diagonals the hardness is known in other terms
(binary tomography with three directions: Brunetti, Del Lungo, Gritzmann, de Vries, 2008). We did not
find the whole-board statements in the literature; this does not prove that they are new. After a
separate search on 19 December 2026 we did not find Theorem 4 either; the closest results are listed in
Section 3.4 and Appendix F of the paper. The qualitative part of Proposition 2 follows from a known theorem (Coulson,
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
  agrees for both terms. a(24) has so far been computed by one program, and neither value has been
  recomputed by a different method yet. The values agree with the growth rate 0.65545… claimed in
  the preprint of Oakwood (certXiv:2612.00063, December 2026; not refereed): `count/growth_check.txt`.
- T(n, h), the number of placements of n rooks whose diagonal attack reaches h squares, for all
  n ≤ 14, and for h = 2, 3, 4 up to n = 23, 19, 17 (`count/range_all.txt`). The rows h = 1 and h = n − 1 are known sequences, the row h = 2 with
  two diagonals is [A396796](https://oeis.org/A396796); the rows h = 2, 3, 4 with one diagonal and
  h = 3, 4 with two were not found in the OEIS on 18 December 2026.
- For a fixed range h the share T(n, h)/n! tends to e^(−h) with one diagonal and to e^(−2h) with two
  (Proposition 3; a standard argument). 90% of the effect of the whole diagonal is reached at a range
  of 0.54–0.70 of the side of the board; this is explained by counting pairs of squares: 90% of the
  pairs of squares of one diagonal lie at a distance of at most 0.54 of the side
  (`count/pair_count.txt`).

**Measurements on random boards** (three "ladders", predictions recorded before the runs): one diagonal
stays easy for solvers at every range; with two diagonals hardness builds up gradually as the range
becomes comparable with the side of the board.

## Layout

| path | what it is |
|---|---|
| `paper/` | the paper (PDF, English and Russian), its source text `src/`, the typesetting template `tex/`, the fonts `fonts/`, the figures `figures/`, the build script `build.py` and the check of the tables against the data `tables.py` |
| `code/` | the reductions of Theorems 2–4 and their verification, with logs |
| `count/` | counting: A099152 (`sqcount.c`, results, partial sums, the forecast recorded before the run; the Meta AI recount in `recount_meta_ai/`) and T(n, h) (`counts_range*.c`, `range_all.txt`); drafts of the OEIS entries; `LOCAL_RUN.md` — how to extend the computations |
| `queens/` | the measurement ladders: programs, data (CSV), predictions and the report `LADDER.md` |
| `literature/` | literature reviews, the report of the full literature check (18 December) and the separate search for the bounded-range diagonal and the growth of A099152 (`range_search.md`, 19 December) |
| `lib/` | shared module `cform.py` and the exact cover solver `xc.c` |
| `zenodo/` | metadata for the Zenodo record and the script that builds the archive |

The paper is in English and in Russian. The working notes inside the folders (`README.md`,
`RESULTS.md`, `LADDER.md`, the literature reports) are in Russian.

## Reproducing

Requirements: gcc; Python 3 with `python-sat`, `numpy`, `scipy`, `ortools` (ladders and checks) and
`matplotlib` (figures); pandoc and XeLaTeX from TeX Live (to rebuild the paper; the fonts and the
Russian hyphenation patterns are in `paper/`).

```
python3 code/reduction.py verify              # reductions of Theorems 2 and 3, about 10 s
python3 code/range_reduction.py verify        # reduction of Theorem 4, a few seconds
python3 queens/ladder3.py check               # the board builder of the range ladder, a few seconds

cd count
gcc -O3 -march=native -fopenmp -o sqcount sqcount.c
./sqcount 20 work20 2                         # A099152(20), about a minute
./sqcount 23 work23 2 8                       # a(23): about half an hour, 1.1 GB of memory, 10 GB of disk
gcc -O3 -march=native -o counts_range_dp counts_range_dp.c
./counts_range_dp 4 14 2 2 2                  # T(n, 2) with two diagonals, compare with A396796
cd ..

python3 paper/tables.py                       # Tables 2, 5, 11, 12 of the paper are checked against the data
python3 paper/figures/make_figures.py && python3 paper/build.py   # the figures and both PDFs
```

Details: `count/README.md`, `count/RESULTS.md`, `count/LOCAL_RUN.md`, `queens/LADDER.md`.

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
  exhaustive search; the row h = 2 with two diagonals agrees with A396796 up to n = 23; the other rows
  have no check by another method for n ≥ 15 (Appendix D.2 of the paper).
- Literature: part of the sources was read only as abstracts or through secondary sources; the level
  of verification of every source is marked in `literature/`.
- Predictions that failed are reported like the ones that held (`queens/LADDER.md`).
- Open questions: Section 7 of the paper.

## How this work was done

The work went through four stages (details in Section 8.3 of the paper).

1. **Hypotheses** were tested by the author together with Claude, an AI model by Anthropic. The
   direction and the central ideas are the author's: to go from the simple to the hard and find the
   step where NP-completeness appears; to shorten the diagonal to 1, 2, …, n squares; to look at how
   the number of placements depends on the range; to carry ColorSplit over to one diagonal and extend
   A099152. The literature search, the reductions and the proofs are Claude's.
2. **Computations with Claude.** The author decided what to compute; Claude wrote the programs and
   computed A099152 up to n = 23 and T(n, h) up to n = 14 on a cloud machine.
3. **A separate check by another AI.** Meta AI recomputed a(21)–a(23) with its own program of the same
   method; all partial sums agree (`count/recount_meta_ai/`).
4. **The author's own check.** On a rented server (DigitalOcean) the author computed a(24) and T(n, h)
   for n > 14 and repeated the computation of a(23), comparing all partial sums. The author searched
   the OEIS for the rows T(n, h) himself and himself found the preprint on the growth rate of A099152,
   which Claude's search had missed.

## Related work of the author

ColorSplit: counting n-queens solutions by splitting the board into colors,
[doi:10.5281/zenodo.23901119](https://doi.org/10.5281/zenodo.23901119). The counting method of
Section 5 is ColorSplit carried over from queens to one diagonal; the programs and values of that work
are not used here.

## License

Code: MIT (see `LICENSE`). Text and figures of the paper: CC BY 4.0.

Third-party files needed only to build the PDFs: the STIX Two fonts in `paper/fonts/` (SIL Open Font
License 1.1, see `paper/fonts/OFL.txt`) and the Russian hyphenation patterns
`paper/tex/hyph/hyph-ru.tex` from the hyph-utf8 package (A. I. Lebedev, LPPL 1.2 or later).
