# Общие модули

*Shared code: the candidate–element form of the placement problems, the army helpers and an exact cover
solver. Notes in Russian.*

| файл | что это | где используется |
|---|---|---|
| `cform.py` | задачи о расстановке в единой форме «кандидаты–элементы»: построение, SAT-кодировка, дешёвые проверки | `worst_case/`, `random_boards/` |
| `army.py` | армии из ладей и слонов: условия, кодировка для SAT-решателя, дешёвые проверки, алгоритм утверждения 4 | `worst_case/army_reduction.py`, `armies/random/` |
| `xc.c` | перебор с возвратом для задачи о точном покрытии; `cform.py` собирает его сам при первом запуске | через `cform.py` |
