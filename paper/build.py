"""Сборка статьи: python3 build.py  (нужны pandoc и LibreOffice; запускать можно из любой папки).

Исходный текст — src/queens_ru.md и src/queens_en.md, рисунки — figures/ (их строит figures/make_figures.py).
Индексы вида a_i в исходном тексте превращаются в нижние индексы; текст в обратных кавычках не трогается,
поэтому в именах файлов рисунков нет подчёркиваний.
Стили — стандартный шаблон pandoc с поправками: формат A4, чёрные заголовки, рамки у таблиц, шрифт
Times New Roman."""
import os
import re
import subprocess
import zipfile

SUB = re.compile(r"([A-Za-zργΠ′ЗД])_(\{[^}]+\}|[A-Za-z0-9′]+)")
BORDERS = ('<w:tblBorders>' + ''.join(
    '<w:%s w:val="single" w:sz="4" w:space="0" w:color="808080"/>' % side
    for side in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV')) + '</w:tblBorders>')


def subs(text):
    parts = text.split("`")
    for i in range(0, len(parts), 2):
        parts[i] = SUB.sub(lambda m: m.group(1) + "~" + m.group(2).strip("{}") + "~", parts[i])
    return "`".join(parts)


def keep_small_tables(x, max_rows=8):
    """Короткие таблицы не разрываются между страницами: абзацам всех строк, кроме последней,
    ставится «не отрывать от следующего»."""
    def fix(m):
        tbl = m.group(0)
        rows = re.findall(r'<w:tr>.*?</w:tr>', tbl, flags=re.S)
        if len(rows) > max_rows:
            return tbl
        for r in rows[:-1]:
            r2 = re.sub(r'<w:pPr>(<w:pStyle [^>]*/>)?', lambda mm: '<w:pPr>' + (mm.group(1) or '') + '<w:keepNext/>', r)
            r2 = re.sub(r'<w:p>(?!<w:pPr>)', '<w:p><w:pPr><w:keepNext/></w:pPr>', r2)
            tbl = tbl.replace(r, r2, 1)
        return tbl
    return re.sub(r'<w:tbl>.*?</w:tbl>', fix, x, flags=re.S)


def polish(path):
    """Рамки у таблиц, формат A4, чёрные заголовки, основной шрифт Times New Roman."""
    zin = zipfile.ZipFile(path)
    items = [(i, zin.read(i.filename)) for i in zin.infolist() if not i.filename.endswith('/')]
    zin.close()
    out = zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED)
    for info, data in items:
        if info.filename == 'word/document.xml':
            x = data.decode('utf-8')
            x = re.sub(r'(<w:tblPr>.*?)(</w:tblPr>)', lambda m: m.group(1) + BORDERS + m.group(2), x, flags=re.S)
            # строки таблиц не разрываются между страницами
            x = re.sub(r'<w:tr>(?!<w:trPr>)', '<w:tr><w:trPr><w:cantSplit/></w:trPr>', x)
            x = x.replace('<w:tr><w:trPr><w:tblHeader', '<w:tr><w:trPr><w:cantSplit/><w:tblHeader')
            x = x.replace('<w:tr><w:trPr><w:cnfStyle', '<w:tr><w:trPr><w:cantSplit/><w:cnfStyle')
            x = keep_small_tables(x)
            page = ('<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1134" w:right="1134" w:bottom="1134" '
                    'w:left="1134" w:header="708" w:footer="708" w:gutter="0"/></w:sectPr>')
            x = re.sub(r'<w:sectPr\s*/>|<w:sectPr>.*?</w:sectPr>', page, x, flags=re.S)
            data = x.encode('utf-8')
        elif info.filename == 'word/styles.xml':
            x = data.decode('utf-8')
            x = re.sub(r'<w:color [^>]*/>', '<w:color w:val="000000"/>', x)
            # основной шрифт задаём явно: у шрифта по умолчанию нет кириллицы, и LibreOffice
            # подбирал замену по абзацам (текст выходил то широким, то узким)
            x = re.sub(r'<w:rFonts [^>]*asciiTheme="minorHAnsi"[^>]*/>',
                       '<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" '
                       'w:cs="Times New Roman" w:eastAsia="Times New Roman"/>', x)
            data = x.encode('utf-8')
        out.writestr(info.filename, data)
    out.close()


if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    for lang in ("RU", "EN"):
        src = open("src/queens_%s.md" % lang.lower(), encoding="utf-8").read()
        open("/tmp/queens_%s.md" % lang, "w", encoding="utf-8").write(subs(src))
        subprocess.run(["pandoc", "/tmp/queens_%s.md" % lang, "-o", "Queens_P_NP_%s.docx" % lang], check=True)
        polish("Queens_P_NP_%s.docx" % lang)
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "Queens_P_NP_RU.docx", "Queens_P_NP_EN.docx"],
                   check=True, capture_output=True)
