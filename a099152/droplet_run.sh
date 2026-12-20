#!/bin/bash
# All computations for the OEIS on one machine: 8 cores, 16 GB of memory, at least 100 GB of disk.
# This is how the author computed a(24) and the rows T(n, h) on his server on 19 Dec 2026 (the script was then in
# the folder count/; the paths were fixed after the restructuring of the repository on 20 Dec 2026).
# Run from the folder a099152:  ./droplet_run.sh       (better inside tmux: tmux new -s calc)
# Logs: logs/*.log, ../range_counts/out_range/*.log; results: ../range_counts/out_range/*.txt,
#          work24/result_24.txt, logs/mod4_24.txt
set -e
cd "$(dirname "$0")"
command -v gcc >/dev/null || { sudo apt-get update && sudo apt-get install -y build-essential; }
gcc -O3 -march=native -fopenmp -o sqcount sqcount.c
gcc -O3 -march=native -o sym_mod4 sym_mod4.c
RANGE=../range_counts/run_range_local.sh      # builds counts_range_dp in the folder range_counts by itself
mkdir -p logs
# 1) a(24): 2 threads, up to 2.2 GB of memory, about 40 GB of disk
( ./sqcount 24 work24 2 16 > logs/a24.out 2> logs/a24.log; echo "a24 exit $?" >> logs/status.txt ) &
A24=$!
# 2) the residue of a(24) modulo 4: one core, almost no memory
( ./sym_mod4 24 24 > logs/mod4_24.txt; echo "mod4 exit $?" >> logs/status.txt ) &
# 3) the rows T(n, h) one after another; the limits on n are chosen for 16 GB together with a(24)
( $RANGE 2 2 15 22 && $RANGE 1 2 15 22 \
  && $RANGE 1 3 15 19 && $RANGE 2 3 15 19 \
  && $RANGE 1 4 15 17 && $RANGE 2 4 15 17
  echo "range (main part) exit $?" >> logs/status.txt
  # n = 23 with h = 2 (about 12 GB) only after a(24) has finished and freed the memory
  while kill -0 $A24 2>/dev/null; do sleep 60; done
  $RANGE 2 2 23 23 && $RANGE 1 2 23 23
  echo "range n=23 exit $?" >> logs/status.txt ) > logs/range.log 2>&1 &
wait
echo "all finished" >> logs/status.txt
