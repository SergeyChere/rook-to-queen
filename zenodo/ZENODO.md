# Выкладка на Zenodo: что загрузить и что вписать

Запись создаёт автор со своей учётной записи. Здесь всё, что для неё нужно. Ничего не отправлено.

## 1. Файлы

| файл | откуда |
|---|---|
| `Queens_P_NP_EN.pdf` | `paper/` |
| `Queens_P_NP_RU.pdf` | `paper/` |
| `queens-p-np-1.2.zip` — код, журналы проверок, данные | собрать командой `zenodo/make_bundle.sh` (берётся последний коммит) |

Первым в списке файлов стоит поставить английский PDF: Zenodo показывает его в окне просмотра.

## 2. Поля записи

| поле | значение |
|---|---|
| Resource type | Publication → Preprint |
| Title | Queens between P and NP-completeness: where the hardness appears. New terms of the sequence A099152 |
| Creators | Cherepanov, Sergii — Independent Researcher, Canada (ORCID, если есть) |
| Publication date | день публикации |
| Version | 1.2 |
| Languages | English, Russian |
| License | Creative Commons Attribution 4.0 International (предложение: так обычно выкладывают препринты; код внутри архива — под MIT, как у ColorSplit) |
| Keywords | n-queens; NP-completeness; #P-completeness; semi-queens; rooks with bounded diagonal range; permutations with distinct differences; Hertzsprung's problem; exact counting; OEIS A099152; OEIS A396796; discrete tomography; Sidon sets; Lovász local lemma |
| Related works | References → DOI 10.5281/zenodo.23901119 (ColorSplit); References → https://oeis.org/A099152; References → https://oeis.org/A396796 |

Description (английский текст; тот же текст лежит в `.zenodo.json`):

> A queen is a rook plus two diagonal directions. For rooks, placement problems with additional input
> (blocked squares, completion of a partial placement) are polynomial; for queens they are NP-complete
> (Gent, Jefferson, Nightingale, 2017). The paper asks where between rooks and queens NP-completeness
> appears.
>
> **Theory.** Hardness appears with the first diagonal: for the piece that attacks along its row, its
> column and the diagonals of one direction, the blocked-squares problem and the completion problem on
> the whole board are NP-complete and counting is #P-complete (the sub-board version with excluded
> diagonals is known as binary tomography with three directions). If the diagonal attack is limited to
> h squares, the blocked-squares problem is NP-complete already for h = 1, while completion is
> polynomial for every fixed h (the latter also follows from a known theorem on conflict-free
> matchings). All reductions were checked by code on thousands of small instances; the proofs have not
> been independently refereed.
>
> **Measurements.** On random boards one diagonal stays easy for solvers at every range; with two
> diagonals hardness builds up gradually as the range becomes comparable with the side of the board.
> Predictions were recorded before the runs, and the failed ones are reported.
>
> **Counting.** New terms of OEIS A099152 (placements of n rooks with one diagonal on the empty board):
> a(23) = 2,452,698,322,587,379,741 and a(24) = 38,599,821,607,389,728,249, obtained by a method that grew out of the author's ColorSplit; the
> program reproduces all 22 known terms, but the new term has not yet been recomputed by an independent
> method. The new term agrees with the growth rate 0.65545... claimed in the unrefereed preprint of
> Oakwood (certXiv:2612.00063, December 2026). Exact numbers of placements of rooks with diagonal range
> h for all n ≤ 14; five of these sequences were not found in the OEIS. For a fixed range h their share
> among the rook placements tends to e^(-h) with one diagonal and e^(-2h) with two; 90% of the effect of
> the whole diagonal is reached at a range of 0.54-0.70 of the side of the board, which is explained by
> counting pairs of squares.
>
> The record contains the paper in English and in Russian and an archive with the programs,
> verification logs and measurement data. Nothing is claimed about P versus NP. The research was done
> with the help of Claude, an AI model by Anthropic; see Section 13 of the paper.

Если запись создаётся не вручную, а через выпуск на GitHub, Zenodo возьмёт поля из `.zenodo.json`
в корне репозитория (файл `CITATION.cff` в этом случае не используется).

## 3. Что проверить перед публикацией

1. **Раздел 13 статьи** («Вклад автора и использование ИИ») и строка об авторе под заголовком написаны
   по образцу статьи ColorSplit. Распределение идей и формулировку про ответственность должен
   подтвердить автор.
2. **Лицензии**: MIT для кода (`LICENSE`), CC BY 4.0 для текста — предложение, а не решение.
3. **a(23) и a(24)** получены одним методом. В статье это сказано прямо (раздел 9.5). Если до выкладки будет
   независимый пересчёт или появится a(24), поправить: аннотацию, разделы 9.4 и 9.5 в обоих файлах
   `paper/src/`, `count/RESULTS.md`, `count/OEIS_DRAFT.md`, затем `python3 paper/build.py`.
4. **Строки T(n, h)**: если локальный счёт (`count/LOCAL_RUN.md`) даст значения при n > 14, добавить их
   командой `python3 count/range_tools.py table …` и поправить раздел 5.4.
5. **Доказательства** не проверял независимый человек. Это сказано в разделе 1.3.
   **Препринт Oakwood** (certXiv:2612.00063) о показателе роста A099152 в статье процитирован с
   оговоркой о статусе (раздел 9.1): он создан с помощью ИИ и не рецензирован, мы его не проверяли.
   Если к выкладке его статус изменится (новая версия, рецензия, опровержение), поправить разделы 9.1
   и 9.5.
6. **История репозитория**: файлы прежней работы убраны из дерева, но остаются в старых коммитах. Архив
   `queens-p-np-1.2.zip` их не содержит. Если репозиторий станет открытым, старые коммиты тоже будут
   видны; чистая история получается только в новом репозитории или после переписывания истории.
7. **Имя репозитория**: сейчас он называется `test`; перед открытием стоит дать ему содержательное имя.

## 4. После публикации

- Вписать DOI: значок в `README.md` и `README.ru.md`, поле `doi` в `CITATION.cff` (в корне и в
  `preferred-citation`), ссылку в `count/OEIS_DRAFT.md` и `count/OEIS_RANGE_DRAFT.md` (поле LINKS).
- В OEIS: правка A099152 (`count/OEIS_DRAFT.md`) и новые записи (`count/OEIS_RANGE_DRAFT.md`) — после
  независимого пересчёта и повторного поиска по членам.
