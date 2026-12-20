#!/bin/bash
# Counting T(n, h) for the OEIS: one file per (number of diagonals, range).
# Usage:  ./run_range_local.sh DIRS H NMIN NMAX      for example  ./run_range_local.sh 1 2 15 24
# Output:  out_range/range_dDIRS_hH.txt (values) and out_range/range_dDIRS_hH.log (states, time).
# The run can be interrupted: finished n are already written; to continue, repeat the call with a larger NMIN.
set -e
cd "$(dirname "$0")"
[ $# -eq 4 ] || { echo "usage: ./run_range_local.sh DIRS H NMIN NMAX"; exit 1; }
[ -x ./counts_range_dp ] || gcc -O3 -march=native -o counts_range_dp counts_range_dp.c
mkdir -p out_range
for n in $(seq "$3" "$4"); do
  ./counts_range_dp "$n" "$n" "$1" "$2" "$2" >> "out_range/range_d$1_h$2.txt" 2>> "out_range/range_d$1_h$2.log"
  tail -1 "out_range/range_d$1_h$2.log"
done
