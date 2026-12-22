# Version history

*Changes between the versions of the paper and of the repository.*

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
  conclusion; the report is [`RECHECK.md`](RECHECK.md). All programs were rerun on a clean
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
  The repository was rearranged the same day so that its folders follow the sections of the paper:
  `count/` was split into `a099152/` (the new terms of A099152) and `range_counts/` (the numbers
  T(n, h)), `code/` became `worst_case/` and `queens/` became `random_boards/`; the version history,
  the recheck report and the working notes moved to `notes/`. The folders of the OEIS values got
  English descriptions and one-command checks (`a099152/check.py`, `range_counts/check.py`), and the
  figure files are named after the figure numbers. The paths in the paper and the Supplement were
  updated; their content did not change.

  Later that day the Russian versions of the paper, the Supplement, the figures and the folder
  descriptions were removed at the author's request; they remain in the git history.

  After that the rest of the text of the repository was translated into English: code comments and
  program messages, logs, reports, predictions and literature notes (details in
  [`RECHECK.md`](RECHECK.md)). In the paper (Section 10.2) and the Supplement (Section S1.3) only the
  sentences on the language of the notes changed; the theorems and all numbers did not change.

  On 21–22 December 2026 a second recheck was made with newly written programs
  ([`independent_checks/`](../independent_checks/), [`RECHECK.md`](RECHECK.md), Section 5); two wording fixes in
  Sections 3.4 and 5 of the paper came out of it, and the PDFs were rebuilt. On 22 December the folder
  [`oeis/`](../oeis/) was added: one folder with a README for each candidate OEIS entry (the five rows T(n, h)),
  a check that needs no network, and a program that searches the OEIS by terms, to be run on the author's
  computer; the Zenodo archive builder now refuses an uncommitted tree, writes the commit id into the archive
  and checks it (`zenodo/check_bundle.py`). The paper, the theorems and all numbers did not change.