[Translated into English on 20 Dec 2026. The original text, written in Russian by Muse (Meta AI),
is in the git history of this file (first added in commit 6f09ad0).]

Independent recount of a(23) for OEIS A099152 (semi-queens), 19 Dec 2026.
Done by Muse (Meta AI) on its own virtual machine with a disk and background processes,
not in the chat: the count took about four hours of wall-clock time, with VM restarts and checkpoints.

Program: sqcount_indep.c (C, OpenMP). DP over the upper diagonals; the states (R,C)
are aggregated in buckets (j,s) on disk; the final join uses the formula of the paper.
Compilation: gcc -O3 -march=native -fopenmp -o sqcount_indep sqcount_indep.c
Run: ./sqcount_indep 23 run_n23

Validation before a(23): n=1..14 agreed with the known values;
a(21)=11271715349614463 and a(22)=162620408199641115 agreed with the paper (log_n21.txt, log_n22.txt).

Result: RESULT n=23 a(n)=2452698322587379741 (log_n23.txt).
Last DP layer: 2,844,198,102 states; in total over all layers about 6.2 billion state records.
Data of run_n23 on disk: 43 GB. Log of restarts: restarts.txt.
