#!/usr/bin/env python3
"""Write data.txt (and, where needed, bfile.txt) into the folder of every candidate sequence, from
range_counts/range_all.txt.

    python3 oeis/make_files.py            writes the files and prints the DATA line of every sequence
    python3 oeis/make_files.py --check    writes nothing; exit status 1 if a file differs from the table

data.txt is one line of comma separated terms: all the terms we have. The DATA field of the OEIS takes about 260
characters (with the spaces); the terms that do not fit go into a b-file, so bfile.txt exists only for a
sequence that has more terms than fit. Its lines are "n a(n)", the format of an OEIS b-file (the OEIS asks for
the file to be named b<A-number>.txt after the entry has its number).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seqdata  # noqa: E402


def main(argv):
    check_only = '--check' in argv
    table = seqdata.load_table()
    bad = 0
    for folder, (dirs, h) in seqdata.CANDIDATES.items():
        terms = seqdata.row_terms(table, dirs, h)
        cut = seqdata.data_prefix(terms)
        want = {'data.txt': seqdata.join_terms(terms) + '\n'}
        if len(cut) < len(terms):
            want['bfile.txt'] = seqdata.bfile_text(terms)
        for name in ('data.txt', 'bfile.txt'):
            path = os.path.join(seqdata.HERE, folder, name)
            have = None
            if os.path.exists(path):
                with open(path, encoding='ascii') as f:
                    have = f.read()          # a checkout with Windows line ends reads the same way
            if check_only:
                if have != want.get(name):
                    print('DIFFERS: %s' % os.path.relpath(path, seqdata.ROOT))
                    bad += 1
            elif name in want:
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, 'w', encoding='ascii', newline='\n') as f:     # the OEIS wants LF, also on Windows
                    f.write(want[name])
            elif have is not None:
                os.remove(path)
        print('%s: n = 0..%d, DATA holds %d of %d terms (%d characters)%s' % (
            folder, len(terms) - 1, len(cut), len(terms), len(seqdata.join_terms(cut)),
            ', the rest goes into the b-file' if len(cut) < len(terms) else ''))
        print('  DATA: %s' % seqdata.join_terms(cut))
    if check_only:
        print('files agree with the table' if not bad else '%d files differ' % bad)
    return 1 if bad else 0


if __name__ == '__main__':
    seqdata.console_safe()
    sys.exit(main(sys.argv[1:]))
