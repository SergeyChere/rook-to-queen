"""Сборка статьи и дополнительных материалов: src/{queens,supplement}_{ru,en}.md → PDF.

    python3 paper/build.py            всё: статья и дополнительные материалы на двух языках
    python3 paper/build.py ru         только русские (или en)
    python3 paper/build.py queens_ru  один документ (queens_ru, queens_en, supplement_ru, supplement_en)

Нужны pandoc (проверено с 3.1.3) и XeLaTeX из TeX Live с пакетами fontspec, unicode-math, babel,
microtype, booktabs, longtable, titlesec, fancyhdr, caption, enumitem, url, float, newunicodechar.
Шрифты STIX Two лежат в paper/fonts (лицензия OFL), рисунки строит paper/figures/make_figures.py.

Русские переносы. Шаблоны переноса должны быть загружены в формат XeLaTeX. Сценарий один раз
собирает свой формат build/xelatexruen.fmt с языком russianen: в нём вместе загружены русские шаблоны
(paper/tex/hyph/hyph-ru.tex) и английские (hyphen.tex из TeX), чтобы в русском тексте переносились и
английские фамилии и названия. От того, есть ли русские шаблоны в установленном TeX Live, сборка не
зависит.

Путь сборки: pandoc с шаблоном tex/template.tex и фильтром tex/filter.lua пишет build/queens_*.tex;
таблицы pandoc (окружение longtable, которое не умеет «плавать») превращаются в плавающие table,
чтобы перед таблицей не оставалось пустого места; затем XeLaTeX запускается три раза (оглавление и
номера страниц в нём устанавливаются ко второму проходу, третий проход это проверяет).
"""
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.join(HERE, 'build')
OUT = {'queens_ru': 'Queens_P_NP_RU.pdf', 'queens_en': 'Queens_P_NP_EN.pdf',
       'supplement_ru': 'Queens_P_NP_Supplement_RU.pdf', 'supplement_en': 'Queens_P_NP_Supplement_EN.pdf'}
TITLE = {'queens_ru': 'Ферзи между P и NP-полнотой:\\\\ где появляется трудность',
         'queens_en': 'Queens between P and NP-completeness:\\\\ where the hardness appears',
         'supplement_ru': 'Ферзи между P и NP-полнотой:\\\\ дополнительные материалы',
         'supplement_en': 'Queens between P and NP-completeness:\\\\ supplementary material'}


def run(cmd, log=None, **kw):
    res = subprocess.run(cmd, cwd=HERE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, **kw)
    if log:
        open(os.path.join(BUILD, log), 'w').write(res.stdout)
    return res


def russian_format():
    """Формат XeLaTeX с языком russianen: русские шаблоны переноса вместе с английскими."""
    fmt = os.path.join(BUILD, 'xelatexruen.fmt')
    if not os.path.exists(fmt):
        base = subprocess.run(['kpsewhich', 'language.dat'], capture_output=True, text=True).stdout.strip()
        text = open(base).read() if base else 'english hyphen.tex\n=usenglish\nnohyphenation zerohyph.tex\n'
        open(os.path.join(BUILD, 'language.dat'), 'w').write(
            text + '\n% добавлено сценарием paper/build.py\nrussianen loadhyph-ruen.tex\n')
        for name in ('hyph-ru.tex', 'loadhyph-ruen.tex'):
            shutil.copy(os.path.join(HERE, 'tex', 'hyph', name), BUILD)
        res = subprocess.run(['xelatex', '-ini', '-jobname=xelatexruen', '-etex', 'xelatex.ini'], cwd=BUILD,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        if not os.path.exists(fmt):
            sys.exit('не удалось собрать формат с русскими переносами:\n' + res.stdout[-2000:])
        print('собран формат с русскими и английскими шаблонами переноса: build/xelatexruen.fmt')
    return fmt


def group(text, pos):
    """Содержимое группы {…}, открывающейся в text[pos], и позиция после неё."""
    assert text[pos] == '{', text[pos:pos + 40]
    depth = 0
    for i in range(pos, len(text)):
        if text[i] == '{' and text[i - 1] != '\\':
            depth += 1
        elif text[i] == '}' and text[i - 1] != '\\':
            depth -= 1
            if depth == 0:
                return text[pos + 1:i], i + 1
    raise ValueError('группа не закрыта')


def float_tables(tex):
    """Каждое окружение longtable из вывода pandoc заменяется плавающим table с tabular внутри.

    Вывод pandoc устроен одинаково: подпись, шапка для первой страницы, та же шапка для следующих,
    нижняя линейка, строки. Таблица, не подошедшая под этот образец, остаётся как была.
    """
    start, out, done, kept = 0, [], 0, 0
    begin, end = '\\begin{longtable}[]', '\\end{longtable}'
    while True:
        a = tex.find(begin, start)
        if a < 0:
            break
        spec, p = group(tex, a + len(begin))
        b = tex.index(end, p)
        inner = tex[p:b].strip()
        try:
            assert inner.startswith('\\caption')
            caption, q = group(inner, len('\\caption'))
            rest = inner[q:]
            assert rest.startswith('\\tabularnewline')
            head_from = rest.index('\\toprule\\noalign{}') + len('\\toprule\\noalign{}')
            head_to = rest.index('\\midrule\\noalign{}')
            header = rest[head_from:head_to].strip()
            body = rest[rest.index('\\endlastfoot') + len('\\endlastfoot'):].strip()
        except (AssertionError, ValueError):
            out.append(tex[start:b + len(end)])
            start = b + len(end)
            kept += 1
            continue
        if '\\arraybackslash}p{' in spec:        # текст в ячейках переносится: воздух между строками
            rows = body.split('\\\\\n')
            body = '\\\\\\addlinespace[2.5pt]\n'.join(rows)
        table = ('\\begin{table}\n\\centering\n\\caption{%s}\n\\small\n\\begin{tabular}{%s}\n\\toprule\n%s\n'
                 '\\midrule\n%s\n\\bottomrule\n\\end{tabular}\n\\end{table}' % (caption, spec, header, body))
        out.append(tex[start:a])
        out.append(table)
        start = b + len(end)
        done += 1
    out.append(tex[start:])
    return ''.join(out), done, kept


def build(doc):
    lang = doc[-2:]
    tex = os.path.join('build', '%s.tex' % doc)
    cmd = ['pandoc', os.path.join('src', '%s.md' % doc), '-f', 'markdown', '-t', 'latex',
           '--template', os.path.join('tex', 'template.tex'), '--lua-filter', os.path.join('tex', 'filter.lua'),
           '-V', 'fontdir=fonts', '-V', 'titletex=' + TITLE[doc], '-o', tex]
    if lang == 'ru':
        cmd += ['-V', 'russian=true']
    res = run(cmd)
    if res.returncode:
        sys.exit('pandoc: ' + res.stdout)
    path = os.path.join(HERE, tex)
    text, done, kept = float_tables(open(path, encoding='utf-8').read())
    open(path, 'w', encoding='utf-8').write(text)
    engine = ['xelatex', '-interaction=nonstopmode', '-halt-on-error', '-output-directory=build']
    fmt = russian_format() if lang == 'ru' else None
    if fmt:
        engine.insert(1, '-fmt=' + fmt[:-4])
    toc = os.path.join(BUILD, '%s.toc' % doc)
    before = None
    for i in (1, 2, 3):
        res = run(engine + [tex], log='%s.run%d.log' % (doc, i))
        if res.returncode:
            sys.exit('XeLaTeX остановился с ошибкой, см. build/%s.run%d.log\n%s' % (doc, i, res.stdout[-1500:]))
        now = open(toc, encoding='utf-8').read()
        if i == 3 and now != before:
            sys.exit('оглавление не установилось за три прохода')
        before = now
    log = res.stdout
    shutil.copy(os.path.join(BUILD, '%s.pdf' % doc), os.path.join(HERE, OUT[doc]))
    pages = [l for l in log.splitlines() if l.startswith('Output written')]
    warn = sum(1 for l in log.splitlines() if l.startswith('Overfull \\hbox'))
    missing = sum(1 for l in log.splitlines() if 'Missing character' in l)
    print('%s: %s; таблиц: %d плавающих, %d прежних; переполненных строк: %d; знаков без глифа: %d'
          % (OUT[doc], pages[-1] if pages else '?', done, kept, warn, missing))


if __name__ == '__main__':
    os.makedirs(BUILD, exist_ok=True)
    args = sys.argv[1:] or ['ru', 'en']
    for a in args:
        for doc in ([a] if a in OUT else ['queens_' + a, 'supplement_' + a]):
            build(doc)
