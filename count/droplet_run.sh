#!/bin/bash
# Все расчёты для OEIS на одной машине: 8 ядер, 16 ГБ памяти, от 100 ГБ диска.
# Запуск из папки count:  ./droplet_run.sh       (лучше внутри tmux: tmux new -s calc)
# Журналы: logs/*.log, out_range/*.log; итог: out_range/*.txt, work24/result_24.txt, logs/mod4_24.txt
set -e
cd "$(dirname "$0")"
command -v gcc >/dev/null || { sudo apt-get update && sudo apt-get install -y build-essential; }
gcc -O3 -march=native -fopenmp -o sqcount sqcount.c
gcc -O3 -march=native -o sym_mod4 sym_mod4.c
gcc -O3 -march=native -o counts_range_dp counts_range_dp.c
mkdir -p logs
# 1) a(24): 2 потока, до 2,2 ГБ памяти, около 40 ГБ диска
( ./sqcount 24 work24 2 16 > logs/a24.out 2> logs/a24.log; echo "a24 код $?" >> logs/status.txt ) &
A24=$!
# 2) остаток a(24) по модулю 4: одно ядро, память почти не нужна
( ./sym_mod4 24 24 > logs/mod4_24.txt; echo "mod4 код $?" >> logs/status.txt ) &
# 3) строки T(n, h) по очереди; пределы n рассчитаны на 16 ГБ вместе с a(24)
( ./run_range_local.sh 2 2 15 22 && ./run_range_local.sh 1 2 15 22 \
  && ./run_range_local.sh 1 3 15 19 && ./run_range_local.sh 2 3 15 19 \
  && ./run_range_local.sh 1 4 15 17 && ./run_range_local.sh 2 4 15 17
  echo "range (основная часть) код $?" >> logs/status.txt
  # n = 23 при h = 2 (около 12 ГБ) — только когда a(24) закончился и освободил память
  while kill -0 $A24 2>/dev/null; do sleep 60; done
  ./run_range_local.sh 2 2 23 23 && ./run_range_local.sh 1 2 23 23
  echo "range n=23 код $?" >> logs/status.txt ) > logs/range.log 2>&1 &
wait
echo "всё закончено" >> logs/status.txt
