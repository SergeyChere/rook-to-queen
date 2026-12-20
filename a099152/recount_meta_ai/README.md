# Recount of a(21)–a(23) by a separately written program (Meta AI, 19 December 2026)

At the author's request, the Meta AI agent (called Muse in its report `README-evidence.txt`) wrote its own
program for A099152 and ran it on its virtual machine for n = 21, 22 and 23. The author passed on the
archive with the program and the logs on 19 Dec 2026 (`a23-recomputation-evidence.zip`, SHA-256
75d4ec32a1426d4c3c60680179c080c31744232d1d63a1a6252222916bc6bb54). The Meta AI files are kept here
as received, except its report `README-evidence.txt`: it was written in Russian and was replaced on
20 Dec 2026 by an English translation (the original is in the git history, first added in commit 6f09ad0). The recount of a(24) is in `a24/`.

| file | what it is |
|---|---|
| `sqcount_indep.c` | the Meta AI program (C, OpenMP) |
| `log_n21.txt`, `log_n22.txt`, `log_n23.txt` | the logs of its runs; after restarts of the machine the run continued from checkpoints and lines were appended to the same log |
| `restarts.txt` | the log of restarts |
| `README-evidence.txt` | the description attached by Meta AI |
| `compare.py`, `compare.txt` | our comparison: the logs against our partial sums, and our runs against the logs |
| `check_small.txt` | our run of the program for n = 2…17 |
| `check_n22_full.log` | our full run for n = 22 (cloud machine, 2 cores, 308 s) |
| `check_n23_first_layers.log` | the first 200 seconds of our run for n = 23 |

## What the program is

The method is the same as in `../sqcount.c` and in Section 6.1 of the paper: the diagonals are split into
the upper ones, the main one and the lower ones, the function F(R, C) is computed over the upper diagonals
from the farthest to the nearest, and the total is assembled by the same formula. The code was written
separately and is organised differently:

- the states are kept in sorted arrays (radix sort) and combined by merging, not in hash tables;
- the symmetry (r, c) → (n − 1 − c, n − 1 − r) is not used, so there are about twice as many states: the
  last layer for n = 23 has 2,844,198,102 records, about 43 GB;
- the pruning by the sum of offsets, the checkpoints and the assembly of the partial sums are its own.

So the agreement checks the implementation (symmetry, hashing, disk handling, overflow), but not the
method itself: an error in the formula would be shared by both programs. The method is proved in the
paper and checked on all known terms.

Limitations:

- the state key takes 2n bits and the sort handles 48 bits; the program works for n ≤ 24 and must be
  changed for n ≥ 25;
- the program does not check whether writing to disk succeeded (the results of `fwrite` and `fclose` are
  not checked): if the disk fills up it does not stop but writes incomplete bucket files, and the total
  is wrong. Check the free space before a run: about 75 GB for n = 23 and about 200 GB for n = 24
  (estimate from the n = 23 log: peak layers of about 170 GB plus temporary files of the assembly). This
  did not happen for n = 23: all 290 partial sums agree with ours.

## What we checked (`compare.txt`)

1. The code was read in full: the program writes only to its work folder and uses no network and no
   external commands.
2. For n = 2…17 the program gives the known terms of A099152 (`check_small.txt`).
3. The Meta AI logs are internally consistent: lines repeated after restarts give the same values, and the
   partial sums add up to the total; a(21), a(22) and a(23) agree with the known values and with ours.
4. All 252 partial sums for n = 22 and all 290 for n = 23 agree with ours (`../results/result_22.txt`,
   `../results/result_23.txt`).
5. The logs were produced by this program: our run for n = 22 reproduced the Meta AI log in every number
   (21 layer lines, 137 large buckets, 252 partial sums); for n = 23 we reproduced the first 20 layers of
   22 (down to layer d = 3, 935,587,281 states) and 147 lines of large buckets.

What we did not repeat: the last two layers (d = 2 and d = 1) and the assembly for n = 23. The program
needs about 75 GB of disk, and our machine has 60 GB free. That part of the run is confirmed by the
agreement of all 290 partial sums with ours.

Remark: in the archive, the modification time of `sqcount_indep.c` coincides with the last entry in
`restarts.txt` (restart no. 5 for n = 23), so the program may have been edited during the run. The current
version reproduces the logs everywhere we checked.

## How to repeat

```
gcc -O3 -march=native -fopenmp -o sqcount_indep a099152/recount_meta_ai/sqcount_indep.c
./sqcount_indep 22 work_indep22          # about 5 minutes on two cores, about 20 GB of disk
./sqcount_indep 23 work_indep23          # about 75 GB of disk
python3 a099152/recount_meta_ai/compare.py
```

