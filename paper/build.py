"""Build of the paper and the Supplement: src/{queens,supplement}_en.md → PDF.

    python3 paper/build.py              both documents
    python3 paper/build.py queens_en    one document (queens_en or supplement_en)

Requires pandoc (tested with 3.1.3) and XeLaTeX from TeX Live with the packages fontspec, unicode-math, babel,
microtype, booktabs, longtable, titlesec, fancyhdr, caption, enumitem, url, float, newunicodechar.
The STIX Two fonts are in paper/fonts (OFL licence); the figures are built by paper/figures/make_figures.py.
The Russian version of the paper was removed on 20 Dec 2026 (it remains in the git history).

Build path: pandoc with the template tex/template.tex and the filter tex/filter.lua writes build/queens_*.tex;
pandoc tables (the environment longtable, which cannot "float") are turned into floating tables,
so that no empty space is left before a table; then XeLaTeX runs three times (the table of contents and
the page numbers in it settle by the second pass, and the third pass checks that).
"""
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.join(HERE, 'build')
OUT = {'queens_en': 'Queens_P_NP_EN.pdf', 'supplement_en': 'Queens_P_NP_Supplement_EN.pdf'}
TITLE = {'queens_en': 'Queens between P and NP-completeness:\\\\ where the hardness appears',
         'supplement_en': 'Queens between P and NP-completeness:\\\\ supplementary material'}


def run(cmd, log=None, **kw):
    res = subprocess.run(cmd, cwd=HERE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, **kw)
    if log:
        open(os.path.join(BUILD, log), 'w').write(res.stdout)
    return res


def group(text, pos):
    """The content of the group {...} that opens at text[pos], and the position after it."""
    assert text[pos] == '{', text[pos:pos + 40]
    depth = 0
    for i in range(pos, len(text)):
        if text[i] == '{' and text[i - 1] != '\\':
            depth += 1
        elif text[i] == '}' and text[i - 1] != '\\':
            depth -= 1
            if depth == 0:
                return text[pos + 1:i], i + 1
    raise ValueError('the group is not closed')


def float_tables(tex):
    """Every longtable environment of the pandoc output is replaced by a floating table with a tabular inside.

    The pandoc output always has the same layout: caption, header for the first page, the same header for the following ones,
    bottom rule, rows. A table that does not match this pattern stays as it was.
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
        if '\\arraybackslash}p{' in spec:        # the text in the cells wraps: air between the rows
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
    tex = os.path.join('build', '%s.tex' % doc)
    cmd = ['pandoc', os.path.join('src', '%s.md' % doc), '-f', 'markdown', '-t', 'latex',
           '--template', os.path.join('tex', 'template.tex'), '--lua-filter', os.path.join('tex', 'filter.lua'),
           '-V', 'fontdir=fonts', '-V', 'titletex=' + TITLE[doc], '-o', tex]
    res = run(cmd)
    if res.returncode:
        sys.exit('pandoc: ' + res.stdout)
    path = os.path.join(HERE, tex)
    text, done, kept = float_tables(open(path, encoding='utf-8').read())
    open(path, 'w', encoding='utf-8').write(text)
    engine = ['xelatex', '-interaction=nonstopmode', '-halt-on-error', '-output-directory=build']
    toc = os.path.join(BUILD, '%s.toc' % doc)
    before = None
    for i in (1, 2, 3):
        res = run(engine + [tex], log='%s.run%d.log' % (doc, i))
        if res.returncode:
            sys.exit('XeLaTeX stopped with an error, see build/%s.run%d.log\n%s' % (doc, i, res.stdout[-1500:]))
        now = open(toc, encoding='utf-8').read()
        if i == 3 and now != before:
            sys.exit('the table of contents did not settle in three passes')
        before = now
    log = res.stdout
    shutil.copy(os.path.join(BUILD, '%s.pdf' % doc), os.path.join(HERE, OUT[doc]))
    pages = [l for l in log.splitlines() if l.startswith('Output written')]
    warn = sum(1 for l in log.splitlines() if l.startswith('Overfull \\hbox'))
    missing = sum(1 for l in log.splitlines() if 'Missing character' in l)
    print('%s: %s; tables: %d floating, %d unchanged; overfull lines: %d; characters without a glyph: %d'
          % (OUT[doc], pages[-1] if pages else '?', done, kept, warn, missing))


if __name__ == '__main__':
    os.makedirs(BUILD, exist_ok=True)
    args = sys.argv[1:] or ['en']
    for a in args:
        for doc in ([a] if a in OUT else ['queens_' + a, 'supplement_' + a]):
            build(doc)
