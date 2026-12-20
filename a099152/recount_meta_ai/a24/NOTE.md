# The count of a(24) by the Meta AI program (received 20 December 2026)

The author passed the package on as received; its files are unchanged. Our comparison:

- `python3 compare24.py`: all 328 partial sums in `log_n24.txt` agree with `../../results/result_24.txt`,
  and they add up to a(24) = 38599821607389728249.
- `sqcount_indep_lowmem.c` (its SHA-256 agrees with the one given in the package README) was built here
  (`gcc -O3 -march=native -fopenmp -pthread`) and gave the known a(12), a(16), a(18), a(20). We did not
  repeat the run for n = 24.
- Both programs use one method, so the agreement checks the implementation, not the method.
