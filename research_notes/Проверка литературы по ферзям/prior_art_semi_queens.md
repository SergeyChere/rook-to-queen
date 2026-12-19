# Проверка новизны: сложность задач о «полуферзях» (ладья + одна диагональ) — достройка, запрещённые клетки, исключённые диагонали

Состояние литературы на 18 декабря 2026 года. Итоговая версия заметок.

**Как читать статусы.** **[полный текст]** — работа открыта целиком и прочитана через инструмент чтения страниц
(инструмент пересказывает текст; глазами дословно сверены только аннотация и ключевые слова Brunetti и др.);
**[полный текст, частично]** — прочитана только часть длинной страницы, объём указан; **[аннотация]** — только
аннотация или карточка; **[вторичный источник]** — утверждение взято из другой работы или из Википедии,
первоисточник не открыт; **[собственная проверка]** — наш расчёт, а не литература.

**Обозначения из нашей статьи.** T2 — BLOCKED SEMI-QUEENS (разрешённые клетки A, вся доска n×n, n фигур);
T3-C — SEMI-QUEENS COMPLETION; T3-E — исключённые диагонали на под-доске (строки R, столбцы C, исключённые
диагонали D); Сл.1 — #P-полнота подсчёта; ОВ1 — открытый вопрос 1 статьи (исключённые диагонали одного
направления на всей доске).

## 1. Утверждается ли где-нибудь сложность вариантов «достройка / запрещённые клетки / исключённые диагонали» для полуферзей, «ладей с одной диагональю», других фигур, на обычной или тороидальной доске?

### Takeaway

Утверждений T2 и T3-C в шахматных терминах не найдено (73 запроса, список ниже), но ядро результата опубликовано
в другой терминологии: задача «строки + столбцы + одно направление диагоналей, все предписанные суммы равны 0
или 1» NP-полна (Brunetti, Del Lungo, Gritzmann, de Vries, 2008), и это частный случай T3-E; та же задача —
NUMERICAL 3-DIMENSIONAL MATCHING с попарно различными числами (Hulett, Will, Woeginger, 2008). Сам тезис
«трудность появляется с первой диагональю» — это известная с 1999 года граница дискретной томографии «два
направления — P, три направления — NP-полно» (Gardner, Gritzmann, Prangenberg).

#### Вердикт

| утверждение статьи | найдено ли | что именно известно |
|---|---|---|
| T3-E (под-доска, исключённые диагонали одного направления) | **да, в эквивалентной формулировке** | совпадает с 0-1-CONSISTENCY при трёх направлениях (2008) и с N3DM с различными числами (2008) в случае «разрешённых диагоналей ровно \|R\|»; NP-трудность T3-E следует без нового рассуждения |
| тезис «граница P / NP-полнота проходит между ладьями и первой диагональю» | **да, для задач с предписанными суммами по линиям** | 2 направления — P, 3 и более — NP-полно (1999, целые данные; 2008, данные 0/1) |
| T2 (запрещённые клетки, вся доска) | не найдено | следует из T3-E набивкой доски; набивка для полуферзей не опубликована |
| T3-C (достройка) | не найдено | ближайшее — «достройка ладей с предписанными числами фигур на диагоналях» (Brunetti и др., Corollary 3); для ферзей набивка сделана у Gent и др. (2017) |
| Сл.1 (#P-полнота) | не найдено | почти тривиально (перманент); есть сохраняющие число решений сведения для N3DM с различными числами (2024) и для томографии (2008) |
| что-либо противоречащее T2, T3, Сл.1 | не найдено | гипотеза о двоичных X-лучах касается только случая «вся доска, заданы n диагоналей» и теоремам не противоречит |

Вывод для статьи: заявлять новизну факта «с одной диагональю задача NP-полна» нельзя. Не найденными остаются
формулировки T2 и T3-C для полной доски, лемма о набивке и элементарное доказательство через множество Сидона.
Нужны ссылки на Brunetti и др. (2008), Gardner–Gritzmann–Prangenberg (1999), Hulett–Will–Woeginger (2008) и на
литературу об X-лучах перестановок.

### Cited Findings

**Дискретная томография (главная находка).**

- Brunetti, Del Lungo, Gritzmann, de Vries, «On the reconstruction of binary and permutation matrices under
  (binary) tomographic constraints», Theoret. Comput. Sci. 406 (2008) 63–71. Theorem 1: при m ≥ 3 и попарно
  линейно независимых s1,…,sm ∈ Z² задачи 0-1-CONSISTENCY(S1,…,Sm) и 0-1-UNIQUENESS(S1,…,Sm) NP-полны. Вход:
  число n и значение 0 или 1 для каждой прямой каждого направления; вопрос: есть ли двоичная матрица n×n с
  такими суммами по прямым. Формулировка получена двумя независимыми проходами инструмента. **[полный текст]** —
  [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0304397508004131)
- Доказательство Theorem 1 идёт от трёхмерных двоичных таблиц с суммами 0/1 по прямым (0-1-CONSISTENCY_3,
  NP-полнота — Irving, Jerrum 1994) через Theorem 4 (подъём размерности) и Theorem 7 (проекция на плоскость;
  преобразование полиномиально и сохраняет число решений). По словам авторов, Theorem 1 показывает, что
  результат Gardner–Gritzmann–Prangenberg сохраняется и тогда, когда все данные двоичные. **[полный текст]** —
  [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0304397508004131)
- Там же, Theorem 2: PERMUTATION(S3) NP-полна при s3 = (1,1) или (−1,1). Вход: n и неотрицательные целые цели
  для каждой диагонали; вопрос: есть ли матрица перестановки n×n с такими суммами по диагоналям. Цели не
  ограничены значениями 0/1; сведение — от RNMTS (Yu, 1996). **[полный текст]** —
  [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0304397508004131)
- Там же, Corollary 3: PRESCRIBEDPERMUTATION(S3,…,Sm) NP-полна при m ≥ 3. Дополнительно задана частичная
  матрица перестановки P на строках F1 и столбцах F2, искомая матрица должна совпадать с P на F1×F2. В
  доказательстве F1, F2 — строки и столбцы с нулевым значением в экземпляре 0-1-CONSISTENCY, P — любая матрица
  перестановки на этом блоке, цели увеличиваются на вклад P и перестают быть двоичными. **[полный текст]** —
  [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0304397508004131)
- Там же, о ферзях: случай m = 4 с направлениями (1,0), (0,1), (1,1), (1,−1) и единичными суммами по строкам и
  столбцам связан с задачей об n ферзях; авторы отмечают частичный контраст между Corollary 3 для двух
  диагональных направлений и известными результатами о ферзях (расстановка есть при n = 1 и n ≥ 4). Сложность
  достройки ферзей отдельным утверждением не формулируется. **[полный текст]** —
  [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0304397508004131)
- Аннотация и ключевые слова той же работы (сверено глазами в браузере): результаты переносятся на матрицы
  перестановок и толкуются в терминах других комбинаторных задач, «including the queens' problem»; среди
  ключевых слов — Queens' problem, Bipartite matching, Contingency table, Permutation. **[аннотация]** —
  [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0304397508004131)
- Gardner, Gritzmann, Prangenberg, «On the computational complexity of reconstructing lattice sets from their
  X-rays», Discrete Math. 202 (1999) 45–71: для конечных подмножеств целочисленной решётки, заданных суммами по
  прямым m попарно непараллельных направлений, проверка совместности, единственность и восстановление
  полиномиальны при m = 2 и NP-полны (или NP-эквивалентны) при m ≥ 3. **[аннотация]** —
  [TUM portal](https://portal.fis.tum.de/en/publications/on-the-computational-complexity-of-reconstructing-lattice-sets-fr/)
- Alpers, Gritzmann, «On the Reconstruction of Static and Dynamic Discrete Structures» (обзор, 2018), Theorem 13:
  CONSISTENCY и UNIQUENESS лежат в P при |S| ≤ 2 и NP-полны при |S| ≥ 3; подсчётная версия при |S| ≥ 3 полна в
  подсчётном классе (обозначение класса в пересказе искажено); при трёх направлениях матрица целочисленной
  программы перестаёт быть вполне унимодулярной. **[полный текст, частично: первые 100 тыс. знаков из
  123 тыс.]** — [arXiv 1809.06141](https://arxiv.org/pdf/1809.06141)
- Li, Liu, Yao (2026) пересказывают Theorem 1 Brunetti и др. так: существование целочисленной треугольной
  таблицы сопряжённости NP-полно уже при двоичных маргиналах; Theorem 2 — распознавание X-луча перестановки
  NP-полно. **[полный текст]** — [arXiv 2608.01442](https://arxiv.org/pdf/2608.01442)

**N3DM с различными числами (та же задача под другим именем).**

- Википедия: Hulett, Will, Woeginger, «Multigraph realizations of degree sequences: Maximization is easy,
  minimization is hard», Oper. Res. Lett. 36(5) (2008) 594–596, Corollary 8 — NUMERICAL 3-DIMENSIONAL MATCHING
  сильно NP-трудна, даже когда входные мультимножества — множества и попарно не пересекаются.
  **[вторичный источник]** — [Wikipedia](https://en.wikipedia.org/wiki/Numerical_3-dimensional_matching)
- MIT Hardness Group, «Tetris with Few Piece Types» (arXiv 2404.10712): Problem 3.2 — Numerical 3DM with Distinct
  Integers (множества A, B, C по n чисел, все 3n чисел различны, каждая тройка даёт сумму t); сильная
  NP-трудность при различных числах приписана [HWW08]; Theorem 3.3 — 3-Partition и Numerical 3DM с различными
  числами сильно ASP-полны, сведения взаимно однозначны на решениях. **[полный текст, частично: знаки
  0–200 тыс. из 572 тыс.]** — [ar5iv 2404.10712](https://ar5iv.labs.arxiv.org/html/2404.10712)
- Википедия «3-partition problem»: вариант с различными входами так же труден, как общий; рядом стоит ссылка на
  Hulett, Will, Woeginger (2008). **[вторичный источник]** —
  [Wikipedia](https://en.wikipedia.org/wiki/3-partition_problem)

**X-лучи перестановок: здесь полуферзи названы почти прямо.**

- Bebeacua, Mansour, Postnikov, Severini, «On the X-rays of permutations», Electron. Notes Discrete Math. 20
  (2005) 193–203: X-луч перестановки — последовательность сумм по (анти)диагоналям её матрицы; распознавание
  X-луча NP-полно (ссылки на Brunetti и др. и Gardner–Gritzmann–Prangenberg); подсчёт двоичных X-лучей описан
  как задача о ферзях, изменённая так, что вдоль одного из диагональных направлений ферзи друг друга не бьют;
  задача полиномиальна, если матрица «намотана на цилиндр» (ссылка на Del Lungo). **[полный текст]** —
  [arXiv math/0506334](https://arxiv.org/pdf/math/0506334)
- OEIS A099152 (Bebeacua, Severini, 2004): число матриц перестановок n×n с суммой 0 или 1 по каждой диагонали
  одного направления — 1, 1, 1, 3, 7, 23, 83, 405, 2113, 12657, 82297, 596483, …; комментарии: «modified
  n-queens problem»; перестановки с попарно различными p(i) − i; совершенные экстремальные последовательности
  типа Сколема; трансверсали матрицы n×n с элементами i + j (Cavenagh–Wanless). О сложности ничего.
  **[полный текст записи]** — [OEIS A099152](https://oeis.org/A099152)
- OEIS A006717: число расстановок 2n+1 полуферзей на тороидальной доске (трансверсали циклического латинского
  квадрата, ортоморфизмы, полные отображения циклической группы). О сложности ничего. **[полный текст записи]** —
  [OEIS A006717](https://oeis.org/A006717)

**Работы о ферзях и других фигурах.**

- Gent, Jefferson, Nightingale, «Complexity of n-Queens Completion», JAIR 59 (2017) 815–848: Problem 4 (Excluded
  Diagonals Problem) — экземпляр ⟨n, C, R, D−, D+⟩, исключаются диагонали обоих направлений; Theorem 37 —
  достройка NP-полна и #P-полна; Corollary 38 — Blocked n-Queens NP-полна и #P-полна. Слабых фигур, одного
  направления диагоналей, тороидальной достройки и вопроса «какое ограничение создаёт трудность» в статье нет.
  **[полный текст]** — [eprints.whiterose.ac.uk](https://eprints.whiterose.ac.uk/141513/1/n_queens_jair.pdf)
- Там же: в списке литературы нет Brunetti и др. (2008), Gardner–Gritzmann–Prangenberg, Del Lungo и вообще
  дискретной томографии; о Cadoli, Schaerf (2006) сказано, что те рассматривали достройку ферзей, но её
  сложность распознавания и подсчёта не исследовали. **[полный текст]** —
  [eprints.whiterose.ac.uk](https://eprints.whiterose.ac.uk/141513/1/n_queens_jair.pdf)
- Martin, «On the Complexity of a Derivative Chess Problem» (arXiv cs/0701049, 2007): QUEENS — доска k×k′ с
  чёрными клетками-стенами, m ферзей на белых клетках, удар обрывается стеной; NP-полна (сведение от Planar
  3-SAT); варианты — ферзи с дальностью 2 и короли; ладей и одного направления диагоналей нет.
  **[полный текст]** — [arXiv cs/0701049](https://arxiv.org/pdf/cs/0701049)
- Bell, Stevens, «A survey of known results and research areas for n-queens», Discrete Math. 309 (2009) 1–31:
  о сложности — NP-трудность совместной системы различных представителей для трёх семейств и упоминание
  Cadoli–Schaerf; из ослабленных вариантов — результат Eickenscheidt (n ферзей, ходящих только по разностным
  диагоналям, помещаются на цилиндрической доске ровно при нечётном n), Bennett–Potts (массивы с нулевой
  суммой), «более слабые варианты» Colbourn–Sagols и Taylor; сложность достройки для таких фигур не
  обсуждается. **[полный текст, частично: первые 300 тыс. знаков из 433 тыс.]** —
  [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0012365X07010394)
- Популярный разбор на Habr (2017) пересказывает результат Gent и др.; одной диагонали и вопроса об источнике
  трудности там нет. **[полный текст]** — [habr.com](https://habr.com/en/articles/343738)

### Inferences

- **T3-E — частный случай-перефразировка Theorem 1 (m = 3).** Экземпляр 0-1-CONSISTENCY с направлениями (1,0),
  (0,1), (1,1): пусть R, C, D′ — строки, столбцы и диагонали со значением 1. Если |R| ≠ |C| или |R| ≠ |D′|,
  ответ «нет». Иначе решения — это ровно допустимые наборы из |R| полуферзей, по одному в каждой строке R и
  столбце C, не стоящие на диагоналях вне D′: фигур |R|, диагонали у них попарно разные и лежат в D′, значит,
  занята каждая диагональ D′. Это экземпляр задачи E с D = дополнение D′. Число n входит в размер входа, потому
  что значение задано для каждой прямой. Следовательно, NP-трудность T3-E вытекает из работы 2008 года.
- **То же через N3DM с различными числами.** x + y + z = t равносильно (t − y) − x = z: строки — числа из A,
  столбцы — числа t − b, разрешённые диагонали — числа из C. Сильная NP-трудность даёт доску полиномиального
  размера (сторона t + 1). Значит, T3-E следует и из Hulett–Will–Woeginger (2008), а подсчётная версия — из
  Theorem 3.3 MIT Hardness Group (2024).
- **T2 и T3-C буквально не найдены.** У Brunetti и др. Corollary 3 — «достройка ладей с предписанным числом
  фигур на каждой диагонали», а в достройке полуферзей ограничение другое: не больше одной фигуры на диагонали
  и ни одной предписанной диагонали. Чтобы перейти от T3-E к T2 и T3-C, нужно заполнить остальную доску
  вынужденными фигурами и поставить «исключающие» фигуры на диагонали из D — наша лемма 5 и построение в
  теореме 3. Для ферзей тот же приём есть у Gent и др. (Definition 16, Theorems 19 и 13).
- **Наше доказательство — другое доказательство известного факта.** Опубликованные доказательства идут от
  трёхмерных двоичных таблиц (Irving–Jerrum) и от задач типа 3-PARTITION; наше — от SAT через паросочетание с
  конфликтными парами и множество Сидона. Его можно заявлять как элементарное самостоятельное доказательство,
  но в части T3-E не как новую теорему.
- **Две литературы не связаны между собой.** Gent и др. не ссылаются на томографию; работы о томографии и
  X-лучах не ссылаются на Gent и др. Связки «достройка ферзей ↔ томография с двоичными данными» в явном виде мы
  не нашли; её можно указать в статье как наблюдение.
- **Как стоит переписать введение статьи.** Вместо «мы не нашли этого результата» — «граница известна в
  дискретной томографии (1999, 2008); мы переносим её на шахматные формулировки с полной доской (запрещённые
  клетки, достройка) и даём элементарное доказательство».

### Gaps

- Первоисточник Hulett–Will–Woeginger (2008) не открыт (журнал закрыт, zbMATH вернул ошибку, ResearchGate и
  bohrium защищены от автоматического чтения). Номер «Corollary 8» известен только по Википедии; сам факт
  подтверждён ещё и статьёй MIT Hardness Group.
- Тело статьи Brunetti и др. на ScienceDirect — встроенный PDF; формулировки получены через инструмент чтения
  (три прохода, согласованные между собой и с пересказами у Li–Liu–Yao, Bebeacua и др., Nordh). Перед ссылкой в
  статье формулировки Theorem 1, Theorem 2, Corollary 3 стоит прочитать в PDF глазами.
- Полный список цитирований Gent и др. в Google Scholar не получен (нет доступа); использован OpenAlex (66 работ
  при счётчике 72). Semantic Scholar API отклонён сетевыми настройками среды.
- «Не найдено» не доказывает отсутствия: поиск шёл по открытым текстам и поисковой выдаче; диссертации и
  закрытые журналы могли не попасть.

#### Все поисковые запросы (73) и источники

Источники: общий веб-поиск (обычный и расширенный режим); OpenAlex (список работ, цитирующих W2752707359); OEIS
(A099152, A006717); arXiv и ar5iv; ScienceDirect (открытый архив); PubMed Central; MaRDI/zbMATH (карточки);
Википедия; репозитории White Rose, CWI, NTU, TUM, ANU, UCC, Monash; erikdemaine.org; J-STAGE; Electronic
Journal of Combinatorics; Habr. Недоступны: Semantic Scholar API, страница рецензии zbMATH, ResearchGate,
bohrium, mediaTUM, HAL (страница Rusu), скан статьи Yu–Hoogeveen–Lenstra в CWI (без текстового слоя).

1. `"semi-queens" NP-complete completion`
2. `Gent Jefferson Nightingale "Complexity of n-Queens Completion" excluded diagonals problem`
3. `"semiqueens" OR "semi-queens" toroidal transversal cyclic Latin square complexity`
4. `"numerical matching with target sums" distinct integers strongly NP-complete permutation sums`
5. `RN3DM "restricted numerical 3-dimensional matching" Yu Hoogeveen Lenstra two permutations sum strongly NP-hard`
6. `cstheory "sum of two permutations" NP-complete "permutation sums" given integers`
7. `Hulett Will Woeginger "3-partition" "distinct" strongly NP-hard "numerical 3-dimensional matching" distinct integers`
8. `Hulett Will Woeginger "Multigraph realizations of degree sequences: Maximization is easy, minimization is hard" pdf`
9. `Yu Hoogeveen Lenstra "Minimizing makespan in a two-machine flow shop with delays and unit-time operations is NP-hard" pdf RN3DM`
10. `stackexchange "permutations" π(i)+σ(i)=a_i NP-complete "2-machine flow shop" OR "RN3DM" "permutation sums"`
11. `"numerical 3-dimensional matching" "distinct" integers "strongly NP" Hulett Will Woeginger Corollary sets disjoint`
12. `"RN3DM" distinct integers u_j permutations "λ" "μ" strongly NP-complete "all distinct" OR "pairwise distinct" restricted numerical 3-dimensional matching`
13. `Brunetti Del Lungo Gritzmann de Vries "On the reconstruction of binary and permutation matrices under (binary) tomographic constraints"`
14. `permutation matrix reconstruction diagonal sums NP-complete discrete tomography "queens" binary X-rays three directions`
15. `"binary and permutation matrices" "tomographic constraints" Brunetti Gritzmann core.ac.uk OR sciencedirect "queens" NP-hard "S3" OR "three directions" permutation`
16. `"RNMTS" OR "restricted numerical matching with target sums" strictly increasing distinct targets NP-hard open permutation matrices diagonal`
17. `Nordh "A note on X-rays of permutations and a problem of Brualdi and Fritscher"`
18. `Brualdi Fritscher "Hankel and Toeplitz X-rays of permutations" binary X-ray non-attacking queens`
19. `Nordh "Perfect Skolem sets" conjecture necessary conditions sufficient permutation displacements`
20. `Nordh "A note on the hardness of Skolem-type sequences" Discrete Applied Mathematics 2010 NP-complete X-rays permutations`
21. `deciding whether a Latin square has a transversal NP-complete Colbourn orthogonal mate complexity`
22. `"partial transversal" completion Cayley table cyclic group "NP-complete" OR complexity "orthomorphism" extend partial`
23. `LinkedIn "Queens" puzzle NP-complete proof arXiv`
24. `toroidal OR modular n-queens completion NP-complete complexity "modular queens"`
25. `Hsiang Hsu Shieh "On the hardness of counting problems of complete mappings" #P-complete toroidal n-queen "beyond the #P-class"`
26. `"rainbow perfect matching" NP-complete bipartite graph edge-colored complexity "rainbow matching" properly colored complete bipartite hardness`
27. `Del Lungo "Reconstructing permutation matrices from diagonal sums" Theoretical Computer Science 2002 cylinder queens`
28. `"semi-queens" OR "semiqueens" OR "semi-queen" NP-hard OR NP-complete OR complexity site:stackexchange.com OR site:mathoverflow.net`
29. `"n-queens" completion NP-complete "rooks" "one diagonal" OR "single diagonal" OR "only one diagonal direction" variant complexity`
30. `Kunt "n-queens problem in higher dimensions" completion NP-complete partial solution higher-dimensional`
31. `OEIS "semi-queens" OR "semiqueens" non-attacking n X n board permutations "distinct differences" p(i)-i all distinct sequence`
32. `Brualdi Fritscher 2014 "X-rays of permutations" Hankel Toeplitz "Skolem" binary "non-attacking" abstract`
33. `Woeginger "3-PARTITION" "pairwise distinct" strongly NP-hard "Multigraph realizations" Corollary numerical matching distinct research.tue.nl`
34. `"A note on the hardness of Skolem-type sequences" Nordh abstract "multi Skolem" strongly NP-complete "coupled task"`
35. `"Queens" LinkedIn game NP-complete OR NP-hard paper 2025 "Star Battle" NP-complete proof regions`
36. `"Multigraph realizations of degree sequences" Woeginger "distinct" "3-PARTITION" abstract sciencedirect strongly NP-hard "pairwise distinct"`
37. `cstheory.stackexchange permutation "distinct differences" OR "p(i)-i distinct" NP-complete rooks "no two on the same diagonal" forbidden positions`
38. `Bell Stevens "A survey of known results and research areas for n-queens" semi-queens complexity completion NP pdf`
39. `"ETH Lower Bounds for n-Queens" "Time Waits for Nobody"`
40. `"Light Up Variants are NP-Complete" IEICE 2025 queen rook bishop variants`
41. `"A Quantum N-Queens Solver" Torggler "excluded diagonals" variant NP-complete "N-queens completion" definition`
42. `"Leprechauns on the chessboard" Escamocher O'Sullivan complexity completion pieces`
43. `mathoverflow OR cstheory "transversal" "cyclic Latin square" OR "Cayley table" forbidden cells OR "avoiding" NP-complete decide existence orthomorphism "prescribed" complexity`
44. `"Costas array" completion OR extension "NP-complete" OR "NP-hard" partial Costas array decide complexity`
45. `Montgomery survey "Transversals in Latin squares" 2024 arXiv 2406.19873 Ryser Brualdi Stein algorithmic complexity NP`
46. `Pokrovskiy "Rainbow subgraphs and their applications" survey complexity NP-hard rainbow matching Cayley sum colouring`
47. `site:cstheory.stackexchange.com n-queens completion NP-complete rooks diagonal variant OR "one diagonal" OR "only one direction"`
48. `site:mathoverflow.net "semiqueens" OR "semi-queens" OR "toroidal semiqueens" complexity OR completion OR NP`
49. `site:math.stackexchange.com rooks "distinct differences" OR "no two on the same diagonal" "one direction" permutation NP-complete OR complexity queens "one diagonal"`
50. `"A note on the hardness of Skolem-type sequences" sciencedirect Nordh 2010`
51. `Gardner Gritzmann Prangenberg "On the computational complexity of reconstructing lattice sets from their X-rays" three directions NP-complete CONSISTENCY`
52. `"Queens" LinkedIn puzzle "NP-complete" colored regions one queen per row column region proof 2024 OR 2025 OR 2026`
53. `"Star Battle" puzzle NP-complete proof paper complexity "Two Not Touch"`
54. `задача о ферзях достройка NP-полна "одна диагональ" OR "полуферзи" OR "ладьи с диагональю" сложность`
55. `bipartite perfect matching "distinct differences" OR "distinct edge lengths" OR "distinct sums" labels NP-complete "numerical matching" rainbow difference coloring`
56. `"amazons" OR "superqueens" completion problem NP-complete n-amazons blocked squares complexity chess piece "completion" variants knights rooks bishops NP-complete`
57. `Irving Jerrum "Three-dimensional statistical data security problems" NP-complete binary three-dimensional contingency tables 0-1 line sums Latin square`
58. `Brualdi Fritscher "Hankel and Toeplitz X-rays of permutations" Linear Algebra and its Applications 449 abstract binary Skolem`
59. `Mikhailovskii "New explicit solution to the N-Queens Problem and its relation to the Millennium Problem" completion variants`
60. `"n-queens" "discrete tomography" OR "X-rays" permutation matrices diagonal sums "completion" NP-complete Gent Brunetti connection`
61. `Zaker "Maximum transversal in partial Latin squares and rainbow matchings" NP-complete abstract`
62. `Cavenagh Wanless "On the number of transversals in Cayley tables of cyclic groups" "i+j" matrix transversals non-cyclic abstract`
63. `"half-queens" OR "one-way queens" OR "queens with one diagonal" OR "rooks and one diagonal" non-attacking NP-complete OR complexity OR completion`
64. `"Latin array" OR "partial Latin square" transversal "NP-complete" "forbidden" OR "prescribed" cells transversal existence complexity rainbow perfect matching properly colored bipartite`
65. `"A survey of known results and research areas for n-queens" sciencedirect.com/science/article/pii Discrete Mathematics 309 2009`
66. `"orthomorphism" OR "complete mapping" "NP-complete" decide existence extension partial "cyclic group" OR "Z_n" restricted positions permutation "x -> f(x) - x"`
67. `"#P-complete" counting "semi-queens" OR "transversals" "cyclic Latin square" restricted cells OR completion OR "partial transversal" counting complexity`
68. `"permutation matrix" completion "diagonal sums" binary "at most one" per diagonal partial permutation NP-complete tomography "prescribed" queens one diagonal direction`
69. `non-attacking rooks "forbidden squares" additional constraint "no two on the same diagonal" NP-complete rook placement diagonal constraint complexity board restricted`
70. `Cadoli Schaerf "Partial solutions with unique completion" n-queens complexity completing partial solutions`
71. `"Improved asymptotic upper bound on the n-queens completion threshold" arXiv 2606.24400 abstract`
72. `Rusu "Maximum weight edge-constrained matchings" Discrete Applied Mathematics 156 2008 662-672 abstract`
73. `"edge-constrained matching" OR "coloured matchings in bipartite graphs" cited rainbow perfect matching colours "differences" OR "sums" of vertex labels NP-complete "Rusu" OR "Cameron" bipartite`

Запросы 28, 37, 43, 47–49 нацелены на StackExchange и MathOverflow: ни одного вопроса или ответа о сложности
полуферзей, «ладей с различными разностями» или трансверсалей циклического квадрата с запретами выдача не
содержала. Запрос 44 (массивы Костаса) и запрос 66 (ортоморфизмы) сложностных результатов не дали.

## 2. Работы, цитирующие Gent–Jefferson–Nightingale (2017): слабые фигуры, одно направление диагоналей, источник трудности

### Takeaway

В 66 цитирующих работах из OpenAlex нет ни результата о фигуре слабее ферзя с одной диагональю, ни разбора
того, какое ограничение (строки, столбцы, диагонали) создаёт трудность; ближайшее — замечание MIT Hardness Group
(2025), что вопрос о трудности достройки ферзей на торе открыт. У самих Gent и др. в промежуточной задаче
исключаются только разностные диагонали, но фигура остаётся ферзём и бьёт по обоим направлениям.

### Cited Findings

- OpenAlex: у статьи Gent и др. (W2752707359) счётчик цитирований 72, список содержит 66 работ за 2018–2026
  годы. **[полный текст выдачи]** —
  [OpenAlex](https://api.openalex.org/works?filter=cites:W2752707359&per-page=200&select=title,publication_year,doi,primary_location)
- Gent и др. (2017), цепочка сведений: Problem 5 — набор экземпляров Problem 4 с пустым D+ (исключаются только
  разностные диагонали), связанных условием «никакая суммарная диагональ не общая для ферзей из разных
  экземпляров»; Problem 4 → Problem 3 — Theorem 19 (Definition 16: по одному заранее поставленному ферзю на
  каждую исключённую диагональ); Problem 3 → достройка — Theorem 13. **[полный текст]** —
  [eprints.whiterose.ac.uk](https://eprints.whiterose.ac.uk/141513/1/n_queens_jair.pdf)
- Glock, Munhá Correia, Sudakov, «The n-queens completion problem», Res. Math. Sci. 9 (2022): n/60 ≤ qc(n) ≤ n/4;
  о сложности — только ссылка на Gent и др.; тороидальная конструкция используется в Proposition 4.2;
  полуферзей, ладей и «одной диагонали» нет; открытые вопросы — асимптотика порога, дробная достройка, число
  достроек, вложение в большую доску. **[полный текст, частично: знаки 0–100 тыс. и 150–225 тыс. из 225 тыс.]** —
  [PMC9259550](https://pmc.ncbi.nlm.nih.gov/articles/PMC9259550/)
- MIT Hardness Group (Brunner, Demaine, Gomez, Hecher, Zhang), «ETH Lower Bounds for n-Queens: Time Waits for
  Nobody» (2025): достройка на доске n×n требует 2^{Ω(√n)} при ETH, с «дырами» — 2^{Ω(n)}; алгоритм O*(8^n);
  обобщение — доски-«многообразия» (решётка, тор); в открытых вопросах — остаётся ли задача трудной на торе
  n×n. Ладьи, полуферзи и вариант с одним направлением диагоналей в статье не упоминаются вовсе; гаджеты
  передают сигнал по диагоналям ферзя, и замечаний о том, какие линии удара нужны для трудности, нет; томографии
  и латинских квадратов тоже нет. **[полный текст]** —
  [erikdemaine.org](https://erikdemaine.org/papers/Queens_IWOCA2025/paper.pdf)
- Torggler и др., «A Quantum N-Queens Solver», Quantum 3 (2019): решается «excluded diagonals N-queens
  completion» с множествами D+ и D− обоих направлений и закреплёнными ферзями; NP-полнота — по ссылке на Gent и
  др.; одного направления и слабых фигур нет. **[полный текст]** — [arXiv 1803.00735](https://arxiv.org/pdf/1803.00735)
- Kunt, «The n-Queens Problem in Higher Dimensions» (arXiv 2406.06260, 2024): обзор и целочисленные модели для
  (n, d)-ферзей; ладьи упомянуты как матрицы перестановок и латинские квадраты; модульная доска — по Pólya и
  Nudelman; в прочитанной части о сложности достройки для слабых фигур ничего. **[полный текст, частично:
  первые 100 тыс. знаков из 1,1 млн]** — [arXiv 2406.06260](https://arxiv.org/html/2406.06260v1)
- Mikhailovskii, «New explicit solution to the N-Queens Problem and its relation to the Millennium Problem»
  (arXiv 1805.07329, 2018): явное построение расстановок и гипотеза, из которой следовала бы полиномиальная
  достройка; вариантов с одной диагональю, ладей, тора нет. **[полный текст, частично: первые 100 тыс. знаков
  из 285 тыс.]** — [ar5iv 1805.07329](https://ar5iv.labs.arxiv.org/html/1805.07329)
- Langlois-Rémillard, Müßig, «Maximum independent queen set on polyominoes is NP-complete» (arXiv 2607.24668,
  июль 2026): INDQUEENS на полимино NP-полна, сведение сохраняет число решений; подсчёт независимых множеств
  ладей на полимино #P-полон, хотя поиск полиномиален; промежуточных фигур нет. **[аннотация]** —
  [arXiv 2607.24668](https://arxiv.org/abs/2607.24668)
- Langlois-Rémillard, Müßig, Roldán, «Complexity of chess domination problems», Res. Math. Sci. (2025): только
  ладьи и ферзи на полимино и поликубах. **[аннотация]** — [arXiv 2211.05651](https://arxiv.org/abs/2211.05651)
- Escamocher, O'Sullivan, «Leprechauns on the chessboard», Discrete Math. (2021): фигуры сильнее ферзя (лепрекон
  дальности k; дальность 2 — амазонка, она же суперферзь); фигур слабее ферзя нет; о сложности — только ссылка
  на Gent и др. **[полный текст]** —
  [cora.ucc.ie](https://cora.ucc.ie/server/api/core/bitstreams/b4880912-31b3-4353-b5ed-e681edba84b1/content)
- Uejima, Masuda, Yamamoto, «Light Up variants are NP-complete», IEICE Trans. Inf. Syst. (2025): вариант
  головоломки Light Up со светом по восьми направлениям, как у ферзя; NP-полнота от Circuit-SAT; вариантов
  «строка, столбец и одна диагональ» нет. **[аннотация]** —
  [J-STAGE](https://www.jstage.jst.go.jp/article/transinf/advpub/0/advpub_2025FCP0003/_article/-char/ja)
- Halberstam, Lee, Schildkraut, «Modular n-queens in higher dimensions» (arXiv 2611.14754, ноябрь 2026):
  критерий существования расстановок на модульной доске (Z/nZ)^d; о сложности ничего. **[аннотация]** —
  [arXiv 2611.14754](https://arxiv.org/abs/2611.14754)
- Mata Ali, Mencia, «A QUBO Formulation for the Generalized LinkedIn Queens and Takuzu/Tango Game» (arXiv
  2410.06429): QUBO-модели для игры LinkedIn Queens; в аннотации нет ни доказательства NP-полноты, ни ссылки
  на него. **[аннотация]** — [arXiv 2410.06429](https://arxiv.org/abs/2410.06429)

### Inferences

- По названиям остальные работы из списка OpenAlex к вопросу не относятся: решатели и бенчмарки (MILP, CP,
  QUBO, квантовый отжиг, Rydberg-платформы, фотонная оптимизация, GPGPU, островные модели, Las Vegas, LLM и
  нейросимвольные методы), подсчёт и структура решений («Counting N Queens», «Hidden Structure…», «Chasing
  First Queens…», «Finding First and Most-Beautiful Queens…»), графы ферзей (спектр, доминирование, «Art
  Gallery Problem with Rook and Queen Vision», порог независимости для амазонок), «Toroidal Hertzsprung's
  Problem», «Queens, Attack!», учебные и прикладные тексты, две работы с заявлениями о P и NP. Их тексты не
  открывались.
- У Gent и др. «одно направление исключённых диагоналей» уже присутствует как техническая деталь (Problem 5),
  но связь между гаджетами идёт через второе направление. Поэтому результат для полуферзей не получается из их
  цепочки простым вычёркиванием второго направления; T3 этой работой не покрыт.
- NP-полнота LinkedIn Queens и Star Battle в поиске не всплыла (запросы 23, 35, 52, 53); в этих играх вместо
  диагоналей — запрет соседства и цветные области, так что к полуферзям они не относятся.

### Gaps

- Проверка цитирующих работ опирается на OpenAlex (66 записей); у Google Scholar список длиннее, но он
  недоступен.
- У Kunt (2024), Mikhailovskii (2018), Glock и др. (2022) прочитана только часть текста; утверждение «о слабых
  фигурах ничего нет» для них относится к прочитанной части.
- Работа «Improved asymptotic upper bound on the n-queens completion threshold» (arXiv 2606.24400) найдена, но не
  открывалась; по названию она о пороге достройки ферзей.

## 3. Эквивалентные формулировки: трансверсали и ортоморфизмы, перестановки с различными разностями, массивы Костаса, радужные паросочетания

### Takeaway

Сложностные результаты есть ровно под теми именами, которых не было в нашем списке эквивалентов: дискретная
томография с тремя направлениями, X-лучи перестановок, множества Сколема, N3DM и NMTS с различными числами. В
литературе о латинских квадратах, ортоморфизмах и радужных паросочетаниях для «разностной» раскраски
сложностных результатов не найдено; там есть только комбинаторные теоремы о достройке коротких частичных
трансверсалей.

### Cited Findings

**Формулировка (б): перестановки с предписанными или различными разностями и суммами.**

- Ikenmeyer, Mulmuley, Walter, «On vanishing of Kronecker coefficients», §5.1, цепочка 3D MATCHING → … → RN3DM →
  RNMTS → PERMUTATION. RN3DM (Yu, 1996): даны u_1,…,u_n и e, есть ли перестановки λ, μ с j + λ(j) + u_μ(j) = e.
  RNMTS (Brunetti и др.): даны 2 ≤ y_1 ≤ … ≤ y_n ≤ 2n с суммой n(n+1), есть ли перестановки σ, π с
  σ(k) + π(k) = y_k. PERMUTATION: суммы матрицы перестановки по диагоналям i + j = l равны заданным z_l.
  Повторы целей допускаются. **[полный текст]** — [arXiv 1507.02955](https://arxiv.org/pdf/1507.02955)
- Yu, Hoogeveen, Lenstra, «Minimizing makespan in a two-machine flow shop with delays and unit-time operations is
  NP-hard», J. Sched. 7 (2004) 333–348: задача сильно NP-трудна уже при единичных операциях; среди следствий —
  сильная NP-трудность сильно ограниченной версии Numerical 3-Dimensional Matching. **[аннотация]** —
  [UU portal](https://research-portal.uu.nl/en/publications/minimizing-makespan-in-a-two-machine-flow-shop-with-delays-and-un/)
- Википедия: в этой ограниченной версии два из трёх множеств состоят из чисел от 1 до k. **[вторичный
  источник]** — [Wikipedia](https://en.wikipedia.org/wiki/Numerical_3-dimensional_matching)
- Nordh, «Perfect Skolem sets», Discrete Math. 308 (2008) 1653–1664: Theorem 15 — набор смещений реализуется
  перестановкой из S_n тогда и только тогда, когда {a_i + n} — совершенное экстремальное мульти-множество
  Сколема; из Brunetti и др. следует NP-полнота распознавания таких мульти-множеств; работа Bebeacua и др.
  изучает эквивалентную задачу. **[полный текст]** — [arXiv math/0506155](https://arxiv.org/pdf/math/0506155)
- Nordh, «A note on X-rays of permutations and a problem of Brualdi and Fritscher» (arXiv 1707.03928, 2017),
  Proposition 4: экстремальные множества Сколема размера n взаимно однозначно соответствуют двоичным
  диагональным X-лучам матриц перестановок n×n; для недвоичных векторов распознавание NP-полно, существование
  мульти-множеств Сколема NP-полно (ссылка на Nordh 2010). **[полный текст]** —
  [arXiv 1707.03928](https://arxiv.org/pdf/1707.03928)
- Nordh, «NP-completeness of generalized multi-Skolem sequences», Discrete Appl. Math. (2007): вопрос
  существования обобщённых мульти-последовательностей Сколема NP-полон. **[аннотация]** —
  [sciweavers](https://www.sciweavers.org/node/264994)
- Nordh, «A note on the hardness of Skolem-type sequences», Discrete Appl. Math. 158 (2010) 964–966: в карточке
  только выходные данные и ключевые слова (NP-completeness, Skolem sequence, coupled task scheduling).
  **[аннотация]** — [MaRDI](https://portal.mardi4nfdi.de/wiki/Publication:972331)

**Формулировка (в): трансверсали циклического латинского квадрата, ортоморфизмы, полные отображения.**

- Wanless, «Transversals in Latin squares: a survey» (2011): утверждений о NP-полноте задач о трансверсалях в
  обзоре нет; §6.3 — semiqueens (вариант Vardi) и связь тороидальных ферзей с трансверсалями циклического
  квадрата; §7, сноска 17 — выводы Hsiang–Hsu–Shieh о сложности подсчёта зависят от того, подаётся на вход n
  или таблица Кэли; §5 — достройка коротких частичных трансверсалей в Z_n (Grüttmüller; Stones–Wanless) как
  комбинаторный вопрос. **[полный текст]** —
  [users.monash.edu.au](https://users.monash.edu.au/~iwanless/papers/transurveyBCC.pdf)
- Kuhl, McGinn, Schroeder, «Completing partial transversals of Cayley tables of Abelian groups», Electron. J.
  Combin. 28(3) (2021) #P3.60: для абелевой группы нечётного порядка n и k ∈ {2, 3} любая частичная трансверсаль
  длины k достраивается тогда и только тогда, когда n > 3k − 1 или n ∈ {k, k+1}; гипотеза Grüttmüller для
  общего k открыта; о вычислительной сложности ни слова. **[полный текст]** —
  [combinatorics.org](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i3p60/pdf/)
- Cavenagh, Wanless, «On the number of transversals in Cayley tables of cyclic groups», Discrete Appl. Math.
  158 (2010) 136–146: экспоненциальная нижняя оценка числа трансверсалей таблицы сложения по модулю n при
  нечётном n; то же число считает ортоморфизмы и расстановки полуферзей на торе; сложность не обсуждается.
  **[аннотация]** —
  [ANU](https://researchportalplus.anu.edu.au/en/publications/on-the-number-of-transversals-in-cayley-tables-of-cyclic-groups/)
- Montgomery, «Transversals in Latin squares» (обзор, 2024): в прочитанной части нет ни одного утверждения о
  вычислительной сложности; ферзи не упомянуты. **[полный текст, частично: первые 100 тыс. знаков из 311 тыс.]** —
  [ar5iv 2406.19873](https://ar5iv.labs.arxiv.org/html/2406.19873)
- Eberhard, Manners, Mrazović, «Additive triples of bijections, or the toroidal semiqueens problem»: асимптотика
  числа аддитивных троек биекций (ортоморфизмы Z/nZ, полуферзи на торе, трансверсали циклического квадрата); о
  сложности ничего. **[аннотация]** — [arXiv 1510.05987](https://arxiv.org/abs/1510.05987)
- Bowtell, Keevash, «The n-queens problem» (arXiv 2109.08083): число тороидальных расстановок ферзей; в
  аннотации нет ни полуферзей, ни сложности. **[аннотация]** — [arXiv 2109.08083](https://arxiv.org/abs/2109.08083)

**Формулировка (а): радужное совершенное паросочетание.**

- Cameron, «Coloured matchings in bipartite graphs», Discrete Math. 169 (1997) 205–209: Theorem 3 — в двудольном
  графе, где каждый цвет встречается не более чем на двух рёбрах, существование совершенного паросочетания с
  попарно разными цветами NP-полно (со ссылкой на Itai–Rodeh, Itai и др., Valiant); Theorem 4 — то же для
  полного двудольного графа без ограничения на размер цветовых классов; для полного графа K_{n,n} с цветами не
  более чем на двух рёбрах такое паросочетание есть всегда (теорема Stein) и находится за O(n²).
  **[полный текст]** — [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0012365X9600115X)
- Le, Pfender, «Complexity results for rainbow matchings», Theoret. Comput. Sci. (2014): результаты только о
  наибольшем радужном паросочетании (APX-полнота на правильно раскрашенных путях, деревьях, 2-регулярных
  графах; полиномиальные случаи); из прежних сложностных результатов назван только Itai–Rodeh–Tanimoto, где
  раскраска не правильная; задача названа multiple choice matching [GT55] у Garey–Johnson; арифметически
  заданных раскрасок нет. **[полный текст]** — [arXiv 1312.7253](https://arxiv.org/pdf/1312.7253)
- Rusu, «Maximum weight edge-constrained matchings», Discrete Appl. Math. 156 (2008) 662–672: доступна только
  карточка — ключевые слова «3-degree bipartite graph», «maximum weight matching», «NP-completeness»; в списке
  цитируемого есть работа Stein о трансверсалях латинских квадратов; о раскрасках, заданных разностями или
  суммами меток, карточка ничего не говорит. **[аннотация]** —
  [MaRDI](https://portal.mardi4nfdi.de/wiki/Publication:2476253)
- Saito, Wu, Matsumoto, «Rainbow Perfect and Near-Perfect Matchings in Complete Graphs with Edges Colored by
  Circular Distance» (arXiv 2012.06083, 2020): единственная найденная работа о радужных паросочетаниях с
  «разностной» раскраской (цвет ребра — круговое расстояние между номерами вершин полного графа); радужное
  совершенное паросочетание есть ровно при n ≡ 0 или 2 (mod 8); о сложности, двудольных графах и ферзях в
  аннотации ничего. **[аннотация]** — [arXiv 2012.06083](https://arxiv.org/abs/2012.06083)
- Википедия «Rainbow matching»: единственное сложностное утверждение — наибольшее радужное паросочетание
  NP-трудно уже в рёберно раскрашенных двудольных графах (по Garey–Johnson); раскрасок, заданных разностями
  или суммами меток, и сложности существования трансверсалей там нет. **[вторичный источник]** —
  [Wikipedia](https://en.wikipedia.org/wiki/Rainbow_matching)
- Zaker, «Maximum transversal in partial Latin squares and rainbow matchings», Discrete Appl. Math. (2007):
  Theorem 2 — NP-полно выяснить, есть ли в дуплексе (частичный латинский квадрат, где каждая строка, столбец и
  символ встречаются ровно дважды) трансверсаль размера k; Theorem 4 — то же в терминах радужных
  паросочетаний. **[аннотация (рецензия)]** — [MaRDI](https://portal.mardi4nfdi.de/wiki/Publication:869577)

### Inferences

- В статье список эквивалентных формулировок стоит дополнить: (г) двоичные X-лучи перестановок и 0-1-томография
  с тремя направлениями; (д) экстремальные множества Сколема; (е) N3DM и NMTS (задачи [SP16], [SP17] у
  Garey–Johnson) с попарно различными числами; (ж) трансверсали матрицы с элементами i + j без приведения по
  модулю.
- T2 — частный случай «радужного совершенного паросочетания в правильно раскрашенном двудольном графе»: клетки
  одной диагонали c − r образуют паросочетание. Общая задача NP-полна давно (Itai–Rodeh–Tanimoto, Cameron,
  Zaker), но её трудность не переносится на частную раскраску автоматически; перенос дают именно томография и
  N3DM.
- Наша лемма 1 (паросочетание с конфликтными парами) после нормальной формы леммы 2 совпадает с Theorem 3 у
  Cameron (каждый цвет на двух рёбрах); на неё можно сослаться вместе с Itai–Rodeh–Tanimoto.
- Комбинаторный аналог результата Glock и др. для полуферзей на торе — гипотеза Grüttmüller (длина k
  достраивается при n > 3k − 1); её стоит упомянуть рядом с открытым вопросом 3 статьи.

### Gaps

- Сложность «расширения частичного ортоморфизма», «трансверсали циклического квадрата по разрешённым клеткам»
  и «достройки массива Костаса» в литературе не найдена (запросы 22, 43, 44, 64, 66).
- Обзор Pokrovskiy о радужных подграфах встретился только как ссылка в других работах и не прочитан; обзор
  Montgomery прочитан на треть.
- Текст Rusu (2008) не открыт: страница HAL закрыта защитой от автоматического чтения. По названию и ключевым
  словам это паросочетания с ограничениями на пары рёбер в двудольных графах степени 3, то есть общий, а не
  арифметический случай. Работы, цитирующие Rusu и Cameron, отдельно не перебирались; среди найденных поиском
  ни одна не рассматривает двудольный граф с цветом «разность меток концов» с точки зрения сложности.
- Текст Nordh (2010) не открыт; какие именно задачи там доказаны NP-полными, известно только по ссылке на него
  в заметке Nordh (2017).
- Brualdi, Fritscher, «Hankel and Toeplitz X-rays of permutations», Linear Algebra Appl. 449 (2014) 350–380,
  известна только по ссылкам у Nordh (2017) и Li–Liu–Yao (2026); сам текст не открыт.

## 4. Известна ли сложность задачи «исключённые диагонали одного направления» на ВСЕЙ доске? А тороидальных ферзей и тороидальных полуферзей с достройкой?

### Takeaway

Для всей доски известно: версия с кратностями (задано, сколько ладей стоит на каждой диагонали) NP-полна;
версия «заданы ровно n диагоналей, на каждой по одной фигуре» — открытая задача (Brunetti и др. 2008; Nordh
2017, Problem 14), и есть гипотеза 2005 года, проверенная до n = 20, из которой следует полиномиальность.
Наш ОВ1 в общем виде в литературе не найден, но из той же гипотезы следует, что и он полиномиален. Сложность
достройки на торе не найдена ни для ферзей (у MIT Hardness Group это открытый вопрос), ни для полуферзей.

### Cited Findings

**Вся доска, одно направление.**

- Brunetti и др. (2008): неизвестно, остаётся ли RNMTS NP-трудной на экземплярах со строго возрастающими целями
  γ_1 < γ_2 < … < γ_n (получено вторым проходом инструмента). **[полный текст]** —
  [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0304397508004131)
- Nordh (2017), Problem 14: полиномиальный алгоритм распознавания двоичных диагональных (Toeplitz) X-лучей
  перестановок оставлен открытым вопросом; из Conjecture 3 он получается сразу. Для дважды стохастических
  матриц вопрос решается линейным программированием. **[полный текст]** —
  [arXiv 1707.03928](https://arxiv.org/pdf/1707.03928)
- Там же, Conjecture 3 (из Bebeacua и др.) в эквивалентной форме: (a_1 < … < a_n), 0 < a_i < 2n, — номера занятых
  диагоналей перестановки с двоичным X-лучом тогда и только тогда, когда a_1 + … + a_k ≥ k² при всех k и
  равенство при k = n. Conjecture 2 (Nordh 2008) — то же для экстремальных множеств Сколема. Conjecture 17:
  двоичный X-луч дважды стохастической матрицы реализуется матрицей перестановки. Conjectures 15 и 17 вместе
  влекут Conjectures 3 и 2. **[полный текст]** — [arXiv 1707.03928](https://arxiv.org/pdf/1707.03928)
- Nordh (2008): общая гипотеза о совершенных множествах Сколема (Conjecture 8) проверена перебором для всех
  множеств мощности не больше 20; экстремальный случай — Conjecture 10, эквивалентная Conjecture 4.2 у Bebeacua
  и др.; для мультимножеств условия недостаточны (пример {4,4,4,8,8,8}), и из Brunetti и др. следует, что
  простых необходимых и достаточных условий там нет, если P ≠ NP. **[полный текст]** —
  [arXiv math/0506155](https://arxiv.org/pdf/math/0506155)
- Bebeacua и др. (2005): число двоичных X-лучей не больше числа последовательностей очков турниров (A000571);
  гипотеза — эти числа равны (биекция с целыми точками многогранника x_1 + … + x_i ≥ i², x_1 + … + x_n = n²,
  x_{i+1} − x_i ≥ 1); без условия двоичности утверждение неверно. В arXiv-версии это Conjecture 5, по ссылкам
  Nordh и Li–Liu–Yao — Conjecture 4.2. **[полный текст]** — [arXiv math/0506334](https://arxiv.org/pdf/math/0506334)
- Li, Liu, Yao, «Binary X-rays of doubly stochastic matrices» (arXiv 2608.01442, август–сентябрь 2026):
  Theorem 1.7 — всякий двоичный вектор, удовлетворяющий необходимым условиям, есть X-луч дважды стохастической
  матрицы (решает Conjecture 15 Nordh); гипотеза для матриц перестановок (Conjecture 1.5; Conjecture 17 Nordh)
  названа открытой; приведена дважды стохастическая матрица порядка 12, X-луч которой не реализуется
  перестановкой, что опровергает усиленное обобщение. **[полный текст]** —
  [arXiv 2608.01442](https://arxiv.org/pdf/2608.01442)
- Li, Yao, «Binary X-rays of permutations» (отчёт MIT UROP+, сентябрь 2025): более ранняя версия того же
  результата; задачу предложил Alex Postnikov; распознавание X-луча для целых последовательностей названо
  NP-полным со ссылками на Gardner и др. и Brunetti и др. **[полный текст]** —
  [math.mit.edu](https://math.mit.edu/research/undergraduate/urop-plus/documents/2025/Li_Benjamin.pdf)
- Davis, Schroeder, «Relating tournaments and permutations with xrays» (arXiv 2606.21532, июнь 2026): по
  перестановке строятся 1- и 2-турниры с подходящими последовательностями очков; гипотеза о двоичных X-лучах не
  доказана, предложена более общая гипотеза. **[аннотация]** — [arXiv 2606.21532](https://arxiv.org/abs/2606.21532)

**Цилиндр и тор.**

- Del Lungo, «Reconstructing permutation matrices from diagonal sums», Theoret. Comput. Sci. (2002): в аннотации —
  восстановление суммы k матриц перестановок по диагональным суммам NP-полно; вариант, где матрицы лежат на
  цилиндре, решается за O(kn²) с помощью обобщения теоремы Холла о конечных абелевых группах.
  **[аннотация]** — [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0304397502000154)
- MIT Hardness Group (2025): трудность достройки ферзей на торе n×n и само существование нижних оценок для тора
  — в списке открытых вопросов. **[полный текст]** —
  [erikdemaine.org](https://erikdemaine.org/papers/Queens_IWOCA2025/paper.pdf)
- Gent и др. (2017): модульные (тороидальные) решения используются только как инструмент доказательства
  (Theorem 2 по Pólya, Lemma 7), отдельной тороидальной задачи нет. **[полный текст]** —
  [eprints.whiterose.ac.uk](https://eprints.whiterose.ac.uk/141513/1/n_queens_jair.pdf)
- Bell, Stevens (2009): на модульной доске f — решение задачи о ферзях тогда и только тогда, когда f и −f —
  полные отображения; n фигур с одной (разностной) диагональю помещаются на цилиндрической доске ровно при
  нечётном n (Eickenscheidt). **[полный текст, частично]** —
  [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0012365X07010394)
- Kuhl, McGinn, Schroeder (2021): для тороидальных полуферзей (частичные трансверсали таблиц Кэли абелевых
  групп) известны только комбинаторные пороги достройки. **[полный текст]** —
  [combinatorics.org](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i3p60/pdf/)

### Inferences

- **ОВ1 при «ровно n разрешённых диагоналях» — это известная открытая задача** (строгая RNMTS у Brunetti и др.;
  Problem 14 у Nordh; двоичная гипотеза у Bebeacua и др., Li–Liu–Yao). В статье её надо назвать и процитировать,
  а не формулировать как собственный вопрос.
- **Если гипотеза о двоичных X-лучах верна, ОВ1 полиномиален и в общем виде** (разрешённых диагоналей больше n):
  надо выбрать из разрешённых номеров a_1 < … < a_n с частичными суммами не меньше k² и полной суммой n²; это
  динамическое программирование по тройке (текущее значение, число выбранных, сумма), порядка n⁴ шагов. Вывод
  наш, в литературе он не найден. Поэтому ожидать NP-полноты ОВ1 не стоит; точнее формулировка «ОВ1 лежит в P,
  если верна гипотеза Bebeacua–Mansour–Postnikov–Severini».
- **[собственная проверка]** Перебор при n ≤ 11 подтверждает гипотезу в форме Conjecture 3: числа расстановок
  1, 1, 3, 7, 23, 83, 405, 2113, 12657, 82297, 596483 совпали с A099152, числа двоичных X-лучей — 1, 1, 2, 4, 9,
  22, 59, 167, 490, 1486, 4639, и сами множества совпали с множествами, заданными неравенствами.
- **[собственная проверка]** Критерий на основе гипотезы дал тот же ответ, что решатель, на всех 2400 наших
  экземплярах «исключённые диагонали одного направления, вся доска» из `queens/exdiag_*.csv` (n = 12: 900, из
  них 218 без решения; n = 16: 900, из них 170 без решения; n = 20: 600, все с решением); расхождений 0. При
  n ≤ 20 это и должно быть так, раз гипотеза проверена Nordh до мощности 20. Значит, трудность этой строки
  таблицы 7.2 — трудность для перебора и CDCL, а не трудность задачи: все эти экземпляры решаются критерием за
  полиномиальное время. Скрипт: `check_binary_xray_conjecture.py` в этой папке.
- Различие «мультимножество трудно, множество предположительно легко» повторяется трижды: RNMTS, X-лучи,
  последовательности Сколема. Для статьи это означает, что на всей доске граница проходит не по числу
  диагональных направлений, а по тому, разрешены ли кратности.
- На цилиндре вариант «заданы числа фигур на каждой диагонали по модулю n» полиномиален (теорема Холла, Del
  Lungo); при попарно различных диагоналях нужна нечётность n. Наш открытый вопрос 2 (тор с запрещёнными
  клетками) и достройка тороидальных полуферзей как сложностные задачи в литературе не найдены.

### Gaps

- Полный текст Del Lungo (2002) не открыт: на ScienceDirect доступна только аннотация. Неясно, обсуждает ли он
  двоичный случай на плоскости.
- Сложность достройки тороидальных ферзей и тороидальных полуферзей: не найдено ни одного утверждения, кроме
  формулировки открытого вопроса у MIT Hardness Group (для ферзей).
- До какого n проверена гипотеза Bebeacua и др. в работах 2005–2026 годов, кроме границы 20 у Nordh (2008), не
  указано.
- Скан статьи Yu–Hoogeveen–Lenstra (CWI) без текстового слоя; определение RN3DM взято из пересказа у
  Ikenmeyer–Mulmuley–Walter и Brunetti и др. Нужны ли в их сведении повторяющиеся значения u_j, по первоисточнику
  не проверено; Brunetti и др. прямо пишут, что для строго возрастающих целей вопрос открыт.

## 5. Утверждается ли где-нибудь #P-полнота подсчёта достроек полуферзей?

### Takeaway

Не найдено. Для самой фигуры утверждения нет, но оно почти тривиально (наследуется от перманента), а для
эквивалентных задач есть сведения, сохраняющие число решений: N3DM с различными числами (2024) и
0-1-томография (2008).

### Cited Findings

- MIT Hardness Group, «Tetris with Few Piece Types» (2024), Theorem 3.3: Numerical 3DM с различными числами
  сильно ASP-полна, то есть сведения взаимно однозначны на решениях; во введении сказано, что различность чисел
  нужна для #P- и ASP-трудности. **[полный текст, частично]** —
  [ar5iv 2404.10712](https://ar5iv.labs.arxiv.org/html/2404.10712)
- Brunetti и др. (2008), Theorem 7: преобразование 0-1-CONSISTENCY_m → 0-1-CONSISTENCY(S1,…,Sm) полиномиально и
  сохраняет число решений; NP-полна и задача 0-1-UNIQUENESS (есть ли второе решение). **[полный текст]** —
  [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0304397508004131)
- Hsiang, Hsu, Shieh, «On the hardness of counting problems of complete mappings», Discrete Math. 277 (2004)
  87–100: Theorem 2 — подсчёт трансверсалей и полных отображений замкнутой структуры с единицей #P-полон
  (сведение от перманента 0/1-матрицы, вход — таблица операции); Theorem 5, Corollary 6.1, Theorem 7 — для
  циклических и абелевых групп, для ферзей и тороидальных ферзей подсчёт «вне #P», потому что вход — одно
  число n. Вариантов с частичным заданием или запретами нет. **[полный текст]** —
  [NTU repository](https://scholars.lib.ntu.edu.tw/bitstream/123456789/119456/1/04.pdf)
- Gent и др. (2017): #P-полнота доказана для ферзей (Theorem 37, Corollary 38) цепочкой сведений, сохраняющих
  число решений, от Restricted 1-in-3-SAT. **[полный текст]** —
  [eprints.whiterose.ac.uk](https://eprints.whiterose.ac.uk/141513/1/n_queens_jair.pdf)
- Langlois-Rémillard, Müßig (2026): подсчёт независимых множеств ладей на полимино #P-полон при полиномиальном
  поиске — тот же эффект «для подсчёта трудность есть уже у ладей». **[аннотация]** —
  [arXiv 2607.24668](https://arxiv.org/abs/2607.24668)
- Alpers, Gritzmann (2018), Problem 3: открыт вопрос, #P-полна ли подсчётная версия CONSISTENCY при двух
  направлениях. **[полный текст, частично]** — [arXiv 1809.06141](https://arxiv.org/pdf/1809.06141)

### Inferences

- Следствие 1 статьи корректно и нигде буквально не сформулировано, но новизны в нём мало: при пустом множестве
  конфликтов это перманент, а для под-доски с исключёнными диагоналями то же следует из Theorem 3.3 (2024).
- В статье стоит оговорить различие с Hsiang–Hsu–Shieh: у них «вне #P» получается оттого, что вход — одно
  число; у нас вход — доска с ограничениями, и подсчёт лежит в #P.

### Gaps

- Утверждение о #P-полноте подсчёта для 0-1-CONSISTENCY при трёх направлениях в явном виде не найдено: в обзоре
  Alpers–Gritzmann класс назван в теореме 13, но обозначение в пересказе инструмента искажено, а для двоичных
  данных отдельной формулировки мы не видели.
- Статья Irving, Jerrum (SIAM J. Comput. 23 (1994) 170–184) не открывалась; о ней известно только по ссылке у
  Brunetti и др.
