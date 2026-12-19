#!/bin/bash
# Все расчёты для OEIS на одной машине (Linux, 8 ядер, от 32 ГБ памяти, от 100 ГБ диска).
# Запуск из папки count:  ./droplet_run.sh       (лучше внутри tmux: tmux new -s calc)
# Журналы: logs/*.log; итог: out_range/*.txt, work24/result_24.txt, logs/mod4_24.txt
set -e
cd "$(dirname "$0")"
command -v gcc >/dev/null || { sudo apt-get update && sudo apt-get install -y build-essential; }
gcc -O3 -march=native -fopenmp -o sqcount sqcount.c
gcc -O3 -march=native -o sym_mod4 sym_mod4.c
gcc -O3 -march=native -o counts_range_dp counts_range_dp.c
mkdir -p logs
# 1) a(24): 2 потока, до 2,2 ГБ памяти, около 40 ГБ диска
( ./sqcount 24 work24 2 16 > logs/a24.out 2> logs/a24.log; echo "a24 код $?" >> logs/status.txt ) &
# 2) остаток a(24) по модулю 4: одно ядро
( ./sym_mod4 24 24 > logs/mod4_24.txt; echo "mod4 код $?" >> logs/status.txt ) &
# 3) строки T(n, h): по очереди, чтобы большие n не делили память
( ./run_range_local.sh 2 2 15 24 && ./run_range_local.sh 1 2 15 24 \
  && ./run_range_local.sh 1 3 15 20 && ./run_range_local.sh 2 3 15 20 \
  && ./run_range_local.sh 1 4 15 18 && ./run_range_local.sh 2 4 15 18; echo "range код $?" >> logs/status.txt ) > logs/range.log 2>&1 &
wait
echo "всё закончено" >> logs/status.txt
