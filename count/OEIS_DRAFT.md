# Черновик правки записи OEIS A099152 (не отправлено)

Правку вносит автор со своей учётной записи OEIS. Что проверено и чего не хватает — `RESULTS.md`, раздел
«Оговорки»: a(23) подтверждён второй, отдельно написанной программой того же метода (`recount_meta_ai/`),
a(24) подтверждён второй, отдельно написанной программой (Meta AI, все 328 частичных сумм совпали —
`recount_meta_ai/a24/`) и повторным счётом; пересчёта другим методом нет. В OEIS спрашивают, как получены
члены, и ошибочный член в записи хуже отсутствующего.

На 20.12.2026 в записи 23 члена, n = 0…22; последний, a(22), добавлен 05.12.2026.

## Что вносится

Поле DATA — дописать в конец:

```
2452698322587379741, 38599821607389728249
```

Длина строки DATA после правки: 253 (обычный предел OEIS — около 260 знаков).

Поле EXTENSIONS — добавить строку (дата — день отправки):

```
a(23)-a(24) from _Sergii Cherepanov_, <Mon DD YYYY>
```

Поле LINKS — по желанию: ссылка на описание метода и программу. Репозиторий с программой открыт, но для
ссылки лучше постоянный адрес — запись на Zenodo, как у ColorSplit.

Ключевое слово `more` остаётся.

Асимптотика. В записи на 19.12.2026 нет ни формулы, ни асимптотики. 12.12.2026 вышел препринт Oakwood
(certXiv:2612.00063) с заявленным показателем роста 0,65545318586834…; он не рецензирован. В эту правку
мы асимптотику не вносим: это чужой и пока не проверенный результат, и добавлять его в запись — дело
его автора или редакторов. В пояснении для редакторов можно одной фразой сказать, что новый член
согласуется с этим показателем (`growth_check.txt`).

## Файл для загрузки

`b099152.txt` — таблица «n a(n)» для n = 0…24 в формате b-файла OEIS.

## Пояснение для редакторов (на английском, можно сократить)

```
a(23) and a(24) computed by a transfer over the diagonals c - r = n-1, ..., 1 with merging of the states that have
the same sets of occupied rows and columns; the board is split into the diagonals above the main one,
the main diagonal and the diagonals below it, and the two halves are joined on complementary sets.
The program reproduces a(1)..a(22). Checks: partial sums against exhaustive enumeration for n <= 12;
a(n) mod 4 obtained independently from the numbers of solutions symmetric under transposition and
under the half-turn (a(n) == fixT + fixR - 1 mod 4), n <= 24; for a(23) a recount without the use of
symmetry and a recount by a separately written program of the same method (sorted arrays instead of
hash tables, no symmetry), which agreed with ours in all 290 partial sums. The ratios a(23)/a(22) = 15.08235 and a(24)/a(23) = 15.73770 exceed n*rho by 0.0069 and
0.0068, where rho = 0.6554531858... is the growth rate claimed in J. Oakwood's preprint
certXiv:2612.00063; the value of a(24) fell within an interval forecast from this before the run.
```
