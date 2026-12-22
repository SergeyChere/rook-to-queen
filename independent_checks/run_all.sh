#!/bin/bash
# Runs the independent checks of the second recheck (21-22 Dec 2026) and writes one log per step.
#
# Usage: independent_checks/run_all.sh [quick|full] [log directory]
#   quick  small counts: about 10 seconds on two cores (the default)
#   full   the counts reported in notes/RECHECK.md, Section 5 (the army counts stop at n = 8;
#          ARMY_N=9 adds n = 9, which takes about 6 more minutes on one core; the full run
#          without n = 9 takes about 1.5 minutes, with n = 9 it took 8 minutes 11 seconds on 22 Dec 2026)
# Needs gcc, python3 and the package ortools (pip install -r requirements.txt, from the repository root).
# Exit status 0 means that every step ended as expected: no discrepancies, the counts agree with the
# repository, and the deliberately broken constructions were caught where they are expected to be caught.
set -u
MODE=${1:-quick}
HERE=$(cd "$(dirname "$0")" && pwd)
ROOT=$(cd "$HERE/.." && pwd)
LOG=${2:-$HERE/logs/$MODE}
BUILD=$HERE/build
mkdir -p "$LOG" "$BUILD"
SUMMARY=$LOG/summary.txt
: > "$SUMMARY"
FAIL=0

if [ "$MODE" = full ]; then
  T4N=3000; T2N=300; T3EN=800; T3CN=200; SEEDS="1 2 3"; ARMYN=400; BRUTE=12; ARMY_N=${ARMY_N:-8}
else
  T4N=100; T2N=60; T3EN=100; T3CN=40; SEEDS="1"; ARMYN=40; BRUTE=9; ARMY_N=${ARMY_N:-7}
fi

step() {            # step <name> <command...>: the output goes to $LOG/<name>.log
  local name=$1; shift
  local t0; t0=$(date +%s)
  "$@" > "$LOG/$name.log" 2>&1
  local rc=$?
  echo "$name: exit status $rc, $(( $(date +%s) - t0 )) s" | tee -a "$SUMMARY"
  return $rc
}
expect() {          # expect <name> <extended regular expression>: the log must contain it
  if grep -q -E -- "$2" "$LOG/$1.log"; then
    echo "  ok: $(grep -m1 -E -- "$2" "$LOG/$1.log" | cut -c1-200)" | tee -a "$SUMMARY"
  else
    echo "  FAILED: $1.log does not match: $2" | tee -a "$SUMMARY"; FAIL=1
  fi
}

cd "$HERE" || exit 1
gcc -O3 -march=native -o "$BUILD/army_count" armies/army_count.c || exit 1
gcc -O3 -march=native -o "$BUILD/brute_T" counts/brute_T.c || exit 1

echo "== Appendices A and B: the reductions of Theorems 2, 3, 4 (random CPM instances -> boards -> generic solver)" | tee -a "$SUMMARY"
step lemmas python3 reductions/indep_reductions.py lemmas
expect lemmas 'Lemma 3: Sidon property verified'
expect lemmas 'Lemma 5: all claims verified'
for s in $SEEDS; do
  step "T4_seed$s"  python3 reductions/indep_reductions.py T4  "$T4N"  "$s"; expect "T4_seed$s"  'discrepancies: 0($| )'
  step "T2_seed$s"  python3 reductions/indep_reductions.py T2  "$T2N"  "$s"; expect "T2_seed$s"  'discrepancies: 0($| )'
  step "T3E_seed$s" python3 reductions/indep_reductions.py T3E "$T3EN" "$s"; expect "T3E_seed$s" 'discrepancies: 0($| )'
  step "T3C_seed$s" python3 reductions/indep_reductions.py T3C "$T3CN" "$s"; expect "T3C_seed$s" 'discrepancies: 0($| )'
done

echo "== Sensitivity: deliberately broken constructions (see the header of reductions/indep_reductions.py)" | tee -a "$SUMMARY"
for s in 1 2 3; do   # M = h + 1 instead of h + 2: the wrong answers must appear
  INDEP_MUT=M1 step "mutation_M1_T4_seed$s" python3 reductions/indep_reductions.py T4 400 "$s"
  expect "mutation_M1_T4_seed$s" 'discrepancies: [1-9][0-9]*'
done
# a path of half the length: the layout of Theorem 4 stops on an assertion (rows of different pairs coincide)
INDEP_MUT=PATH1 step mutation_PATH1_T4 python3 reductions/indep_reductions.py T4 400 1
expect mutation_PATH1_T4 'AssertionError'
# every instance on which that assertion fires has edges of different pairs in one row or column
step explain_PATH1 python3 reductions/explain_path1.py 400 1 || { echo "  FAILED: explain_PATH1" | tee -a "$SUMMARY"; FAIL=1; }
echo "  $(tail -n 1 "$LOG/explain_PATH1.log" | cut -c1-220)" | tee -a "$SUMMARY"
# rows 2x instead of a Sidon set: Lemma 4 is violated, caught by an assertion
INDEP_MUT=NOSIDON step mutation_NOSIDON_T2 python3 reductions/indep_reductions.py T2 300 1
expect mutation_NOSIDON_T2 'AssertionError'
# rows 2x^2: a Sidon set only for very small s; tiny random instances may not see the difference
INDEP_MUT=SQUARE step mutation_SQUARE_T2 python3 reductions/indep_reductions.py T2 300 1
echo "  (informational, no pass/fail: $(tail -n 1 "$LOG/mutation_SQUARE_T2.log" | cut -c1-160))" | tee -a "$SUMMARY"

echo "== Appendix D: Theorem 5, armies (generic CP-SAT model of the rules)" | tee -a "$SUMMARY"
for dirs in 1 2; do
  for wb in 3 2 1 0; do
    step "army_ballast${wb}_dirs${dirs}" python3 armies/indep_army.py "$ARMYN" 7 "$wb" "$dirs"
    if [ "$wb" -ge 2 ]; then expect "army_ballast${wb}_dirs${dirs}" 'false "yes": 0, false "no": 0'
    else expect "army_ballast${wb}_dirs${dirs}" 'false "no": 0'; fi
  done
done

echo "== Counts of armies M(n, b) from the rules, against the rows stored in the repository" | tee -a "$SUMMARY"
: > "$LOG/army_count_all.out"
for n in $(seq 2 "$ARMY_N"); do
  step "army_count_$n" "$BUILD/army_count" "$n"
  cat "$LOG/army_count_$n.log" >> "$LOG/army_count_all.out"
done
step army_count_compare python3 armies/compare_army.py "$LOG/army_count_all.out" "$ROOT/armies/count/results/analysis.md"
if [ "$(grep -c 'identical to the repository row' "$LOG/army_count_compare.log")" -eq $(( ARMY_N - 1 )) ]; then
  echo "  ok: $(( ARMY_N - 1 )) rows identical (n = 2..$ARMY_N)" | tee -a "$SUMMARY"
else
  echo "  FAILED: see army_count_compare.log" | tee -a "$SUMMARY"; FAIL=1
fi

echo "== T(n, h) by brute force, n <= $BRUTE, against range_counts/range_all.txt and the OEIS b-file of A099152" | tee -a "$SUMMARY"
step brute_T "$BUILD/brute_T" "$BRUTE"
cp "$LOG/brute_T.log" "$LOG/brute_T_$BRUTE.txt"
step compare_T python3 counts/compare_T.py "$LOG/brute_T_$BRUTE.txt" "$ROOT/range_counts/range_all.txt" "$ROOT/a099152/b099152.txt"
expect compare_T ', 0 differences,'
expect compare_T '^A099152 b-file, n = 2\.\.[0-9]+: all agree'
expect compare_T '^queens A000170, n = 1\.\.[0-9]+: all agree'
expect compare_T '^Hertzsprung A002464 .*: all agree'

echo "== Numerical statements of Sections 1.2, 5 and 6, recomputed from the data files" | tee -a "$SUMMARY"
step check_numbers python3 numbers/check_numbers.py "$ROOT/range_counts/range_all.txt" "$ROOT/a099152/b099152.txt"
echo "  (the output is compared with the text of the paper by eye: see check_numbers.log)" | tee -a "$SUMMARY"

if [ "$FAIL" -eq 0 ]; then echo "ALL STEPS ENDED AS EXPECTED" | tee -a "$SUMMARY"; else echo "SOME STEP FAILED" | tee -a "$SUMMARY"; fi
exit "$FAIL"
