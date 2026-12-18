# Статья «Ферзи между P и NP-полнотой: где появляется трудность» (черновик)

Новая тема статьи по решению автора от 18.12.2026: пройти путь от ладей к ферзям по шагам и найти,
на каком шаге появляется NP-полнота. Прежняя статья и все отчёты к ней сохранены в
`archive/CBCS_USP_2026-12-17/`.

| файл | что это |
|---|---|
| `Queens_P_NP_draft_RU.docx`, `.pdf` | черновик, русская версия |
| `Queens_P_NP_draft_EN.docx`, `.pdf` | черновик, английская версия |
| `src/queens_ru.md`, `src/queens_en.md` | исходный текст; правки вносить в оба файла |
| `RESEARCH_1.md` | обзор литературы, шаг 1 |

Сборка (стили берутся из прежней статьи):

```
cd queens_paper
pandoc src/queens_ru.md -o Queens_P_NP_draft_RU.docx --reference-doc=../paper/CBCS_USP_paper_RU.docx
pandoc src/queens_en.md -o Queens_P_NP_draft_EN.docx --reference-doc=../paper/CBCS_USP_paper_EN.docx
soffice --headless --convert-to pdf Queens_P_NP_draft_RU.docx Queens_P_NP_draft_EN.docx
```

Данные и код, на которых стоит черновик: `queens/` (лестница, `LADDER.md`), `chains/` (утверждение 3
и лемма о подразбиении), `goals/form` (единая форма и решатель `xc`).

## Что дальше

1. Главное: ступень «ладьи и одна диагональ» с запретами — NP-полна или полиномиальна (раздел 7
   черновика). Начать с чтения цепочки сведений Gent, Jefferson, Nightingale (2017).
2. Сверить по текстам источники, прочитанные в пересказе (Gent и др., Itai–Rodeh–Tanimoto, Zaker,
   Valiant).
