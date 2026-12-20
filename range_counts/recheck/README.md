# The second check of the numbers T(n, h) (20 December 2026)

During the full recheck of the work, every value T(n, h) in `../range_all.txt` was recomputed by newly
written programs. They do not use the code of the other programs in `range_counts/`.

| file | what it is |
|---|---|
| `trange.c` | a dynamic program over rows: the state is the set of occupied columns together with the columns of the last h rows; the states are kept in hash tables split between threads. Values are kept modulo 2⁶⁴, or exactly in 128 bits with `-DEXACT` |
| `brute.c` | backtracking over rows |
| `trange_dense.c` | the same scheme for h = 2 without hash tables: a layer is a dense array, and the address of a state is the index of the set of occupied columns and the positions of the last two columns in it. It counts modulo 2⁶⁴ or modulo 2⁶⁴ − 59; the two residues give the exact value |
| `check_range.py` | builds `trange.c` and `brute.c`, recomputes the values of `../range_all.txt` and compares them |
| `check_dense.py` | builds `trange_dense.c`, recomputes the row h = 2 (one and two diagonals) and compares it |
| `check_small.log`, `check_big.log` | logs of `check_range.py` (2 cores, 8 GB of memory). The first logs were written on 20 Dec 2026 by the first version of the script, which printed its messages in Russian; the logs here were made again the same day by the current scripts, after their messages were translated into English, and give the same values and verdicts (the first logs are in the git history). The `small` log has one line per value only for n ≥ 13; the others are in the total |
| `check_dense.log` | log of `check_dense.py`, made again on 20 Dec 2026 in the same way |

## Results

- **n ≤ 14, every range, one and two diagonals: 210 values, no discrepancies** (`check_range.py small`;
  exact counting: the dynamic program for h ≤ 4, backtracking for h ≥ 5; 8–9 minutes).
- **n from 15 to 22: 32 values, no discrepancies** (`check_range.py big`; the dynamic program, compared
  modulo 2⁶⁴; 40 minutes). These are the rows h = 2 for n = 15…22, h = 3 for n = 15…19 and h = 4 for
  n = 15, 16, 17, for one and for two diagonals. A comparison modulo 2⁶⁴ would miss only an error that is
  a multiple of 2⁶⁴; the values themselves are below 2⁶⁴ for n ≤ 21.
- **The whole row h = 2, n from 3 to 23, one and two diagonals: 42 values, no discrepancies**
  (`check_dense.py`; exact values; 3–3.5 minutes on one core, up to 3.2 GB of memory). This includes both
  values for n = 23, for which `trange.c` runs out of memory on a machine with 8 GB:
  T(23, 2) = 3980526409884799058207 for one diagonal and 523066451213871050872 for two (the latter also
  agrees with OEIS A396796).

So each of the 244 values of `../range_all.txt` was recomputed by at least one newly written program.

## What this checks and what it does not

All the programs — the earlier `../counts_range_dp.c`, `trange.c` and `trange_dense.c` — use one
scheme: a dynamic program over rows whose state is "occupied columns and the columns of the last h
rows". They were written separately and are organised differently (sorted arrays with merging and
combining of states in the earlier program, hash tables in `trange.c`, dense arrays addressed by the
index of a combination in `trange_dense.c`), so their agreement checks the implementation — for example,
it would catch the bug of the first version with column number 15 described in `../README.md` — but not
the scheme itself. The numbers are confirmed by a different method only where they were before:
exhaustive search for n ≤ 14, the OEIS entry A396796 for two diagonals with h = 2, and the book of
Kotesovec (2013, p. 647) for one diagonal with h = 2 and n ≤ 16.

## How to repeat

```
python3 check_range.py small      # n <= 14: about 9 minutes on two cores
python3 check_range.py big        # n = 15..22: about 40 minutes, up to 4.5 GB of memory
python3 check_range.py big 23     # including n = 23: needs more than 8 GB of memory
python3 check_dense.py            # the row h = 2 up to n = 23: about 4 minutes, up to 3.2 GB of memory
```

Exit code 0 means no discrepancies.
