# Статья и дополнительные материалы

*The paper and the Supplement (PDF, English and Russian), their source text, the figures and the build
script. Notes in Russian.*

| файл или папка | что это |
|---|---|
| `Queens_P_NP_EN.pdf`, `Queens_P_NP_RU.pdf` | статья |
| `Queens_P_NP_Supplement_EN.pdf`, `Queens_P_NP_Supplement_RU.pdf` | дополнительные материалы: проверки программами, подробности счёта и измерений, полные таблицы, обзор литературы |
| `src/` | исходный текст: `queens_{ru,en}.md` (статья) и `supplement_{ru,en}.md` (дополнительные материалы), pandoc markdown с формулами LaTeX |
| `figures/` | рисунки (PDF) и сценарий `make_figures.py`, который строит их из данных; имена файлов — по номерам рисунков (`fig2-share` — рис. 2 статьи, `figS1-counts` — рис. S1) |
| `tables.py` | сверяет таблицы, набранные в тексте, с файлами данных (`python3 paper/tables.py`; `python3 paper/tables.py print ru` печатает их) |
| `build.py` | сборка всех четырёх PDF; `python3 paper/build.py ru` — только русских |
| `tex/` | шаблон LaTeX, фильтр pandoc и русские шаблоны переносов |
| `fonts/` | шрифты STIX Two (SIL Open Font License 1.1) |

Сборка: pandoc с шаблоном `tex/template.tex` и фильтром `tex/filter.lua`, затем XeLaTeX в три прохода;
промежуточные файлы — в `build/` (в репозиторий не входит). Нужны pandoc и XeLaTeX из TeX Live; шрифты и
русские переносы лежат здесь же. Правки текста вносятся в обе версии, русскую и английскую.
