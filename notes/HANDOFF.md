# Memo for continuing the work (state on 20 Dec 2026, paper version 3.3)

A working file: it is not part of the archive for Zenodo. The assistant's memory between chats is off, so
everything that has to be known in a new chat is written here.

## What this work is

The paper "Queens between P and NP-completeness: where the difficulty appears. New terms of the sequence
A099152" (author: Sergii Cherepanov). The repository contains the paper (in English; the Russian version was
removed on 20 Dec 2026, it remains in the git history), the code, the data and the drafts for the OEIS and
Zenodo. The description is `README.md` in the root; the layout of the repository is in the section "How the
repository is organised" below.

## Rules of work (set by the author, still in force)

1. Work only with what is in this repository; do not mix in materials from other chats.
2. Claim nothing as new without checking the literature; do not attribute to sources more than they say;
   distinguish "proved", "checked by code for small sizes" and "from the literature"; mark what was not checked
   against the original as "from the abstract" or "from secondary sources".
3. Make corrections of the paper in `paper/src/queens_en.md` and `paper/src/supplement_en.md` (there is no
   Russian version since 20 Dec 2026).
4. Record predictions in the repository before the runs; report the failed ones in the same way as the
   successful ones.
5. Claim nothing about the P versus NP problem.
6. Do not rewrite the git history without a direct decision of the author.
7. The work is released only as a preprint (Zenodo and OEIS), not in a journal. Do not cite the author's
   unpublished manuscript. The author uploads to Zenodo and submits to the OEIS himself.
8. The counting method for A099152 is the author's ColorSplit carried over to one diagonal; do not write that
   Claude proposed the method.
9. The author runs large computations himself (a DigitalOcean server); here only what fits into a cloud machine
   with two cores.
10. All text of the repository is in English (the author's request of 20 Dec 2026).

## What has been done

- Theory: Theorems 2–4, Propositions 1 and 2, checks by code (`worst_case/`).
- Measurements: three ladders (`random_boards/LADDER.md`).
- Counts: a(23) for A099152 (`a099152/RESULTS.md`), the table T(n, h) for n ≤ 14
  (`range_counts/range_all.txt`), comparison with A396796 up to n = 23.
- Literature: the full check of 18 Dec (`literature/literature_check.md`) and a separate search of 19 Dec for
  the diagonal of bounded range and the growth of A099152 (`literature/range_search.md`).
- 19 Dec: Proposition 3 (the limits of T(n, h)/n!), the explanation of the "90%" by the count of pairs of squares
  (`range_counts/pair_count.py`), the agreement of A099152 with the growth rate from the preprint of Oakwood
  (certXiv:2612.00063; `a099152/growth_check.py`). The search of 18 Dec missed the preprint of Oakwood; the
  author pointed it out; the growth rate is not our result, and the preprint is not refereed.
- 19 Dec, morning: the author's server finished a(24) = 38599821607389728249 (mod 4 and both forecasts agreed)
  and the rows T(n, h): h = 2 up to n = 23, h = 3 up to n = 19, h = 4 up to n = 17 (`a099152/results/`,
  `range_counts/results/`).
- Paper: version 2.0 (19 Dec 2026, evening), restructured and typeset anew at the author's request: the main
  text (Sections 1–8, 16–17 pages) gives the results, the ideas of the proofs, the numbers and the figures; the
  full proofs, checks, details of the measurements and the literature review are in Appendices A–F. The wording
  and the numbers did not change. The last commit of version 1.2 is fdd6303.
- 19 Dec, evening: the repeated count of a(23) on the author's server gave the same value, the same number of
  states and, as the author reported, the same 290 partial sums (`diff` found no difference; the output was not
  saved, the server was deleted); a search for recurrences for T(n, h) for h = 2, 3 found nothing
  (`range_counts/guess_recurrence.py`; the author decided to postpone the formula).
- 19 Dec, evening: the Meta AI agent, at the author's request, recomputed a(21)–a(23) with its own program of
  the same method; all partial sums agree with ours; the program, the logs and our comparison are in
  `a099152/recount_meta_ai/`.
- Paper: version 2.1: both recounts of a(23) added (Sections 1.3, 5.3, 8.2, Appendix D.4); Section 8.3 split at
  the author's request into four stages (hypotheses with Claude, computations with Claude, a separate check by
  another AI, the author's own check); Fig. 1 is a grid: one and two diagonals × h = 0, 1, 2, the whole
  diagonal.
- Paper: version 2.2: a short remark on bishops in Section 3.1 (the queen is a rook and a bishop in one piece;
  bishops alone reduce to a matching, Wahid, 2001). By the author's decision this is a reference, not our
  result.
- Paper: version 3.0 (19 Dec 2026): Section 7 and Appendix G on armies of rooks and bishops (the rook and the
  bishop as different pieces on one board). The idea and the setting are the author's ("do for bishops and
  rooks the same as for one and two diagonals", taking the colours of the bishops into account). Done:
  Theorem 5 (the problem with blocked squares is NP-complete, a reduction from 3-SAT,
  `worst_case/army_reduction.py`), Proposition 4 (few pieces of one kind: P), Proposition 5 (an exact formula
  for one bishop, the limit of the share 2/e²), the count of all compositions for n ≤ 11 (`armies/count/`),
  experiments on random boards for n = 12–32 (`armies/random/`), semi-bishops and bishops of bounded range. The
  summary and the comparison with the predictions P1–P11 are in `armies/RESULTS.md`. The former Sections 7 and 8
  became Sections 8 and 9; Tables 17–22 and Figs. 5–7 are new. Version 2.2 is commit 2c1136e.
- 19 Dec, evening: the recount of the armies by one command, `armies/recompute.py` (instructions in
  `armies/LOCAL_RUN.md`); package versions in `requirements.txt`. Checked on a clean copy of the repository in a
  new environment: everything agreed (the only difference is the column `limit` of the summary in two pairs,
  explained in `LOCAL_RUN.md`).
- Paper: version 3.1 (19 Dec 2026, evening): shortened at the author's request to 24 pages, with a main
  conclusion (Section 8 "Conclusion"; also in the abstract and in Section 1.2). The paper keeps the setting, the
  results with numbers and the full proofs: Appendices A–C and D (formerly G.1–G.3). The checks by programs,
  details of the counts and measurements, full tables, the literature review and part of the open questions
  were moved to the Supplement: `paper/src/supplement_{ru,en}.md` → `paper/Queens_P_NP_Supplement_{RU,EN}.pdf`,
  Sections S1–S8, Tables S1–S19, Figs. S1–S3. The numbers of theorems, propositions and lemmas and the wording
  did not change. The correspondence of old and new numbers is in `literature/README.md`. Version 3.0 is
  commit caa98ef.
- Paper: version 3.2 (19 Dec 2026, night): the book of Kotesovec "Non-attacking chess pieces" (6th ed., 2013),
  sent by the author, was checked. Proposition 3 is a special case of a general rule of the book
  (Section 12.1); the row T(n, 2) for one diagonal is in the book up to n = 16 (it agrees); the approximation for
  semi-queens in S4.4 follows the book; two numbers of Table S16 are confirmed by the book. Details:
  `literature/README.md`, section "Version 3.2". The theorems and numbers did not change. Version 3.1 is commit
  90bb790.
- Paper: version 3.3 (20 Dec 2026): a full recheck at the author's request: repository, computations, text,
  conclusion. The report is `notes/RECHECK.md`. All programs were run again on a clean copy; all T(n, h) were
  recomputed by newly written programs (`range_counts/recheck/`: for n ≤ 22 `trange.c` and `brute.c`, the row
  h = 2 up to n = 23 `trange_dense.c`, which needs 3.2 GB and a minute for n = 23). Corrected: the row "part of
  the second diagonal" of Tables 2 and S12 (the share at the threshold instead of the share over the whole
  grid), the attribution of 0.944 (Simkin → Simkin and Nobel, Agrawal, Boyd), the name of the problem in the
  English text (MC → CPM), a typo, outdated references to sections in the working files, rounding; the layout
  filter no longer separates the % sign from its number. The theorems and the computed numbers did not change.
  Version 3.2 is commit ae1432b.
- 20 Dec 2026, after the recheck: Meta AI sent a count of a(24) by its program (it agrees, see below); the
  reference list was moved to the end of the paper; the paper was restructured at the author's request. The new
  order of sections: 3 the worst case, 4 random boards (formerly 6), 5 the numbers T(n, h) (formerly 4),
  6 A099152 (formerly 5), 7 armies (7.3 split into 7.3 and 7.4), 8 the conclusion as a list of boundaries; the
  introduction got Section 1.4 "How the paper is organised". Tables: 2 and 3 random boards (formerly 3 and 4),
  4 T(14, h) (formerly 2). The order of the sections of the Supplement (S1–S8) did not change. The length stayed
  the same: 24 pages in English and 25 in Russian; to keep it, a few sentences were condensed without loss of
  content. Fig. 2 stands in the source right after Table 4, otherwise it drifts into Section 6. The script of
  the restructuring and the check of the references are outside the repository; the references are checked by
  searching for "Section N" in the texts.
- 20 Dec 2026, afternoon: the repository was restructured at the author's request: the folders follow the order
  of the sections of the paper (`worst_case/`, `random_boards/`, `range_counts/`, `a099152/`, `armies/`), the
  values for the OEIS were moved to `a099152/` and `range_counts/` with descriptions in English and Russian and
  checks by one command (`check.py`), the working notes went to `notes/`, and the figures were named by their
  numbers. The paths in the paper and the Supplement were corrected; the content and all numbers did not change.
  Details: the section "How the repository is organised". The author decided to submit the values to the OEIS
  before the upload to Zenodo and to rename the repository (it was then called `test`).
- 20 Dec 2026: the repository was renamed `rook-to-queen`; the author entered the edit of A099152 (a(23),
  a(24)) in the OEIS from `a099152/OEIS_DRAFT.md`.
- 20 Dec 2026, later: by the author's decision all Russian versions were removed (the paper, the Supplement,
  the figures, the folder descriptions, the Russian hyphenation files); then all remaining text of the
  repository was translated into English: code comments and program messages, logs, reports, predictions and
  literature notes. The outputs of the quick programs were regenerated by the translated programs and compared
  with the earlier files by their numbers; in the outputs of long runs (logs, timing tables, the CP-SAT
  comparison) only the labels were translated, with a check that every number stayed the same. The report of
  Meta AI `a099152/recount_meta_ai/README-evidence.txt` was replaced by an English translation as well. The
  predictions (`PREDICTIONS*.md`) were translated in place; each starts with a note naming the commit of the
  Russian original written before the runs. The messages of the git commits made before the translation stay
  in Russian (rule 6: rewriting them would change the hashes that the files refer to); new commit messages
  are written in English.
- Preparation for the upload: `zenodo/README.md` (until 20 Dec 2026 `zenodo/ZENODO.md`), `.zenodo.json`,
  `CITATION.cff`, `LICENSE`.
- 19 Dec 2026: the author made the repository public (so that Meta AI could clone the code) and decided to keep
  only the paper in it. The history was rewritten: it starts with the first commit of the queens ladder
  (17 Dec 2026), everything else was moved to a separate private repository of the author. The commit dates were
  kept, the hashes changed; the references to them in the files were corrected.

## What the author computed on his side (ready on 19 Dec 2026)

- a(24) and the residue modulo 4: added (`a099152/RESULTS.md`, section "a(24)").
- The rows T(n, h) for n from 15 to 23: added (`range_counts/range_all.txt`, `range_counts/OEIS_DRAFT.md`).
- The author deleted the DigitalOcean server on 19 Dec 2026.

## What remains and what awaits the author's decision

- a(24) is confirmed by a second program: on 20 Dec 2026 Meta AI sent a count by its variant with less memory
  (`a099152/recount_meta_ai/a24/`); all 328 partial sums agree with `a099152/results/result_24.txt`
  (`compare24.py`). There is no recount by another method, neither for a(23) nor for a(24).
- The rows T(n, 2) can be extended cheaply: `range_counts/recheck/trange_dense.c` computes n = 23 in a minute
  with 3.2 GB. For n = 24 it needs about 6.5 GB of memory (on the machine here the process was killed for lack
  of memory), for n = 25 about 13 GB. For two diagonals the value at n = 24 is in A396796, a ready check of the
  program; for one diagonal it would give a new term. This was not added to the paper.
- A recount by another method (for example, a direct transfer of ColorSplit to one diagonal,
  `a099152/experiments/semi_cs.c`): for n = 23 this is of the order of 10^16 search steps, realistic only on a
  graphics card. The author said he could do it himself.
- OEIS and Zenodo are done by the author: the edit of A099152 was entered on 20 Dec 2026; the draft of the new
  entries for T(n, h) (`range_counts/OEIS_DRAFT.md`) has not been submitted; the upload to Zenodo comes after
  the proofreading of the paper (the order and what to check are in `zenodo/README.md`). The repository was
  renamed `rook-to-queen` on 20 Dec 2026; the address in `armies/LOCAL_RUN.md` and in the OEIS drafts was
  corrected.
- Section 10.3 of the paper (how the work went), the author line, the licences: the wording awaits the final
  confirmation of the author.
- Armies (Section 7): neither the second AI system nor the author recomputed the numbers. The author still has to
  search the OEIS by hand for the series by their terms (listed in `armies/RESULTS.md`, Section 4; the site does
  not allow automatic search by terms, and the ban must not be circumvented). Not done: the complexity of the
  completion of an army; a construction with few bishops; the count for n = 12 (about 2.5 hours on two cores);
  a recount of the tables for n = 9–11 by a second program. The number 36 for the product r·b on the 8 × 8 board
  is larger than the result 35 from the page of Jelliss (2005); a short search found no later publications, and
  novelty is not claimed.
- Not done: an independent check of the proofs by a person; checking part of the sources against the originals
  (the lists are in `literature/literature_check.md` and in Section 7 of `literature/range_search.md`); the OEIS
  rows for h ≥ 5 were not checked; we did not check the theorem of the preprint of Oakwood.
- Open questions: Section 9 of the paper and Section S8 of the Supplement.

## How the paper is organised (version 3.3; layout as in 3.1)

- The source text is `paper/src/queens_en.md` (the paper) and `paper/src/supplement_en.md` (the Supplement);
  pandoc markdown with LaTeX formulas in `$…$`. References from the Supplement to the paper are marked "of the
  paper"; its own tables and figures carry the letter S.
- Build: `python3 paper/build.py` (both PDFs) → pandoc with the template `paper/tex/template.tex` and the filter
  `paper/tex/filter.lua` → XeLaTeX (three passes). The STIX Two fonts are in `paper/fonts/`. Since 20 Dec 2026
  the build is English only: the Russian hyphenation format and the Russian branches of the template and the
  filter were removed. LuaLaTeX does not work in this environment (no luaotfload). DOCX is no longer produced.
- Markup in the source: `::: {.thm title="Theorem 4" note="…"}` is a statement (italic); `.defn` a problem;
  `.proof` a proof with an end mark; `::: refs` the reference list. The numbers of sections, theorems, tables
  ("Table N.") and figures ("Fig. N.") are typed in the text by hand. Large numbers in formulas are written as
  `$2{,}452{,}698$`. The signs ≠ ≤ ≥ ≈ are better written in formulas.
- Table 4 of the paper and Tables S6, S7, S10 of the Supplement are computed from `range_counts/range_all.txt`
  and `a099152/b099152.txt`, Tables S14–S18 from `armies/count/results*/` and `armies/random/summary*.csv`:
  `python3 paper/tables.py` checks that in the sources they agree with the data (and with the OEIS draft), and
  `python3 paper/tables.py print en` prints them. Table S3 is typed by hand from the log
  `worst_case/army_verify.log`.
- The figures come from `paper/figures/make_figures.py` (vector PDFs), named by their numbers: in the paper
  Figs. 1–3 (`fig1-pieces`, `fig2-share`, `fig3-army-gadget`), in the Supplement Figs. S1–S3 (`figS1-counts`,
  `figS2-army-counts`, `figS3-army-random`). Until 20 Dec 2026 they were called fig4-share, fig5-army-gadget,
  fig3-counts, fig6-army-counts, fig7-army-random; the unused fig2-tasks was deleted.
- In the English text there is no space before the % sign. If a space does stand before %, the filter
  `paper/tex/filter.lua` makes it non-breaking (an ordinary space or U+00A0 both work).
- The author's e-mail address is only in the header of the paper sources. Do not write it in shell commands:
  the privacy check rejects such commands; edit the files that contain it with file-editing tools.
- The correspondence of the sections of versions 1.x and 2.0 is in `literature/README.md`.

## How the repository is organised (since 20 Dec 2026)

The folders follow the order of the sections of the paper; each has a `README.md`.

| folder | section of the paper | what it holds |
|---|---|---|
| `paper/` | — | PDFs, sources, figures, build, `tables.py` |
| `worst_case/` | 3, 7.2; Appendices A, B, D | `reduction.py`, `range_reduction.py`, `army_reduction.py` with their logs; the completion search `complete_range.c` (Proposition 2) |
| `random_boards/` | 4 | three series of measurements (formerly `queens/`): `ladder*.py`, CSV, summaries, `PREDICTIONS*.md`, the report `LADDER.md` |
| `range_counts/` | 5 | the numbers T(n, h): `range_all.txt`, `counts_range*.c`, `time_range.c`, the second check `recheck/`, the OEIS draft, `check.py`, the plots `plots/` |
| `a099152/` | 6 | the count of A099152: `sqcount.c`, `results/`, `sym_mod4`, `brute_sums.c`, the Meta AI recount `recount_meta_ai/`, forecasts, the OEIS draft, `check.py` |
| `armies/` | 7 | armies: `count/`, `random/`, `recompute.py` |
| `literature/`, `lib/`, `notes/`, `zenodo/` | — | literature; shared modules; version history, the recheck report, this memo; the upload to Zenodo |

The former `count/` was split: everything about A099152 is in `a099152/`, everything about T(n, h) in
`range_counts/`, the completion search in `worst_case/`; `count/README.md` and `count/LOCAL_RUN.md` were
replaced by the descriptions `a099152/README.md` and `range_counts/README.md`. The former `code/` is
`worst_case/`, `queens/` is `random_boards/`. Language: all files are in English (translated on 20 Dec 2026; the
Russian originals are in the git history). The predictions files (`PREDICTIONS*.md`) and the run logs keep the
paths as they were at the time of writing. The correspondence of old and new paths is in `literature/README.md`.
