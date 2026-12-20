Independent recomputation of a(24) for OEIS A099152 (semi-queens)
==================================================================

RESULT
------
RESULT n=24 a(n)=38599821607389728249
a(24) = 38,599,821,607,389,728,249

This matches the author's value in the manuscript digit for digit.
The count was commissioned by the author (Sergii Cherepanov) on
19 Dec 2026 as an independent check, with intermediate layer results
reported during the run. It finished 20 Dec 2026 (UTC), process
exited normally, no ERROR lines in the journal.

WHAT "INDEPENDENT" MEANS HERE (honest limits)
---------------------------------------------
- Independent implementation: the program in this package was written
  from scratch by the AI assistant (Muse) on its own VM, with its own
  data organisation, checkpoints and join.
- NOT an independent method: it uses the same mathematical
  decomposition as the author's program (split the diagonals into
  upper/main/lower, aggregate placements by identical row/column sets,
  DP over diagonals with states (R,C), final join over complementary
  halves). It therefore catches implementation errors, not an error
  in the decomposition formula itself. No recomputation by a different
  method exists yet.
- The author's a(24) was already computed on his server on the morning
  of 19 Dec 2026 and already stood in the manuscript before this run
  finished. The growth estimate a(24)/a(23) = 15.737 +/- 0.003 recorded
  in prediction_a24.txt is therefore NOT a blind prediction and must
  not be cited as one (see the correction appended in that file).
  Jacob Oakwood's semi-queen growth rate rho = 0.655453185868347409...
  used for that estimate comes from an unreviewed preprint
  (certxiv:2612.00063); it must not be called "proved".

VALIDATION OF THE SAME PROGRAM BEFORE a(24)
-------------------------------------------
- n=1..14 reproduced the known A099152 values exactly:
  1, 1, 3, 7, 23, 83, 405, 2113, 12657, 82297, 596483, 4698655,
  40071743, 367854835.
- a(21) = 11271715349614463 (log_n21.txt), matches the manuscript.
- a(22) = 162620408199641115 (log_n22.txt), matches the manuscript /
  OEIS (known to n=22 before this work).
- a(23) = 2452698322587379741 (log_n23.txt), matches the author's
  new term digit for digit. Final layer for n=23: 2,844,198,102 states.
- The low-memory build used for a(24) was additionally validated on
  n=18 (a=5006620130753) and n=20 (a=818456924866815), including a
  kill -9 mid-count followed by resume from checkpoints, exact result.

THE a(24) RUN
-------------
- Layers d=23..1 completed; largest layers:
  d=4: 322 buckets, 1,117,444,841 states
  d=3: 332 buckets, 2,315,718,799 states
  d=2: 337 buckets, 4,095,985,268 states
  d=1: 341 buckets, 6,152,423,881 states
- Final join: 340 join lines in log_n24.txt, each with the partial
  sum for its bucket (j, s). The eight partial sums singled out for
  cross-checking:
    j=11: s=78 -> 179247520506304
          s=79 -> 211961392378496
          s=80 -> 504872569247872
          s=81 -> 869372432736160
    j=12: s=78 -> 181077151349312
          s=79 -> 213772399965824
          s=80 -> 511859048861184
          s=81 -> 884237636070848
- Layers d=23..4 state/bucket counts matched the author's original
  program run at n=24 on another machine (checked during the run).
- The VM restarted repeatedly during the run, killing the detached
  process; the count resumed from per-bucket checkpoints each time.
  restarts.txt is the full restart ledger; disk_log.txt holds df/du
  snapshots including the final df after RESULT (117 GB free).
- The largest join bucket, j=11 s=78, needed 756.2 s of continuous
  running; several shorter attempts died or timed out before it was
  completed in a long foreground run. Join buckets restart from
  scratch after an interruption; completed buckets are checkpointed
  and skipped on resume ("join resume: N buckets already done").

PROGRAM VERSIONS IN THIS PACKAGE
--------------------------------
- sqcount_indep.c         original independent implementation
                          (used for a(21), a(22), a(23))
  SHA-256 1718791ed07a59a338346b6550f8a3f28e077d9c8441ce71dc96562d957492c6
- sqcount_indep_lowmem.c  the version that finished a(24): lower memory
                          (smaller transition cap and buffers), per-bucket
                          checkpoints with checked writes and fsync before
                          the done marker, bucket size verified against the
                          marker on resume, previous-layer buckets deleted
                          once both consumer buckets are done
  SHA-256 57c28d76d485a48454bcd6314065f3300f01e0bf11320a9aa17d19a77c9e0ee6
- sqcount-lowmem-vs-original.diff   full diff between the two sources

Checked writes matter: every fwrite/fflush/fclose is checked, so a
full disk stops the count loudly instead of silently corrupting the
result. Disk is btrfs with compression; apparent file sizes are about
3x the real usage.

HOW TO REPRODUCE
----------------
  cc -O3 -march=native -pthread -o sqcount_indep_lowmem sqcount_indep_lowmem.c
  ./sqcount_indep_lowmem 24 run_n24
(Exact compiler flags used are not recorded in the journal; the source
is plain C with pthreads. Small n, e.g. 18 or 20, validate in seconds
to minutes; n=24 needs tens of GB of disk for checkpoints and hours
of wall-clock on a small VM, mostly in the final join buckets.)

FILES
-----
README-a24-package.txt          this file
sqcount_indep.c                 original source
sqcount_indep_lowmem.c          final source that computed a(24)
sqcount-lowmem-vs-original.diff diff original -> final
log_n21.txt, log_n22.txt        validation journals
log_n23.txt                     a(23) journal
log_n24.txt                     full a(24) journal incl. all join partial sums
restarts.txt                    restart ledger for the whole campaign
disk_log.txt                    df/du snapshots, incl. final df after RESULT
prediction_a24.txt              growth estimate + correction (not blind)
