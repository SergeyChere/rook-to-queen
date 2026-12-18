"""Сборка статьи: python3 build.py  (нужны pandoc и LibreOffice).
Индексы вида a_i в исходном тексте превращаются в нижние индексы; текст в обратных кавычках не трогается."""
import re
import subprocess

SUB = re.compile(r"([A-Za-zργΠ′])_(\{[^}]+\}|[A-Za-z0-9′]+)")


def subs(text):
    parts = text.split("`")
    for i in range(0, len(parts), 2):
        parts[i] = SUB.sub(lambda m: m.group(1) + "~" + m.group(2).strip("{}") + "~", parts[i])
    return "`".join(parts)


for lang in ("RU", "EN"):
    src = open("src/queens_%s.md" % lang.lower(), encoding="utf-8").read()
    open("/tmp/queens_%s.md" % lang, "w", encoding="utf-8").write(subs(src))
    subprocess.run(["pandoc", "/tmp/queens_%s.md" % lang, "-o", "Queens_P_NP_%s.docx" % lang,
                    "--reference-doc=../paper/CBCS_USP_paper_%s.docx" % lang], check=True)
subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "Queens_P_NP_RU.docx", "Queens_P_NP_EN.docx"],
               check=True, capture_output=True)
