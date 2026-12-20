# Выкладка на Zenodo: что загрузить и что вписать

*What to upload to Zenodo and what to enter in the record (in Russian; the English description is in
[`../.zenodo.json`](../.zenodo.json)). `make_bundle.sh` builds the code archive from the last commit.*

Запись создаёт автор со своей учётной записи. Здесь всё, что для неё нужно. Ничего не отправлено.

Порядок, о котором автор решил 20.12.2026: сначала значения уходят в OEIS со ссылкой на репозиторий
(разделы 4 и 5), а запись на Zenodo — после того, как автор вычитает статью.

## 1. Файлы

| файл | откуда |
|---|---|
| `Queens_P_NP_EN.pdf` | `paper/` |
| `Queens_P_NP_RU.pdf` | `paper/` |
| `Queens_P_NP_Supplement_EN.pdf` — дополнительные материалы | `paper/` |
| `Queens_P_NP_Supplement_RU.pdf` | `paper/` |
| `queens-p-np-3.3.zip` — код, журналы проверок, данные | собрать командой `zenodo/make_bundle.sh` (берётся последний коммит) |

Всё это одна запись и один DOI: статья, дополнительные материалы к ней (как приложение у журнальной
статьи), русский перевод обоих и архив кода. Какой файл показывать на странице записи, выбирают
галочкой в столбце Preview — у `Queens_P_NP_EN.pdf` (без галочки Zenodo берёт первый файл по алфавиту).
После публикации файлы можно менять самому только 45 дней; позже — кнопкой New version: у новой
версии свой DOI, а общий DOI записи ведёт на последнюю версию (справка Zenodo, help.zenodo.org).

## 2. Поля записи

| поле | значение |
|---|---|
| Resource type | Publication → Preprint |
| Title | Queens between P and NP-completeness: where the hardness appears. New terms of the sequence A099152 |
| Creators | Cherepanov, Sergii — Independent Researcher, Canada (ORCID, если есть) |
| Publication date | день публикации |
| Version | 3.3 |
| Languages | English, Russian |
| License | Creative Commons Attribution 4.0 International (предложение: так обычно выкладывают препринты; код внутри архива — под MIT, как у ColorSplit) |
| Keywords | n-queens; NP-completeness; #P-completeness; semi-queens; rooks with bounded diagonal range; rooks and bishops; non-attacking chess pieces; permutations with distinct differences; Hertzsprung's problem; exact counting; OEIS A099152; OEIS A396796; discrete tomography; Sidon sets; Lovász local lemma |
| Related works | References → DOI 10.5281/zenodo.23901119 (ColorSplit); References → https://oeis.org/A099152; References → https://oeis.org/A396796 |

Description (английский текст; тот же текст лежит в `.zenodo.json`, где он записан одной строкой HTML):

> A queen is a rook that also attacks along the diagonals of two directions. For rooks, the problems with additional input — blocked squares, or completion of a partial placement — are solvable in polynomial time, whereas for queens they are NP-complete (Gent, Jefferson, Nightingale, 2017). We ask where between the rook and the queen the hardness appears.
>
> Main conclusion: the worst case and typical boards diverge. In the worst case NP-completeness appears at the first step away from the rook: the blocked-squares problem is NP-complete already for a rook that attacks one neighbouring square along a diagonal of one direction, while completion is NP-complete for the whole diagonal of one direction (the semi-queen) and polynomial for every fixed range. On random boards, by contrast, one diagonal stays easy for solvers at every range, and hardness becomes noticeable only near the queen. Joining the rook and the bishop in one piece is not needed for hardness: if rooks and bishops are put on one board as separate pieces, the blocked-squares problem is NP-complete too, although for rooks alone and for bishops alone it is solved by a matching.
>
> We also give two new terms of the OEIS sequence A099152 (placements of n semi-queens on the empty board), a(23) = 2,452,698,322,587,379,741 and a(24) = 38,599,821,607,389,728,249, computed with the author's ColorSplit method carried over to one diagonal. a(23) was also recomputed by a separately written program of the same method (written and run by Meta AI) and by a repeated run on the author's server; all 290 partial sums agree. a(24) was likewise recomputed by that separately written program (all 328 partial sums agree) and by a repeated run on another machine; neither term has been recomputed by a different method yet. The new terms agree with the growth rate 0.65545... claimed in the unrefereed preprint of Oakwood (certXiv:2612.00063, December 2026). We also give exact numbers of placements for pieces of bounded range (five of these sequences were not found in the OEIS; one of them is given up to n = 16 in the book of Kotesovec, Non-attacking chess pieces, 2013, and all its values there agree with ours) and for armies of rooks and bishops of all compositions on boards up to 11 x 11.
>
> The proofs were checked by programs on small instances but have not been independently refereed. Nothing is claimed about P versus NP.
>
> The record contains the paper (24 pages in English, 25 in Russian) and the Supplement (the checks by programs, the details of the counting and of the measurements, the full tables and the literature review), both in English and in Russian, and an archive with the programs, verification logs and measurement data; all numbers on armies are recomputed and compared with the archive by one command. The author worked out the hypotheses and the computations together with Claude, an AI model by Anthropic; the results on queens were then checked separately by another AI system (Meta AI) and by the author on his own server. See Section 10.3 of the paper.

Если запись создаётся не вручную, а через выпуск на GitHub, Zenodo возьмёт поля из `.zenodo.json`
в корне репозитория (файл `CITATION.cff` в этом случае не используется).

## 3. Что проверить перед публикацией

1. **Раздел 10.3 статьи** («Вклад автора и использование ИИ») и строка об авторе под заголовком написаны
   по образцу статьи ColorSplit. Распределение идей и формулировку про ответственность должен
   подтвердить автор.
2. **Лицензии**: MIT для кода (`LICENSE`), CC BY 4.0 для текста — предложение, а не решение.
3. **a(23)** подтверждён второй, отдельно написанной программой того же метода (Meta AI) и повторным
   счётом на сервере автора; **a(24)** — той же второй программой (20.12.2026, все 328 частичных сумм
   совпали) и повторным счётом на другой машине; другим методом не пересчитан ни
   один из них. В статье это сказано прямо (раздел 6.2; дополнительные материалы, S4.6). Если до
   выкладки появится пересчёт a(24) второй программой или пересчёт другим методом, поправить: раздел 1.3,
   раздел 6.2 и раздел 10.3 статьи, разделы S4.3 и S4.6 дополнительных материалов (оба языка),
   `a099152/RESULTS.md`, `a099152/OEIS_DRAFT.md`, затем `python3 paper/tables.py && python3 paper/build.py`.
4. **Строки T(n, h)**: если появятся новые значения, добавить их командой
   `python3 range_counts/range_tools.py table …`, поправить раздел 5 статьи и раздел S3.4 дополнительных материалов и проверить таблицы командой
   `python3 paper/tables.py`.
5. **Доказательства** не проверял независимый человек. Это сказано в разделе 1.3.
   **Препринт Oakwood** (certXiv:2612.00063) о показателе роста A099152 в статье процитирован с
   оговоркой о статусе (раздел 6.3 статьи, раздел S7.6 дополнительных материалов): он создан с помощью ИИ
   и не рецензирован, мы его не проверяли. Если к выкладке его статус изменится (новая версия, рецензия,
   опровержение), поправить эти разделы.
6. **История репозитория** переписана 19.12.2026: в ней только материалы статьи; номера коммитов до
   этой даты изменились, ссылки на них в файлах исправлены.
7. **Имя репозитория**: он открыт и пока называется `test`; автор переименует его 20.12.2026. После
   переименования GitHub перенаправляет старые ссылки, но адрес стоит поправить там, где он записан:
   `armies/LOCAL_RUN.md` (команда `git clone`) и черновики OEIS (`a099152/OEIS_DRAFT.md`,
   `range_counts/OEIS_DRAFT.md`).
8. **Раздел 7 об армиях из ладей и слонов** (версия 3.0) написан за один день. Вторая система ИИ и
   автор его числа не пересчитывали; в статье это сказано в разделах 1.3 и 10.3. Пересчитать всё можно
   одной командой (`armies/LOCAL_RUN.md`). До выкладки стоит сделать вручную поиск в OEIS по членам —
   ряды выписаны в `armies/RESULTS.md`, раздел 4 — и, если что-то найдётся, поправить раздел 7.3 статьи,
   раздел S7.7 дополнительных материалов и открытый вопрос 6. По
   желанию — пересчитать таблицы S14 и S15 отдельной программой при n = 9–11 (сейчас две программы
   сходятся при n ≤ 8) и посчитать n = 12 (`armies/count/armies.c`, около 2,5 часа на двух ядрах).
   Если автор решит выложить статью без этого раздела, версия 2.2 лежит в коммите 2c1136e.

## 4. OEIS — до Zenodo

- Правка A099152 — `a099152/OEIS_DRAFT.md`, новые записи для строк T(n, h) — `range_counts/OEIS_DRAFT.md`.
  В поле LINKS — ссылка на папку репозитория; редакторы проверяют значения по `README.md` этих папок и
  командами `python3 a099152/check.py` и `python3 range_counts/check.py`.
- Перед отправкой новых записей ещё раз сделать поиск по членам в OEIS (последний был 18.12.2026).
- Чего нет и что стоит сказать редакторам: пересчёта другим методом (оба члена A099152 посчитаны двумя
  отдельно написанными программами одного метода); для строк T(n, h) при n ≥ 15 — программ другой схемы.

## 5. После публикации на Zenodo

- Вписать DOI: значок в `README.md` и `README.ru.md`, поле `doi` в `CITATION.cff` (в корне и в
  `preferred-citation`).
- По желанию — добавить DOI в записи OEIS вторым адресом в поле LINKS (это обычная правка записи).
