# Zenodo: what to upload and what to enter

The author creates the record from his own account; everything needed for it is here. Nothing has been
uploaded yet. `make_bundle.sh` builds the code archive from the last commit.

Order decided by the author on 20 December 2026: first the values go to the OEIS with a link to the
repository (Sections 4 and 5 below), and the Zenodo record follows after the author has proofread the
paper.

## 1. Files

| file | from |
|---|---|
| `Queens_P_NP_EN.pdf` | `paper/` |
| `Queens_P_NP_Supplement_EN.pdf` — the Supplement | `paper/` |
| `queens-p-np-3.3.zip` — code, verification logs, data | build with `zenodo/make_bundle.sh` (takes the last commit, refuses a tree with uncommitted changes, and checks the archive) |

The archive is built from the last commit, and the id of that commit is written into it
(`zenodo/BUNDLE_COMMIT.txt`, filled in by `git archive`). `zenodo/make_bundle.sh` refuses to build while
the working tree has changes that are not committed (they would be missing from the archive), and then runs
`python3 zenodo/check_bundle.py zenodo/queens-p-np-3.3.zip`: the zip is whole, every file is under one folder,
the commit in it is the current commit (an archive made before the last commit is called old), there is no
Cyrillic in file names, text files and PDFs, no `.pyc`, none of the `export-ignore` files, and the key files are
there; it prints the size and the SHA-256. The old local archives `queens-p-np-2.1.zip` … `3.2.zip` are not
tracked and are not for upload. Build the archive again after every commit that is meant to go into the
record.

All of this is one record with one DOI: the paper, its Supplement (like the appendix of a journal paper)
and the code archive. The file shown on the record page is chosen with the tick in the Preview column —
tick `Queens_P_NP_EN.pdf` (without a tick Zenodo takes the first file in alphabetical order). After
publication the files can be changed directly for 45 days only; later, with the New version button: a
new version gets its own DOI, and the concept DOI of the record points to the latest version (Zenodo
help, help.zenodo.org).

## 2. Record fields

| field | value |
|---|---|
| Resource type | Publication → Preprint |
| Title | Queens between P and NP-completeness: where the hardness appears. New terms of the sequence A099152 |
| Creators | Cherepanov, Sergii — Independent Researcher, Canada (ORCID, if any) |
| Publication date | the day of publication |
| Version | 3.3 |
| Languages | English |
| License | Creative Commons Attribution 4.0 International (a suggestion: preprints are usually published this way; the code inside the archive is under MIT, as for ColorSplit) |
| Keywords | n-queens; NP-completeness; #P-completeness; semi-queens; rooks with bounded diagonal range; rooks and bishops; non-attacking chess pieces; permutations with distinct differences; Hertzsprung's problem; exact counting; OEIS A099152; OEIS A396796; discrete tomography; Sidon sets; Lovász local lemma |
| Related works | References → DOI 10.5281/zenodo.23901119 (ColorSplit); References → https://oeis.org/A099152; References → https://oeis.org/A396796 |

Description (the same text is in `.zenodo.json`, written there as one line of HTML):

> A queen is a rook that also attacks along the diagonals of two directions. For rooks, the problems with additional input — blocked squares, or completion of a partial placement — are solvable in polynomial time, whereas for queens they are NP-complete (Gent, Jefferson, Nightingale, 2017). We ask where between the rook and the queen the hardness appears.
>
> Main conclusion: the worst case and typical boards diverge. In the worst case NP-completeness appears at the first step away from the rook: the blocked-squares problem is NP-complete already for a rook that attacks one neighbouring square along a diagonal of one direction, while completion is NP-complete for the whole diagonal of one direction (the semi-queen) and polynomial for every fixed range. On random boards, by contrast, one diagonal stays easy for solvers at every range, and hardness becomes noticeable only near the queen. Joining the rook and the bishop in one piece is not needed for hardness: if rooks and bishops are put on one board as separate pieces, the blocked-squares problem is NP-complete too, although for rooks alone and for bishops alone it is solved by a matching.
>
> We also give two new terms of the OEIS sequence A099152 (placements of n semi-queens on the empty board), a(23) = 2,452,698,322,587,379,741 and a(24) = 38,599,821,607,389,728,249, computed with the author's ColorSplit method carried over to one diagonal. a(23) was also recomputed by a separately written program of the same method (written and run by Meta AI) and by a repeated run on the author's server; all 290 partial sums agree. a(24) was likewise recomputed by that separately written program (all 328 partial sums agree) and by a repeated run on another machine; neither term has been recomputed by a different method yet. The new terms agree with the growth rate 0.65545... claimed in the unrefereed preprint of Oakwood (certXiv:2612.00063, December 2026). We also give exact numbers of placements for pieces of bounded range (five of these sequences were not found in the OEIS; one of them is given up to n = 16 in the book of Kotesovec, Non-attacking chess pieces, 2013, and all its values there agree with ours) and for armies of rooks and bishops of all compositions on boards up to 11 x 11.
>
> The proofs were checked by programs on small instances but have not been independently refereed. Nothing is claimed about P versus NP.
>
> The record contains the paper (24 pages) and the Supplement (the checks by programs, the details of the counting and of the measurements, the full tables and the literature review), and an archive with the programs, verification logs and measurement data; all numbers on armies are recomputed and compared with the archive by one command. The author worked out the hypotheses and the computations together with Claude, an AI model by Anthropic; the results on queens were then checked separately by another AI system (Meta AI) and by the author on his own server. See Section 10.3 of the paper.

If the record is created through a GitHub release instead of by hand, Zenodo takes the fields from
`.zenodo.json` at the repository root (`CITATION.cff` is not used in that case).

## 3. What to check before publication

1. **Section 10.3 of the paper** ("Author contributions and use of AI") and the author line under the
   title follow the pattern of the ColorSplit paper. The author should confirm how the ideas are
   attributed and the wording about responsibility.
2. **Licences**: MIT for the code (`LICENSE`), CC BY 4.0 for the text — a suggestion, not a decision.
3. **a(23)** is confirmed by a second, separately written program of the same method (Meta AI) and by a
   repeated run on the author's server; **a(24)** by the same second program (20 Dec 2026, all 328
   partial sums agree) and by a repeated run on another machine; neither has been recomputed by a
   different method. The paper says so directly (Section 6.2; Supplement, S4.6). If a recount by a
   different method appears before publication, update Sections 1.3, 6.2 and 10.3 of the paper,
   Sections S4.3 and S4.6 of the Supplement, `a099152/RESULTS.md` and `a099152/OEIS_DRAFT.md`, then run
   `python3 paper/tables.py && python3 paper/build.py`.
4. **The rows T(n, h)**: if new values appear, add them with `python3 range_counts/range_tools.py table …`,
   update Section 5 of the paper and Section S3.4 of the Supplement, and check the tables with
   `python3 paper/tables.py`.
5. **The proofs** have not been checked by an independent person; Section 1.3 says so. **The Oakwood
   preprint** (certXiv:2612.00063) on the growth rate of A099152 is cited with a caveat about its status
   (Section 6.3 of the paper, Section S7.6 of the Supplement): it was produced with AI and is not refereed,
   and we have not checked it. If its status changes before publication (a new version, a review, a
   refutation), update these sections.
6. **The repository history** was rewritten on 19 Dec 2026 so that it holds only the material of the
   paper; commit numbers before that date changed, and the references to them in the files were fixed.
7. **Repository name**: on 20 Dec 2026 the repository was renamed from `test` to `rook-to-queen`
   (https://github.com/SergeyChere/rook-to-queen); the address was updated in `armies/LOCAL_RUN.md` and in
   both OEIS drafts. GitHub redirects the old links. The same day the Russian versions of the paper, the
   Supplement and the folder descriptions were removed (they remain in the git history), and the rest of
   the text of the repository was translated into English.
8. **Section 7 on armies of rooks and bishops** (version 3.0) was written in one day. The second AI system
   and the author have not recomputed its numbers; the paper says so in Sections 1.3 and 10.3. Everything
   can be recomputed with one command (`armies/LOCAL_RUN.md`). Before publication it is worth searching
   the OEIS by terms by hand — the rows are listed in `armies/RESULTS.md`, Section 4 — and, if something is
   found, updating Section 7.3 of the paper, Section S7.7 of the Supplement and open question 6.
   Optionally, recompute Tables S14 and S15 by a separate program for n = 9–11 (two programs now agree for
   n ≤ 8) and compute n = 12 (`armies/count/armies.c`, about 2.5 hours on two cores). If the author
   decides to publish the paper without this section, version 2.2 is in commit 2c1136e.

## 4. OEIS — before Zenodo

- The edit of A099152 is in `a099152/OEIS_DRAFT.md` (entered by the author in the OEIS on 20 Dec 2026; on
  22 Dec 2026 it was still a draft in the status "editing": it has to be sent with the button "These changes
  are ready for review by an OEIS Editor", see that file). The new entries for the rows T(n, h) are in `oeis/`,
  one folder with a README for each (the earlier combined draft is `range_counts/OEIS_DRAFT.md`). The LINKS
  field points to a repository folder; editors can check the values with the `README.md` of these folders and
  the commands `python3 a099152/check.py`, `python3 range_counts/check.py` and `python3 oeis/check_sequences.py`.
- Before submitting the new entries, search the OEIS by terms once more (the last search by hand was on
  18 Dec 2026): `python3 oeis/search_by_terms.py` does it, to be run on the author's computer; its README says
  what it does and what the OEIS asks of automated clients.
- The rules of the OEIS that matter are collected in `oeis/README.md`: a draft stays invisible until it is sent
  for review; the number of drafts in "editing" is limited (the author's page showed "(1/3)", read as one slot
  used of three), so five new entries go one after another or after a question to the editors; the policy on
  the use of AI requires the author to write the comments himself, to understand everything he submits (programs
  and their limits included), to translate with a translation tool rather than an AI, and to ask for permission
  before serial submissions of automated sequences. The texts in the repository were
  drafted with the help of an AI assistant; they are notes, not text to paste.
- What is missing, and worth telling the editors: a recount by a different method (both terms of A099152
  were computed by two separately written programs of the same method); for the rows T(n, h) with
  n ≥ 15, programs of a different scheme.

## 5. After publication on Zenodo

- Enter the DOI: the badge in `README.md` and the `doi` field in `CITATION.cff` (at the top level and in
  `preferred-citation`).
- Optionally, add the DOI to the OEIS entries as a second address in the LINKS field (an ordinary edit
  of the entry).
