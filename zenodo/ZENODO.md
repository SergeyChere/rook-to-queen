# Выкладка на Zenodo: что загрузить и что вписать

Запись создаёт автор со своей учётной записи. Здесь всё, что для неё нужно. Ничего не отправлено.

## 1. Файлы

| файл | откуда |
|---|---|
| `Queens_P_NP_EN.pdf` | `paper/` |
| `Queens_P_NP_RU.pdf` | `paper/` |
| `queens-p-np-3.0.zip` — код, журналы проверок, данные | собрать командой `zenodo/make_bundle.sh` (берётся последний коммит) |

Первым в списке файлов стоит поставить английский PDF: Zenodo показывает его в окне просмотра.

## 2. Поля записи

| поле | значение |
|---|---|
| Resource type | Publication → Preprint |
| Title | Queens between P and NP-completeness: where the hardness appears. New terms of the sequence A099152 |
| Creators | Cherepanov, Sergii — Independent Researcher, Canada (ORCID, если есть) |
| Publication date | день публикации |
| Version | 3.0 |
| Languages | English, Russian |
| License | Creative Commons Attribution 4.0 International (предложение: так обычно выкладывают препринты; код внутри архива — под MIT, как у ColorSplit) |
| Keywords | n-queens; NP-completeness; #P-completeness; semi-queens; rooks with bounded diagonal range; rooks and bishops; non-attacking chess pieces; permutations with distinct differences; Hertzsprung's problem; exact counting; OEIS A099152; OEIS A396796; discrete tomography; Sidon sets; Lovász local lemma |
| Related works | References → DOI 10.5281/zenodo.23901119 (ColorSplit); References → https://oeis.org/A099152; References → https://oeis.org/A396796 |

Description (английский текст; тот же текст лежит в `.zenodo.json`, где он записан одной строкой HTML):

> A queen is a rook that also attacks along the diagonals of two directions. For rooks, the problems with additional input — blocked squares, or completion of a partial placement — are solvable in polynomial time, whereas for queens they are NP-complete (Gent, Jefferson, Nightingale, 2017). We ask where between the rook and the queen the hardness appears.
>
> In the worst case it appears with the first diagonal: for a rook that attacks along the diagonals of one direction (the semi-queen), both problems on the whole board are NP-complete and counting is #P-complete (for a sub-board this is known from discrete tomography). If the piece attacks only h squares along the diagonal, the blocked-squares problem is NP-complete already for h = 1, while completion is polynomial for every fixed h. On random boards the picture is different: one diagonal stays easy for solvers, and hardness builds up gradually with the second diagonal.
>
> We also give two new terms of the OEIS sequence A099152 (placements of n semi-queens on the empty board), a(23) = 2,452,698,322,587,379,741 and a(24) = 38,599,821,607,389,728,249, computed with the author's ColorSplit method carried over to one diagonal. The program reproduces all 22 known terms, and both new terms passed a check modulo 4 by a separate program and forecasts committed before the computation. a(23) was also recomputed by a separately written program of the same method (written and run by Meta AI) and by a repeated run on the author's server; all 290 partial sums agree. a(24) has so far been computed by one program, and neither term has been recomputed by a different method yet. The new terms agree with the growth rate 0.65545... claimed in the unrefereed preprint of Oakwood (certXiv:2612.00063, December 2026). For pieces of bounded range we give exact numbers of placements; five of these sequences were not found in the OEIS. Their share among the placements of rooks tends to e^(-h) for one diagonal and to e^(-2h) for two, and 90% of the effect of the whole diagonal is reached at about half of its length.
>
> Finally, rooks and bishops are put on one board as separate pieces (an army: no piece attacks another). For rooks alone and for bishops alone the blocked-squares problem is solved by a matching; for a mixed army it is NP-complete, also when the bishops attack along one diagonal direction, and it is polynomial while the pieces of one kind are at most a fixed number. The armies of all compositions are counted on the empty board up to 11 x 11, split by the colours of the bishops, with an exact formula for one bishop; on random boards the instances missed by cheap checks occur only for mixed compositions. This part was added last and has passed fewer checks than the rest: it was not recomputed by the second AI system or by the author.
>
> The proofs were checked by programs on small instances but have not been independently refereed. Nothing is claimed about P versus NP.
>
> The main text gives the results, the ideas of the proofs, the numbers and the figures; the full proofs, the checks, the details of the measurements and the literature review are in the appendices. The record contains the paper in English and in Russian and an archive with the programs, verification logs and measurement data. The author worked out the hypotheses and the computations together with Claude, an AI model by Anthropic; the results on queens were then checked separately by another AI system (Meta AI) and by the author on his own server. See Section 9.3 of the paper.

Если запись создаётся не вручную, а через выпуск на GitHub, Zenodo возьмёт поля из `.zenodo.json`
в корне репозитория (файл `CITATION.cff` в этом случае не используется).

## 3. Что проверить перед публикацией

1. **Раздел 9.3 статьи** («Вклад автора и использование ИИ») и строка об авторе под заголовком написаны
   по образцу статьи ColorSplit. Распределение идей и формулировку про ответственность должен
   подтвердить автор.
2. **Лицензии**: MIT для кода (`LICENSE`), CC BY 4.0 для текста — предложение, а не решение.
3. **a(23)** подтверждён второй, отдельно написанной программой того же метода (Meta AI) и повторным
   счётом на сервере автора; **a(24)** пока посчитан одной программой; другим методом не пересчитан ни
   один из них. В статье это сказано прямо (раздел 5.3, приложение D.4). Если до выкладки появится
   пересчёт a(24) второй программой или пересчёт другим методом, поправить: аннотацию, раздел 1.3, раздел 5.3 и приложение
   D.4 в обоих файлах `paper/src/`, `count/RESULTS.md`, `count/OEIS_DRAFT.md`, затем
   `python3 paper/tables.py && python3 paper/build.py`.
4. **Строки T(n, h)**: если появятся новые значения, добавить их командой
   `python3 count/range_tools.py table …`, поправить раздел 4.4 и приложение D.2 и проверить таблицы командой
   `python3 paper/tables.py`.
5. **Доказательства** не проверял независимый человек. Это сказано в разделе 1.3.
   **Препринт Oakwood** (certXiv:2612.00063) о показателе роста A099152 в статье процитирован с
   оговоркой о статусе (раздел 5.4, приложение F.5): он создан с помощью ИИ и не рецензирован, мы его не
   проверяли. Если к выкладке его статус изменится (новая версия, рецензия, опровержение), поправить
   раздел 5.4 и приложение F.5.
6. **История репозитория** переписана 19.12.2026: в ней только материалы статьи; номера коммитов до
   этой даты изменились, ссылки на них в файлах исправлены.
7. **Имя репозитория**: он открыт и называется `test`; содержательное имя стоит дать до выкладки
   (после переименования GitHub перенаправляет старые ссылки).
8. **Раздел 7 об армиях из ладей и слонов** (версия 3.0) написан за один день. Вторая система ИИ и
   автор его числа не пересчитывали; в статье это сказано в разделах 1.3, 7 и 9.3. До выкладки стоит
   сделать вручную поиск в OEIS по членам — ряды выписаны в `armies/RESULTS.md`, раздел 4 — и, если
   что-то найдётся, поправить раздел 7.2 («Что известно»), приложение G.7 и открытый вопрос 11. По
   желанию — пересчитать таблицы 18 и 19 отдельной программой при n = 9–11 (сейчас две программы
   сходятся при n ≤ 8) и посчитать n = 12 (`armies/count/armies.c`, около 2,5 часа на двух ядрах).
   Если автор решит выложить статью без этого раздела, версия 2.2 лежит в коммите 2c1136e.

## 4. После публикации

- Вписать DOI: значок в `README.md` и `README.ru.md`, поле `doi` в `CITATION.cff` (в корне и в
  `preferred-citation`), ссылку в `count/OEIS_DRAFT.md` и `count/OEIS_RANGE_DRAFT.md` (поле LINKS).
- В OEIS: правка A099152 (`count/OEIS_DRAFT.md`) и новые записи (`count/OEIS_RANGE_DRAFT.md`) — после
  независимого пересчёта и повторного поиска по членам.
