# Literature

| file | what it is |
|---|---|
| `literature_check.md` | report of the full literature check (18 Dec 2026): what is known and what was not found, with the level of checking of every source; Section 6 lists the corrections made to the paper because of it |
| `range_search.md` | a separate search on 19 Dec 2026 for the main statements on the diagonal of bounded range (Theorem 4, Propositions 2 and 3, the numbers T(n, h)) and on the growth of A099152; it also covers the preprint on the growth rate that was missed on 18 Dec and the check of agreement with it |
| `RESEARCH_1.md`, `RESEARCH_2.md` | the first two steps of the review (morning of 18 Dec 2026), with corrections from the full check at the end of each file |
| `kotesovec_check.md` | the check of the book of Kotesovec, page by page (see version 3.2 below) |
| `notes/` | working notes of the five lines of the check and small checking programs |

The reports were written in Russian and translated into English on 20 Dec 2026 (the Russian originals
are in the git history). They are dated documents: apart from the translation, their text was not
rewritten after the restructurings of the repository (19 and 20 Dec 2026), so the paths in them are old.
Correspondence:

| path in the text | where it is now |
|---|---|
| `queens_paper/src/…`, `queens_paper/build.py` | `paper/src/…`, `paper/build.py` |
| `queens_paper/code/…`, `code/…` | `worst_case/…` |
| `queens_paper/count/…`, `count/…` | `a099152/…` (counting A099152) and `range_counts/…` (the numbers T(n, h)); the completion search `complete_range*` is in `worst_case/` |
| `queens/…` | `random_boards/…`; the plots for the empty board are in `range_counts/plots/` |
| `RECHECK.md`, `HANDOFF.md` at the root | `notes/RECHECK.md`, `notes/HANDOFF.md` |
| `reports/…` (the literature report of 18 Dec 2026; its file name was in Russian) | `literature/literature_check.md` |
| `research_notes/…` (the notes behind that report) | `literature/notes/` |
| `chains/…`, `goals/…`, `archive/…` | earlier work of the author, not part of this repository |
| `MILESTONES.md` | the plan of the earlier work of the author, not part of this repository |
| `…_ru.md`, `…_RU.pdf` | the Russian versions, removed on 20 Dec 2026 (they remain in the git history); the English versions are `…_en.md`, `…_EN.pdf` |

The line numbers of the paper in `literature_check.md` refer to the first draft of the text (morning of
18 Dec 2026). The information on the OEIS sequences for pieces of bounded range was obtained after the
report and is described in Section 5 of the paper, in Sections S3.3 and S3.4 of the Supplement and in
`range_counts/README.md`. The report `range_search.md` was written after the restructuring of the
repository; its paths are current.

The section numbers of the paper in these reports are those of versions 1.x. In version 2.0 (evening of
19 Dec 2026) the paper was restructured: the main text was shortened, and the proofs and checks were moved
to appendices. Correspondence between the sections of version 1.2 and version 2.0 (in the first draft,
to which `literature_check.md` refers, the numbering differed once more; there a section is easier to
find by its title):

| version 1.2 | version 2.0 |
|---|---|
| 1.1 "What is known" | Appendix F.1 (Table 16) |
| 1.2, 1.3 | 1.2, 1.3; F.2 |
| 2 "Problems" | 2 |
| 3 "Rooks" | 3.1 |
| 4.1 (Theorems 2, 3) | 3.2 |
| 4.2–4.6 (Lemmas 1–5, proofs) | Appendix A |
| 4.7, 5.5 (checks by code) | Appendix D.1 |
| 4.8 "What the theorems do not give" | 3.5 |
| 5.1 (Theorem 4, Proposition 2) | 3.3 |
| 5.2, 5.3 (proofs) | Appendices B.1, B.2 |
| 5.4 (the numbers T(n, h), Proposition 3) | Section 4; Appendices C.2, D.2 |
| 5.6 "What is known" | 3.4; Appendices F.3, F.4 |
| 6 "Queens" | 3.4; F.2 |
| 7 "Toroidal board" | Appendix C.1 (and 3.5) |
| 8 (measurements) | Section 6; Appendix E |
| 9 (new terms of A099152) | Section 5; Appendices D.3, D.4, F.5 |
| 10 "Open questions" | 7 |
| 11, 12, 13 | 8.1, 8.2, 8.3 |

In version 3.0 (19 Dec 2026) Section 7 and Appendix G on armies of rooks and bishops were added. The
former Sections 7 "Open questions" and 8 (8.1, 8.2, 8.3) became Sections 8 and 9 (9.1, 9.2, 9.3); the
rest of the numbering did not change. The literature on armies is in Appendix G.7 of the paper; there is
no separate report for it in this folder.

## Version 3.1: the paper and the Supplement

In version 3.1 (evening of 19 Dec 2026) the paper was shortened from 48 to 24 pages. The checks, details,
full tables and the literature review were moved to the Supplement (`paper/Queens_P_NP_Supplement_EN.pdf`,
Sections S1–S8). The numbers of theorems, propositions, lemmas and problems did not change.
Correspondence between versions 3.0 and 3.1:

| version 3.0 | version 3.1 |
|---|---|
| Sections 1.1–1.3, 2, 3.1–3.3 | the same, shortened; 1.4 removed |
| 3.4, 3.5 | 3.4; the list of neighbouring results is S7.1 |
| 4.1–4.4 | 4; details in S3.1–S3.3 |
| 5.1, 5.2 | 5.1; full text in S4.1, S4.2 |
| 5.3, 5.4 | 5.2, 5.3; full text in S4.3, S4.4 |
| 6.1–6.3 | 6.1–6.3 |
| 7.1, 7.2 | 7.1, 7.2 |
| 7.3–7.5 | 7.3; full text in S6.1–S6.3 |
| — | 8 "Conclusion" (new) |
| 8 "Open questions" | 9 (six questions); the others and the details in S8 |
| 9.1–9.3 | 10.1–10.3 |
| Appendices A, B, C | the same; the search over small boards from B.2 is S2 |
| D.1, D.2, D.3, D.4 | S1.1, S3.4, S4.5, S4.6 |
| E | S5.2 |
| F.1–F.5 | S7.2–S7.6 |
| G.1–G.3 | Appendix D (D.1–D.3) |
| G.4, G.5, G.6, G.7 | S1.2, S6.4, S6.5, S7.7 |
| Tables 1, 2, 6, 7 | Tables 1, 2, 3, 4 (the full version of Table 6 is S12) |
| Tables 3, 4, 5, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17 | S5, S9, S10, S4, S1, S2, S6, S7, S8, S11, S13, S19, S3 |
| Tables 18–22 | S14–S18 |
| Figures 1, 4, 5 | Figures 1, 2, 3 |
| Figures 3, 6, 7 | S1, S2, S3; Figure 2 removed |

## Version 3.2: the book of Kotesovec

On 19 Dec 2026 the author sent the book V. Kotesovec, "Non-attacking chess pieces" (6th ed., 2013, file
with a 2016 correction, 795 pp.), which could not be opened before. The book was checked in full: the
table of contents and Sections 12.1, 13.1, 13.2 and 14 were read, the whole text was searched by a
program, and 67 pages with almost no text (formulas and plots) were looked through by eye. The report
with page numbers is `kotesovec_check.md` in this folder. What changed in the paper (section numbers of
version 3.2; in the final version 3.3 Section 4 became Section 5):

- Proposition 3 is a special case of a general rule of the book (Section 12.1, pp. 622–624: a rook with
  leapers that together attack m squares gives the limit e^(−m/2) among the n! permutations; derived from
  a Poisson approximation and checked by Monte Carlo). The reference was added to Sections 1.2, 1.3 and 4,
  Appendix C and Section S3.2; the paper never claimed Proposition 3 as new;
- the row T(n, 2) for one diagonal is in the book up to n = 16 (p. 647, a rook with a semi-fers and a
  semi-alfil); all 16 numbers agree with ours. New in it are the terms for n from 17 to 23. Sections 1.3
  and 4, Table S5 and Section S3.4 were made more precise; the rows h = 3 and 4 are not in the book;
- the approximation for semi-queens in S4.4 is now taken from the book itself (p. 672: 1.55013·n!·0.65588^n,
  a least-squares fit; the method is described on p. 621) instead of a secondary source;
- the numbers of Table S16 for h = 1 and b = 8 (eight ferses and eight semi-ferses) agree with the tables
  of the book (pp. 422–423; OEIS A201861 and A244288);
- in Section S7 the phrase "the book itself could not be opened" was replaced: the book has only pieces of
  one kind, no placements of different pieces on one board.

The theorems, their numbers and all numbers of the paper did not change. The book says nothing about
complexity, completion, random boards or armies.

## Version 3.3: the full recheck

On 20 Dec 2026, at the author's request, the work was rechecked in full; the report is
`notes/RECHECK.md`. What was done on the literature:

- the value 0.944 for queens had been attributed to Simkin (2023) alone. His abstract gives
  α = 1.942 ± 0.003, and his Theorem 1.1 gives 1.94 < α < 1.9449; the digits 1.9440 come from the work of
  Nobel, Agrawal and Boyd (2023). It was added to the reference lists of the paper and the Supplement,
  marked "from the abstract and introduction", and is cited in Section 9 of the paper and in Sections
  S3.2 and S8;
- the OEIS pages were opened again: A099152 still had 23 terms, a(22) added on 5 Dec 2026; A396796 has
  25 terms, and all our values for n from 6 to 23 agree with its b-file;
- the statement of Theorem 4 of the preprint of Coulson and Perarnau (degrees at least (1/2 + ε)n, every
  edge in at most μn conflicts, n ≥ n₀) was compared with its text; it agrees with Appendix B.2;
- the bibliographic data of the paper of Brunner et al. (IWOCA 2025, LNCS 15885, pp. 287–301) and the
  bound 2^Θ(n) for a board with holes were checked on its page; on the arXiv page, that Li, Liu and Yao
  (2026) prove a weakened form of the binary X-ray conjecture (for doubly stochastic matrices), not the
  conjecture itself;
- the initials of the authors were added to the entry Kuhl, McGinn, Schroeder (2021).

The other sources were not opened again: their level of checking is the one recorded in the reports of
this folder.

The same day, at the author's request, the order of the sections of the paper was changed so that the
argument runs without interruption: worst case, random boards, counts on the empty board, armies. The
reference list was moved to the end, after the appendices. The statements, the numbers of theorems,
propositions, lemmas and figures, and the Supplement (Sections S1–S8) did not change. Correspondence
between version 3.2 and the final version 3.3:

| version 3.2 | version 3.3 |
|---|---|
| 1.1–1.3 | the same; added 1.4 "How the paper is organised" |
| 2, 3 | the same |
| 4 (the numbers T(n, h)) | 5 |
| 5.1, 5.2, 5.3 (new terms of A099152) | 6.1, 6.2, 6.3 |
| 6.1, 6.2, 6.3 (random boards) | 4.1, 4.2, 4.3 |
| 7.1, 7.2 | the same |
| 7.3 | 7.3 "The number of armies" and 7.4 "Random boards" |
| 8, 9, 10; Appendices A–D | the same |
| Tables 1, 2, 3, 4 | Tables 1, 4, 2, 3 |
| Figures 1, 2, 3 | the same |
| reference list after Section 10 | after Appendix D |

Later on 20 Dec 2026 the Russian versions of the paper and the Supplement were removed from the
repository at the author's request.
