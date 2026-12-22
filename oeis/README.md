# Candidate OEIS entries and the tools around them

Everything needed to turn the computed values into entries of the OEIS: one folder for each of the five new rows
T(n, h), the edit of A099152 (its folder is [`../a099152/`](../a099152/)), a check that needs no network, and a
program that searches the OEIS by terms (to be run on the author's computer). **Nothing has been submitted.** The
OEIS texts in these folders are working drafts prepared with the help of an AI assistant (Claude); see "What the
OEIS rules mean here" below before copying any of them.

## The sequences

T(n, h) is the number of ways to place n non-attacking rooks on the n × n board when the rook also attacks the
squares at distance at most h along one diagonal direction (one diagonal) or along both (two diagonals). The values
come from [`../range_counts/range_all.txt`](../range_counts/range_all.txt); the explanation, the checks and the
literature are in [`../range_counts/README.md`](../range_counts/README.md) and in Section 5 of the paper.

| folder | what | terms | the OEIS (search by terms by hand, 18 Dec 2026) | DATA field |
|---|---|---|---|---|
| [`one_diagonal_h2/`](one_diagonal_h2/) | one diagonal, h = 2 | n = 0–23 | not found; n ≤ 16 is in the book of Kotesovec (2013), a(17)–a(23) are new | 23 terms, a(23) in a b-file |
| [`one_diagonal_h3/`](one_diagonal_h3/) | one diagonal, h = 3 | n = 0–19 | not found | all 20 terms |
| [`one_diagonal_h4/`](one_diagonal_h4/) | one diagonal, h = 4 | n = 0–17 | not found | all 18 terms |
| [`two_diagonals_h3/`](two_diagonals_h3/) | two diagonals, h = 3 | n = 0–19 | not found | all 20 terms |
| [`two_diagonals_h4/`](two_diagonals_h4/) | two diagonals, h = 4 | n = 0–17 | not found | all 18 terms |
| [`../a099152/`](../a099152/) | A099152, new a(23), a(24) | n = 0–24 | an edit of an existing entry; the entry still had 23 terms on 22 Dec 2026 | 25 terms after the edit |

Known rows that these tables contain, and that serve as controls: one diagonal h = 1 is A000255 (shifted by one),
two diagonals h = 1 is A002464, two diagonals h = 2 is A396796 (it agrees with our table for n ≤ 23).

Each folder holds `README.md` (definition, example for n = 4, the fields of the entry, what was checked, what is
still to do), `data.txt` (all terms on one line) and, for h = 2 with one diagonal, `bfile.txt`. They are generated
from the table by `make_files.py`; `check_sequences.py` checks them.

## Checks that need no network

```
python3 oeis/check_sequences.py          # a few seconds
python3 oeis/check_sequences.py --full   # deeper brute force, about half a minute
python3 oeis/make_files.py --check       # data.txt and bfile.txt agree with the table
python3 oeis/test_search_by_terms.py     # offline tests of the search program, a few seconds
```

`check_sequences.py` compares the data files with the table; counts every row again from the definition (a brute
force over permutations for n ≤ 9, and a second count that puts the pieces on the board and marks the attacked
squares for n ≤ 8); compares the first terms of each row with A099152 or A000170, where the range covers the whole
diagonal, and the row with the row of the next smaller range; checks that every README has the same DATA line, the
same list of permutations for n = 4, the same ratio to the limit, and a program that gives the table; checks the
terms of A099152 (a(0)–a(22) as in the list of `../range_counts/range_tools.py`, which was copied from the OEIS,
a(23) and a(24) the same in the b-file, in the README and in the draft); and checks the series of armies against
`../armies/RESULTS.md`. It prints PASS or FAIL for every check and exits with status 1 if one fails.

## Search of the OEIS by terms

```
python3 oeis/search_by_terms.py                     # about 30 requests, 10 seconds apart: about 5 minutes
python3 oeis/search_by_terms.py --print-queries     # no network: the searches to paste into the box by hand
python3 oeis/search_by_terms.py --only new          # only the five new rows (also: army, a099152)
python3 oeis/search_by_terms.py --terms 3,11,53,309,2119,16687    # one search of your own
```

(On Windows use `py` instead of `python3`.) The program takes up to three windows of consecutive terms of every
candidate (the beginning, the middle without the small leading terms, the end), asks the OEIS for the sequences
that contain them, and measures how many consecutive terms agree. Before the real searches it asks for three rows
that are in the OEIS (A000255, A002464, A396796) and for a window that cannot be there: if they do not come out as
expected, the program stops, because "nothing found" means something only if the program is known to find what
exists. The result goes into `search_results/<date>_<time>.md` and `..._raw.json` (what the OEIS returned); you can
commit these files or paste the report into the chat.

Three things to know.

- **It could be tested only against a stand-in for the OEIS** (`test_search_by_terms.py`): the computer on which
  it was written cannot reach the search of the OEIS. The shape of the JSON that the real server returns was taken
  from the OEIS wiki page "JSON Format" and several shapes are accepted, but if the real answer differs, the
  controls fail and say so, and nothing is written as "not found".
- **robots.txt of oeis.org** asks automated clients to wait 10 seconds between requests and to keep away from
  `/search`. The program waits 10 seconds, makes about 30 requests once, and prints this notice every time it
  starts. Whether to run it is your decision; `--print-queries` gives the same searches for the search box. If the
  server answers with HTTP 403 or 429, stop and search by hand; the program does not try to get around a refusal.
- "Not found" is a statement about the terms we searched. The OEIS can hold the same numbers with another offset,
  in a triangle, or as a transformation of another sequence; look at the results marked "only short overlaps".

`army_series.txt` holds the series of the study of armies of rooks and bishops (`../armies/`); they are searched
only to see whether they are known, not proposed as entries.

## What the OEIS rules mean here

Read on 22 December 2026 from the OEIS wiki and site (the pages are listed at the end of this section); they can
change, so look again before submitting.

- **A draft must be sent for review.** After "Save changes" an edit has the status "editing" and is not seen by the
  editors. The author has to click **"These changes are ready for review by an OEIS Editor"**; then the status is
  "proposed". The wiki asks the author not to let more than a week pass without activity in a draft, and says that
  pressing the button too early does no harm: saving another change brings the status back to "editing". The
  A099152 edit of 20 December 2026 (a(23), a(24); "editing", +4 −2 lines on 22 December) stays in the status
  "editing" until that button is pressed.
- **Slots.** The wiki page about the limit of submissions says that the number of slots depends on the age and the
  editing history of the account (most new accounts start with one), that repeated rejections and submissions that
  cost the editors much time lower it, and that a raise can be asked for by e-mail (usually granted when the
  submissions need little editing, are interesting and the account is more than a year old). It does not say what
  counts toward the limit, when a slot is freed, or how the count is shown. The author's page showed "(1/3)" on
  22 December; that is read here as one slot used out of three, which is a guess. On that reading five new entries
  cannot all wait at once, and it is not known whether the A099152 edit keeps its slot after the button is pressed.
- **AI.** The policy page "Use of AI for OEIS Submissions" (last edited 5 December 2026; the old title "… is
  Forbidden" leads to it) says: every sequence needs a human author who answers for everything that an AI produced,
  and the submitter has to check the name, the terms, the formulas, the programs and the comments. Forbidden are:
  listing an AI as an author or co-author; using an AI to write the full text of comments; pasting AI-written text
  into the boxes in which the editors are answered; submitting AI-written programs that the submitter does not
  understand, their limits included; and bulk or serial submissions of AI-generated or otherwise automated sequences
  without prior permission. For a translation into English the page recommends a dedicated translation tool rather
  than an AI. It sets no duty to announce the use of AI, names no one to ask for permission, and warns that
  erroneous AI-assisted contributions can lead to all of an author's contributions being reverted and to a block.
  So here: write the NAME, the comments and every note to the editors in your own words (in English, or in Russian
  and then through a translation tool, not through an assistant); run the program of the entry yourself and know
  where it stops; check every term against `data.txt`. The five rows are computed by one program from one table, and
  "serial submissions of automated sequences" can be read as covering them: send one (or a single triangle
  T(n, h)) and ask before sending more. The question is yours to word; the facts for it are in the README of each
  row.
- **Length of DATA.** About 260 characters including the commas and the spaces. What does not fit goes into a
  b-file, which is uploaded in the Links section of the edit page (<https://oeis.org/SubmitB.html>) under the name
  `bNNNNNN.txt` with the number the OEIS assigns. A099152 already has a b-file for n = 0–22; see `../a099152/`.
- **Literature.** For h = 2 with one diagonal the terms n ≤ 16 are in the book of Kotesovec; the entry should cite
  the book and say that they agree with it (see the README of that row).

Pages read on 22 December 2026:
<https://oeis.org/wiki/Use_of_AI_for_OEIS_Submissions_is_Forbidden> (the policy on AI),
<https://oeis.org/wiki/Why_am_I_limited_to_3_submissions> (the limit of submissions),
<https://oeis.org/wiki/Overview_of_the_contribution_process> (the stages and the button) and
<https://oeis.org/SubmitB.html> (b-files).

## A cautious order

1. Press the button on the A099152 edit (after reading the +4 −2 lines once more). The draft already holds the slot
   shown as "(1/3)"; whether it still counts after the button is pressed is not documented, so look at the number
   on the page afterwards.
2. Run `search_by_terms.py` and look at the report. Anything marked FOUND is read by hand before anything is sent.
3. Send one new entry first, for example `one_diagonal_h2` (the twin of A396796 and the only row with independent
   confirmation), wait for the decision, then the next, or ask the editors whether the rows may be sent together.
4. After the numbers are assigned, add them to the CROSSREFS of the other entries.

This is a suggestion, not a rule of the OEIS.

## Files

| file | what it is |
|---|---|
| `check_sequences.py` | the checks described above |
| `make_files.py` | writes `data.txt` and `bfile.txt` of every folder from `../range_counts/range_all.txt` (`--check` only compares) |
| `seqdata.py` | the shared helpers: the table, the five rows, the length rule for DATA |
| `search_by_terms.py` | the search of the OEIS by terms |
| `test_search_by_terms.py` | offline tests of the search program against a stand-in for the OEIS |
| `army_series.txt` | series of the armies of rooks and bishops, for the search only |
| `search_results/` | reports of the searches (created by the program; not tracked until you add them) |
