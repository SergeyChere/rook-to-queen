# Draft of the edit of OEIS A099152 (prepared before the edit was entered in the OEIS on 20 Dec 2026)

The author makes the edit from his own OEIS account. On 20 Dec 2026 the entry had 23 terms, n = 0…22; the
last one, a(22), was added on 5 Dec 2026. The author decided to submit the new terms before the paper is
uploaded to Zenodo, with a link to the repository.

## Status on 22 Dec 2026, and what to press

- The author entered the edit on 20 Dec 2026. On 22 Dec 2026 his page "Drafts by Sergii Cherepanov" showed it
  with the status **"editing"**, "+4 −2" (four lines added, two removed), "not yet proposed for review".
- A draft in the status "editing" is not seen by the editors, and the public entry does not change: read on
  22 Dec 2026, A099152 still had 23 terms (a(0)–a(22)), the status "approved", and no sign of pending changes.
  The date "last modified" at the bottom of an entry is the time of the last change anywhere in the database, not
  of this entry.
- To send the edit for review, open the draft from that page and press **"These changes are ready for review by an
  OEIS Editor"**. The status then becomes "proposed". The OEIS wiki ("Overview of the contribution process") asks
  the author not to let more than a week pass without activity in a draft, and says that pressing the button too
  early does no harm: saving another change brings the status back to "editing".
- Before pressing it, read the four added and two removed lines once more: the DATA line (the old one removed, the
  new one added), the EXTENSIONS line and the LINKS line should be the ones listed below, nothing else should
  have changed, and any comment must be in your own words (see "Wording").

## What is added

The DATA field: append at the end (the length of the DATA line after the edit is 253 characters; the usual
OEIS limit is about 260):

```
, 2452698322587379741, 38599821607389728249
```

The EXTENSIONS field: add a line (the date is the day of submission):

```
a(23)-a(24) from _Sergii Cherepanov_, Dec 20 2026
```

The LINKS field: a link to the folder of the repository. The repository was renamed on 20 Dec 2026 (it was
`test`, now it is `rook-to-queen`); it is safer to link to a specific commit or tag, so that the link always
leads to the version that was checked:

```
Sergii Cherepanov, <a href="https://github.com/SergeyChere/rook-to-queen/tree/main/a099152">Program, partial sums and checks for a(23)-a(24)</a>, 2026.
```

The keyword `more` stays (the entry has `nonn,nice,more`).

The b-file. The entry already has a b-file, `b099152.txt` for n = 0…22 (read on 22 Dec 2026), and the link text
says "n=0..22". A b-file with more terms than DATA is allowed, so the edit does not need a new one, but it is
better to extend it. Do not upload `b099152.txt` of this folder as it is: it has no credit lines, and the OEIS
asks that an extended b-file keeps the credit of the authors of the earlier terms and names the source of each
range of terms (<https://oeis.org/SubmitB.html>). Instead download the b-file from the entry, add the two lines
`23 2452698322587379741` and `24 38599821607389728249` at the end, keep its header lines and add one saying that
a(23) and a(24) are from you, and upload the result in the Links section of the edit page (the page does not say
whether this works while the edit is still a draft; if not, do it after the edit is approved). End the file with
a line feed.

Asymptotics. On 20 Dec 2026 the entry has neither a formula nor asymptotics. The preprint of Oakwood
(certXiv:2612.00063, 12 Dec 2026) claims the growth rate 0.65545318586834…; it is not refereed. We do not
put it into the edit: it is someone else's result and not yet checked. The note for the editors has one
sentence about it (`growth_check.txt`).

## Wording

The OEIS policy "Use of AI for OEIS Submissions" (last edited 5 Dec 2026, read on 22 Dec 2026) requires the
submitter to understand and verify everything he submits, does not allow AI-generated text of comments, and does
not allow answers to the editors to be pasted from an AI; for a translation into English it recommends a
dedicated translation tool rather than an AI (the full list is in `../oeis/README.md`). The notes in this folder
were drafted with the help of an AI assistant (Claude). The DATA line, the EXTENSIONS line and the link above are
mechanical; any comment or note to the editors should be written by the author in his own words from the facts
below.

What to say plainly: both terms were computed by two separately written programs of one method, and all
partial sums agree; there is no recount by another method. The OEIS asks how terms were obtained, and a
wrong term in an entry is worse than a missing one. All checks are listed in `README.md` of this folder;
the quick check is `python3 a099152/check.py`.

## Facts for the note to the editors (write the note yourself)

- Method: a transfer method over the diagonals c − r. The diagonals above the main one, the main diagonal and the
  diagonals below it are counted separately and joined on complementary sets of rows and columns; states with
  the same sets of occupied rows and columns are merged. The program reproduces a(1)–a(22).
- Checks: (1) partial sums against an exhaustive enumeration for n ≤ 12; (2) a(n) mod 4 from an independent count
  of the placements symmetric under transposition and under the half-turn, a(n) ≡ fixT + fixR − 1 (mod 4), for
  all n ≤ 24; (3) a(23) recomputed without the symmetry reduction, and a(24) computed twice on different
  machines, with identical partial sums; (4) a separately written program of the same method (sorted arrays
  instead of hash tables, no symmetry reduction) gave the same 290 partial sums for n = 23 and the same 328 for
  n = 24.
- Not done: a recount by a different method.
- The ratios a(23)/a(22) = 15.08235 and a(24)/a(23) = 15.73770 agree with the growth rate claimed in J. Oakwood's
  preprint certXiv:2612.00063 (not refereed).
- The program, all partial sums, the logs and a one-command check (`python3 a099152/check.py`) are in the
  repository linked above.
