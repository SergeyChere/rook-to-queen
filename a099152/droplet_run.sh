#!/bin/bash
# Все расчёты для OEIS на одной машине: 8 ядер, 16 ГБ памяти, от 100 ГБ диска.
# Так автор считал a(24) и строки T(n, h) на своём сервере 19.12.2026 (тогда скрипт лежал в папке count/;
# пути исправлены после перестройки репозитория 20.12.2026).
# Запуск из папки a099152:  ./droplet_run.sh       (лучше внутри tmux: tmux new -s calc)
# Журналы: logs/*.log, ../range_counts/out_range/*.log; итог: ../range_counts/out_range/*.txt,
#          work24/result_24.txt, logs/mod4_24.txt
set -e
cd "$(dirname "$0")"
command -v gcc >/dev/null || { sudo apt-get update && sudo apt-get install -y build-essential; }
gcc -O3 -march=native -fopenmp -o sqcount sqcount.c
gcc -O3 -march=native -o sym_mod4 sym_mod4.c
RANGE=../range_counts/run_range_local.sh      # сам собирает counts_range_dp в папке range_counts
mkdir -p logs
# 1) a(24): 2 потока, до 2,2 ГБ памяти, около 40 ГБ диска
( ./sqcount 24 work24 2 16 > logs/a24.out 2> logs/a24.log; echo "a24 код $?" >> logs/status.txt ) &
A24=$!
# 2) остаток a(24) по модулю 4: одно ядро, память почти не нужна
( ./sym_mod4 24 24 > logs/mod4_24.txt; echo "mod4 код $?" >> logs/status.txt ) &
# 3) строки T(n, h) по очереди; пределы n рассчитаны на 16 ГБ вместе с a(24)
( $RANGE 2 2 15 22 && $RANGE 1 2 15 22 \
  && $RANGE 1 3 15 19 && $RANGE 2 3 15 19 \
  && $RANGE 1 4 15 17 && $RANGE 2 4 15 17
  echo "range (основная часть) код $?" >> logs/status.txt
  # n = 23 при h = 2 (около 12 ГБ) — только когда a(24) закончился и освободил память
  while kill -0 $A24 2>/dev/null; do sleep 60; done
  $RANGE 2 2 23 23 && $RANGE 1 2 23 23
  echo "range n=23 код $?" >> logs/status.txt ) > logs/range.log 2>&1 &
wait
echo "всё закончено" >> logs/status.txt
