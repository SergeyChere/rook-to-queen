#!/bin/bash
# Счёт T(n, h) для подачи в OEIS: по одному файлу на (число диагоналей, дальность).
# Запуск:  ./run_range_local.sh DIRS H NMIN NMAX      например  ./run_range_local.sh 1 2 15 24
# Вывод:   out_range/range_dDIRS_hH.txt (значения) и out_range/range_dDIRS_hH.log (состояния, время).
# Счёт можно прервать: готовые n уже записаны; продолжить — тот же запуск с большим NMIN.
set -e
cd "$(dirname "$0")"
[ $# -eq 4 ] || { echo "нужно: ./run_range_local.sh DIRS H NMIN NMAX"; exit 1; }
[ -x ./counts_range_dp ] || gcc -O3 -march=native -o counts_range_dp counts_range_dp.c
mkdir -p out_range
for n in $(seq "$3" "$4"); do
  ./counts_range_dp "$n" "$n" "$1" "$2" "$2" >> "out_range/range_d$1_h$2.txt" 2>> "out_range/range_d$1_h$2.log"
  tail -1 "out_range/range_d$1_h$2.log"
done
