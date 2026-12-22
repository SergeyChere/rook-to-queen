# Queens between P and NP-completeness: where the hardness appears

Sergii Cherepanov. Preprint, version 3.3, 20 December 2026.

A queen is a rook that also attacks along the diagonals of two directions. With additional input,
blocked squares or a partial placement to complete, placing n rooks is easy, while placing n queens is
NP-complete (Gent, Jefferson, Nightingale, 2017). The paper looks for the step between the rook and the
queen at which the hardness appears.

**Main conclusion: the worst case and typical boards diverge.** In the worst case NP-completeness appears
at the first step away from the rook: a single neighbouring square along a diagonal of one direction makes
the blocked-squares problem NP-complete. On random boards one diagonal stays easy at every range, and
hardness becomes noticeable only near the queen.

## The paper

| | PDF |
|---|---|
| Paper | [`paper/Queens_P_NP_EN.pdf`](paper/Queens_P_NP_EN.pdf) (24 pages) |
| Supplement: checks, details, full tables, literature | [`paper/Queens_P_NP_Supplement_EN.pdf`](paper/Queens_P_NP_Supplement_EN.pdf) |

## Values for the OEIS

| sequence | values | folder |
|---|---|---|
| [A099152](https://oeis.org/A099152): placements of n semi-queens | a(23) = 2452698322587379741<br>a(24) = 38599821607389728249 | [`a099152/`](a099152/) |
| T(n, h): rooks whose diagonal attack reaches h squares | five rows not found in the OEIS by a search by hand on 18 Dec 2026: one diagonal with h = 2, 3, 4 and two diagonals with h = 3, 4, up to n = 23, 19, 17 | [`range_counts/`](range_counts/) (computation and checks), [`oeis/`](oeis/) (a folder and a README for each row) |

Each of the folders explains in English how the values were computed and checked. A one-command check of
each takes under a minute:

```
python3 a099152/check.py
python3 range_counts/check.py
python3 oeis/check_sequences.py
```

Nothing has been submitted to the OEIS yet. [`oeis/`](oeis/) holds one folder with a README for each of the
five new rows (definition, an example, the fields of the entry, what was checked), a check that needs no
network, and a program that searches the OEIS by terms, to be run on the author's computer. Its README also
lists the OEIS rules that matter before submitting: sending a draft for review, the number of editing slots,
and the policy on the use of AI.

## Results

| piece | blocked squares | completion |
|---|---|---|
| rook | P | P |
| rook with a diagonal of fixed range h ≥ 1, one or two directions | NP-complete (Theorem 4) | P (Proposition 2) |
| semi-queen: the whole diagonal of one direction | NP-complete (Theorem 2) | NP-complete (Theorem 3) |
| queen | NP-complete (Gent et al., 2017) | NP-complete (Gent et al., 2017) |
| rooks and bishops on one board as separate pieces (an army) | NP-complete (Theorem 5) | open |

On random boards near the threshold one diagonal stays easy for solvers at every range; hardness builds up
only with the second direction and a range comparable with the side of the board (Section 4). Along the
way the paper gives exact numbers: the new terms of A099152, the numbers T(n, h), and the numbers of armies
of rooks and bishops of all compositions for n ≤ 11.

## Folders

The folders follow the sections of the paper.

| folder | paper | contents |
|---|---|---|
| [`paper/`](paper/) | | the PDFs, the source text, the figures and the build script |
| [`worst_case/`](worst_case/) | Sections 3 and 7.2, Appendices A, B, D | programs that check the reductions of Theorems 2–5 and Propositions 2 and 4 on small instances |
| [`random_boards/`](random_boards/) | Section 4 | measurements near the threshold: programs, data, predictions recorded before the runs |
| [`range_counts/`](range_counts/) | Section 5 | the numbers T(n, h) |
| [`a099152/`](a099152/) | Section 6 | the new terms of A099152 |
| [`oeis/`](oeis/) | Sections 5, 6 | the candidate OEIS entries, one folder with a README for each row; the checks and the search of the OEIS by terms |
| [`armies/`](armies/) | Section 7, Appendix D | rooks and bishops as separate pieces: counts on the empty board and random boards |
| [`independent_checks/`](independent_checks/) | Appendices A, B, D, Sections 1.2, 5, 6 | the second recheck (21–22 Dec 2026): programs written from the text of the paper only, with their logs |
| [`literature/`](literature/) | | reports of the literature search |
| [`lib/`](lib/) | | shared modules and the exact cover solver |
| [`notes/`](notes/) | | version history, the report of the full recheck, working notes |
| [`zenodo/`](zenodo/) | | what goes into the Zenodo record, and the script that builds the archive |

All text of the repository is in English: the paper, the Supplement, the README files, the notes and
reports, the program messages and the logs. What was first written in Russian was translated on
20 Dec 2026: the outputs of the quick programs were made again and gave the same numbers, the labels in
the logs of the long runs were translated with a check that every number stayed the same, and the
predictions recorded before the runs were translated in place, each with a note naming the commit of
its Russian original. Only the messages of the git commits made before the translation are in Russian
(rewriting them would change the commit hashes that the files refer to).

## How to check

Requirements: gcc with OpenMP and Python 3 with the packages of `requirements.txt`
(`pip install -r requirements.txt`). Rebuilding the PDFs also needs pandoc and XeLaTeX.

```
python3 a099152/check.py                                    # A099152: 40 seconds
python3 range_counts/check.py                               # T(n, h): half a minute
python3 oeis/check_sequences.py                             # the candidate OEIS entries: a few seconds
python3 oeis/test_search_by_terms.py                        # offline tests of the search program: a few seconds
python3 worst_case/reduction.py verify | diff - worst_case/verify.log               # Theorems 2, 3: 10 s
python3 worst_case/range_reduction.py verify | diff - worst_case/range_verify.log   # Theorem 4: 2 s
python3 worst_case/army_reduction.py verify                 # Theorem 5, Proposition 4: rewrites its log
python3 armies/recompute.py quick                           # armies: a minute; "all" takes 45 minutes
independent_checks/run_all.sh quick                         # programs written from the text of the paper: 10 seconds
python3 paper/tables.py                                     # the tables of the paper against the data
python3 paper/figures/make_figures.py && python3 paper/build.py   # the figures and the two PDFs
```

An empty output of `diff` means the run agrees with the stored log; for `army_reduction.py`, an empty
`git diff worst_case/army_verify.log` means the same. Longer checks are described in the
folder READMEs.

## What is established and what is not

- **Proved:** Theorems 2–5 and Propositions 1–5, in the appendices of the paper. Every construction was
  checked by programs on thousands of small instances. The proofs have not been independently refereed.
- **Computed:** a(23) and a(24) were obtained by two separately written programs of one method, which
  agree in all partial sums; they have not been recomputed by a different method. The values T(n, h) for
  n ≥ 15 were recomputed by newly written programs of the same scheme; independent confirmation exists
  only for the row h = 2 (A396796 and the book of Kotesovec).
- **Measured:** the results on random boards are measurements on boards up to 56 × 56, not theorems.
  Predictions were recorded before the runs, and the failed ones are reported.
- **From the literature:** not finding a result does not prove that it is new; sources read only as
  abstracts or through secondary sources are marked in the reference lists.
- **Section 7** (armies) was added last; its numbers have not been recomputed by the second AI system or
  by the author.
- Nothing is claimed about P versus NP.

The full recheck of 20 December 2026 is described in [`notes/RECHECK.md`](notes/RECHECK.md).

## How the work was done

The author set the question and the main ideas and decided what to compute. Claude, an AI model by
Anthropic, did the literature search, built the reductions and proofs, wrote the programs and computed
a(23) and T(n, h) for n ≤ 14. The Meta AI agent recomputed a(21)–a(24) with its own program. On his own
server the author computed a(24), extended T(n, h) and repeated a(23); he searched the OEIS himself.
Details: Section 10.3 of the paper.

## Related work, history, license

The counting method of `a099152/` is the author's ColorSplit, carried over from queens to one diagonal:
ColorSplit: counting n-queens solutions by splitting the board into colors,
[doi:10.5281/zenodo.23901119](https://doi.org/10.5281/zenodo.23901119). The programs and values of that
work are not used here.

Version history: [`notes/HISTORY.md`](notes/HISTORY.md).

Code: MIT (see `LICENSE`). Text and figures of the paper: CC BY 4.0. Third-party files needed only to
build the PDFs: the STIX Two fonts in `paper/fonts/` (SIL Open Font License 1.1, `paper/fonts/OFL.txt`).
