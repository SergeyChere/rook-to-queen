# The paper and the Supplement

| file or folder | what it is |
|---|---|
| `Queens_P_NP_EN.pdf` | the paper |
| `Queens_P_NP_Supplement_EN.pdf` | the Supplement: checks by programs, details of the counts and measurements, full tables, literature review |
| `src/` | source text: `queens_en.md` (paper) and `supplement_en.md` (Supplement), pandoc markdown with LaTeX formulas |
| `figures/` | the figures (PDF) and the script `make_figures.py` that builds them from the data; file names follow the figure numbers (`fig2-share` is Fig. 2 of the paper, `figS1-counts` is Fig. S1) |
| `tables.py` | compares the tables typed in the text with the data files (`python3 paper/tables.py`; `python3 paper/tables.py print en` prints them) |
| `build.py` | builds both PDFs |
| `tex/` | the LaTeX template and the pandoc filter |
| `fonts/` | the STIX Two fonts (SIL Open Font License 1.1) |

Build: pandoc with the template `tex/template.tex` and the filter `tex/filter.lua`, then XeLaTeX in three
passes; intermediate files go to `build/` (not part of the repository). Requires pandoc and XeLaTeX from
TeX Live; the fonts are included here. Corrections to the text go into `src/queens_en.md` and
`src/supplement_en.md`.
