# Два прогона, которые не поместились в облачную сессию (18.12.2026)

Оба — часы счёта на двух ядрах. Нужны python-sat, scipy, numpy, ortools и собранный `goals/form/xc`
(`cd goals/form && gcc -O3 -march=native -o xc xc.c`).

```
cd queens
python3 ladder2.py exdiag exdiag_n20_d3.csv 20 3      # одна диагональ, исключённые диагонали, n = 20
python3 ladder2.py scaling4 scaling4_n64.csv 64       # ферзи, запрещённые клетки, n = 64
```

Результаты пишутся построчно, прогон можно прервать. Пришлите оба файла; предсказания для них уже
записаны в `PREDICTIONS2.md` (E3, S1, S2).
