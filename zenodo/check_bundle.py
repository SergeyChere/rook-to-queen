#!/usr/bin/env python3
"""Check a code archive built by zenodo/make_bundle.sh.

    python3 zenodo/check_bundle.py zenodo/queens-p-np-3.3.zip
    python3 zenodo/check_bundle.py zenodo/queens-p-np-3.3.zip --commit <40-digit id>   (outside the repository)

What is checked:
  1. the zip is not damaged;
  2. every file is under the one folder queens-p-np-<version>/ (the version is read from the file name);
  3. the commit id written in zenodo/BUNDLE_COMMIT.txt inside the archive is the id of the repository's current
     commit (HEAD), so an archive made before the last commit is called old;
  4. no file name and no text file (UTF-8) contains Cyrillic letters, and the PDFs of the paper do not either
     (read with pdftotext, if it is installed);
  5. no .pyc files and no __pycache__ folders, and none of the files that .gitattributes marks export-ignore;
  6. the key files are there.
It prints the size, the number of files and the SHA-256 of the archive. The exit status is 0 if all is well.
Nothing is extracted into the repository; the PDFs are read from a temporary folder.
"""
import argparse
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile

CYRILLIC = re.compile('[\u0400-\u04ff]')
KEY_FILES = ['README.md', 'LICENSE', 'CITATION.cff', '.zenodo.json', 'requirements.txt',
             'paper/Queens_P_NP_EN.pdf', 'paper/Queens_P_NP_Supplement_EN.pdf',
             'range_counts/range_all.txt', 'a099152/b099152.txt', 'oeis/README.md', 'oeis/check_sequences.py',
             'independent_checks/README.md', 'zenodo/BUNDLE_COMMIT.txt']
EXPORT_IGNORED = ['notes/HANDOFF.md', '.gitattributes', '.gitignore']
FAILED = []


def report(name, ok, detail=''):
    print('%s  %s%s' % ('PASS' if ok else 'FAIL', name, '  (%s)' % detail if detail else ''))
    if not ok:
        FAILED.append(name)


def head_commit(root):
    try:
        return subprocess.check_output(['git', '-C', root, 'rev-parse', 'HEAD'],
                                       stderr=subprocess.DEVNULL).decode().strip()
    except Exception:
        return None


def main(argv):
    ap = argparse.ArgumentParser(description='Check a code archive built by zenodo/make_bundle.sh.')
    ap.add_argument('zip', help='the archive, queens-p-np-<version>.zip')
    ap.add_argument('--commit', help='the 40-digit id the archive must carry (default: HEAD of this repository)')
    args = ap.parse_args(argv)
    path = args.zip
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    expected = args.commit.strip() if args.commit else head_commit(root)
    m = re.match(r'queens-p-np-(.+)\.zip$', os.path.basename(path))
    if not m:
        print('the file name must be queens-p-np-<version>.zip')
        return 2
    top = 'queens-p-np-%s/' % m.group(1)

    with open(path, 'rb') as f:
        data = f.read()
    zf = zipfile.ZipFile(path)
    names = [n for n in zf.namelist() if not n.endswith('/')]
    report('the zip is not damaged', zf.testzip() is None, '%d files, %.1f MB' % (len(names), len(data) / 1e6))
    report('every file is under %s' % top, all(n.startswith(top) for n in zf.namelist()))
    rel = [n[len(top):] for n in names if n.startswith(top)]

    bc = None
    if 'zenodo/BUNDLE_COMMIT.txt' in rel:
        first = zf.read(top + 'zenodo/BUNDLE_COMMIT.txt').decode('utf-8', 'replace').splitlines()[0].strip()
        bc = first if re.fullmatch(r'[0-9a-f]{40}', first) else None
    if expected is None:
        report('the archive carries a commit id (the repository is not here to compare: use --commit)', bc is not None,
               bc or 'no id')
    else:
        report('the commit id in the archive is the current commit', bc == expected,
               'archive %s, repository %s' % (bc[:10] if bc else 'none', expected[:10]))

    bad_names = [n for n in rel if CYRILLIC.search(n)]
    report('no Cyrillic in file names', not bad_names, ', '.join(bad_names[:3]))
    bad_text = []
    for n in rel:
        if n.lower().endswith(('.pdf', '.png', '.jpg', '.gz', '.zip', '.otf', '.ttf', '.bin', '.o', '.a')):
            continue
        try:
            text = zf.read(top + n).decode('utf-8')
        except UnicodeDecodeError:
            continue
        if CYRILLIC.search(text):
            bad_text.append(n)
    report('no Cyrillic in the text files', not bad_text, ', '.join(bad_text[:5]))
    pdfs = [n for n in rel if n.lower().endswith('.pdf')]
    if shutil.which('pdftotext') and pdfs:
        bad_pdf = []
        with tempfile.TemporaryDirectory() as tmp:
            for i, n in enumerate(pdfs):
                p = os.path.join(tmp, 'f%d.pdf' % i)
                with open(p, 'wb') as out:
                    out.write(zf.read(top + n))
                txt = subprocess.run(['pdftotext', p, '-'], capture_output=True).stdout.decode('utf-8', 'replace')
                if CYRILLIC.search(txt):
                    bad_pdf.append(n)
        report('no Cyrillic in the %d PDFs' % len(pdfs), not bad_pdf, ', '.join(bad_pdf[:4]))
    else:
        print('SKIP  the PDFs were not read (pdftotext is not installed)')
    report('no .pyc files and no __pycache__', not [n for n in rel if n.endswith('.pyc') or '__pycache__' in n])
    report('the export-ignore files are absent', not [n for n in EXPORT_IGNORED if n in rel])
    missing = [n for n in KEY_FILES if n not in rel]
    report('the key files are there', not missing, ', '.join(missing))

    print()
    print('size   %d bytes' % len(data))
    print('files  %d' % len(names))
    print('sha256 %s' % hashlib.sha256(data).hexdigest())
    print('all checks passed' if not FAILED else '%d check(s) FAILED: %s' % (len(FAILED), '; '.join(FAILED)))
    return 1 if FAILED else 0


if __name__ == '__main__':
    try:
        sys.stdout.reconfigure(errors='replace')     # a Windows console may not know every character
    except Exception:
        pass
    sys.exit(main(sys.argv[1:]))
