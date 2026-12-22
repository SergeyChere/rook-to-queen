#!/usr/bin/env python3
"""Offline tests of search_by_terms.py: no network, a small fake OEIS stands in for the real one.

    python3 oeis/test_search_by_terms.py

What these tests show: the windows are cut correctly, the answers of the OEIS are read in every shape that is known
to have been used (and an unknown shape is an error, never "nothing found"), the controls stop the program when
they fail, and the verdicts and the exit status are right. What they cannot show is that the real OEIS answers in
one of those shapes: that is what the controls are for, at the first real run.
"""
import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
import urllib.error
import urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import search_by_terms as S  # noqa: E402
import seqdata  # noqa: E402


class FakeOEIS(object):
    """A few sequences; the search returns those that contain the query terms consecutively."""

    def __init__(self, shape='object', extra=None, drop=(), a099152_terms=23, broken=None, fail_on=None):
        table = seqdata.load_table()
        self.db = {}
        for (dirs, h), anum in seqdata.KNOWN_ROWS.items():
            terms = seqdata.row_terms(table, dirs, h)
            if dirs == 1 and h == 1:
                terms = terms[2:]            # A000255 starts 1, 1, 3, 11 (offset shifted by one)
            self.db[anum] = ('Name of %s.' % anum, terms)
        bf = seqdata.read_bfile(os.path.join(seqdata.ROOT, 'a099152', 'b099152.txt'))
        self.db['A099152'] = ('Number of n X n permutation matrices ...', [v for _, v in sorted(bf)][:a099152_terms])
        for a in drop:
            self.db.pop(a, None)
        for a, (name, terms) in (extra or {}).items():
            self.db[a] = (name, terms)
        self.shape = shape
        self.broken = broken
        self.fail_on = fail_on
        self.requests = []

    def __call__(self, url):
        self.requests.append(url)
        if self.fail_on and self.fail_on in url:
            raise urllib.error.URLError('simulated network failure')
        if self.broken is not None:
            return self.broken
        q = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)['q'][0]
        if q.startswith('id:'):
            hits = [a for a in self.db if a == q[3:]]
        else:
            want = [int(x) for x in q.split(',')]
            hits = [a for a, (_, t) in self.db.items()
                    if any(t[i:i + len(want)] == want for i in range(len(t) - len(want) + 1))]
        results = [{'number': int(a[1:]), 'name': self.db[a][0], 'data': ','.join(map(str, self.db[a][1])),
                    'offset': '0,4', 'keyword': 'nonn'} for a in sorted(hits)]
        if self.shape == 'list':
            return json.dumps(results if results else None)
        if self.shape == 'bare_empty_list':
            return json.dumps(results)
        return json.dumps({'greeting': 'Greetings', 'query': q, 'count': len(results), 'start': 0,
                           'results': results if results else None})


def run(argv, fake, outdir):
    lines = []
    code = S.main(['--delay', '0', '--outdir', outdir] + argv, fetch=fake, sleep=lambda s: None, log=lines.append)
    return code, lines


def report_text(outdir):
    names = sorted(n for n in os.listdir(outdir) if n.endswith('.md'))
    if not names:
        return ''
    with open(os.path.join(outdir, names[-1]), encoding='utf-8') as f:
        return f.read()


class WindowTests(unittest.TestCase):
    def test_windows_are_consecutive_slices(self):
        table = seqdata.load_table()
        for folder, (dirs, h) in seqdata.CANDIDATES.items():
            terms = seqdata.row_terms(table, dirs, h)
            wins = S.make_windows(terms)
            self.assertGreaterEqual(len(wins), 2, folder)
            for kind, start, w in wins:
                self.assertGreaterEqual(len(w), 4, (folder, kind))
                self.assertEqual(terms[start:start + len(w)], w, (folder, kind))
            self.assertEqual(wins[0][1], 0)
            self.assertEqual(wins[-1][1] + len(wins[-1][2]), len(terms))

    def test_core_skips_small_leading_terms(self):
        wins = dict((k, w) for k, _, w in S.make_windows([1, 1, 1, 3, 8, 30, 157, 1048, 7929, 68251, 660232, 7069407]))
        self.assertEqual(wins['core'][0], 3)

    def test_url(self):
        self.assertEqual(S.build_url('1,2,3'), 'https://oeis.org/search?q=1,2,3&fmt=json&start=0')
        self.assertEqual(S.build_url('id:A099152'), 'https://oeis.org/search?q=id:A099152&fmt=json&start=0')

    def test_army_series_file_is_read(self):
        series = S.read_army_series(os.path.join(seqdata.HERE, 'army_series.txt'))
        self.assertEqual([c.label for c in series],
                         ['all_compositions', 'one_bishop', 'two_bishops', 'one_semi_bishop', 'row_n8'])
        self.assertEqual(len(series[1].terms), 20)


class ReadingTests(unittest.TestCase):
    def one(self, number=45, data='0,1,1,2'):
        return {'number': number, 'name': 'x', 'data': data}

    def test_shapes(self):
        self.assertEqual(S.extract_results(None), (0, []))
        self.assertEqual(S.extract_results([]), (0, []))
        self.assertEqual(S.extract_results({'count': 0, 'start': 0, 'results': None}), (0, []))
        self.assertEqual(S.extract_results({'count': 0}), (0, []))
        self.assertEqual(S.extract_results('No matches found.'), (0, []))
        total, res = S.extract_results([self.one()])
        self.assertEqual((total, len(res)), (1, 1))
        total, res = S.extract_results({'count': 25, 'start': 0, 'results': [self.one(), self.one(46)]})
        self.assertEqual((total, len(res)), (25, 2))

    def test_unknown_shapes_are_errors_not_empty(self):
        for bad in [{'foo': 1}, {'count': 3}, 'something else', 42, [{'name': 'no number'}], [3, 4],
                    {'count': 1, 'results': [{'number': 1}]}]:
            with self.assertRaises(S.ParseError, msg=repr(bad)):
                S.extract_results(bad)

    def test_parse_body(self):
        self.assertIsNone(S.parse_body('null'))
        with self.assertRaises(S.ParseError):
            S.parse_body('')
        with self.assertRaises(S.ParseError):
            S.parse_body('<html>blocked</html>')

    def test_overlap(self):
        ours = [1, 1, 1, 3, 8, 30, 157, 1048]
        self.assertEqual(S.best_overlap(ours, ours)[0], 8)
        self.assertEqual(S.best_overlap(ours, [1, 3, 8, 30, 157, 1048, 7929])[0], 6)
        self.assertEqual(S.best_overlap(ours, [3, 8, 31, 157])[0], 2)
        self.assertEqual(S.best_overlap(ours, [9, 9, 9])[0], 0)
        self.assertEqual(S.best_overlap(ours, [])[0], 0)


class RunTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.out = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def test_nothing_found_for_the_new_rows(self):
        for shape in ('object', 'list', 'bare_empty_list'):
            fake = FakeOEIS(shape=shape)
            code, lines = run(['--only', 'new'], fake, self.out)
            text = '\n'.join(lines)
            self.assertEqual(code, 0, (shape, text))
            self.assertEqual(text.count('no match in the OEIS'), 5, shape)
            self.assertIn('ok: found A396796', text)
            self.assertIn('ok: found A000255', text)
            self.assertIn('ok: found A002464', text)
            self.assertIn('ok: nothing returned', report_text(self.out))

    def test_a_duplicate_is_reported(self):
        table = seqdata.load_table()
        terms = seqdata.row_terms(table, 1, 3)
        fake = FakeOEIS(extra={'A999999': ('Some other name.', terms[1:])})
        code, lines = run(['--only', 'one_diagonal_h3'], fake, self.out)
        text = '\n'.join(lines)
        self.assertEqual(code, 0)
        self.assertIn('FOUND: A999999 (19 terms agree)', text)
        self.assertIn('A999999', report_text(self.out))

    def test_names_with_accents_are_written_as_utf8(self):
        table = seqdata.load_table()
        terms = seqdata.row_terms(table, 1, 3)
        name = 'Table by Kote\u0161ovec \u2014 permutations with n \u2264 19'
        fake = FakeOEIS(extra={'A999999': (name, terms[1:])})
        code, lines = run(['--only', 'one_diagonal_h3'], fake, self.out)
        self.assertEqual(code, 0)
        self.assertIn(name, report_text(self.out))
        raw = [n for n in os.listdir(self.out) if n.endswith('_raw.json')]
        self.assertEqual(len(raw), 1)
        with open(os.path.join(self.out, raw[0]), 'rb') as f:
            json.loads(f.read().decode('utf-8'))                     # the raw answers are valid UTF-8 JSON

    def test_a_run_of_large_terms_is_a_match_even_if_short(self):
        table = seqdata.load_table()
        terms = seqdata.row_terms(table, 1, 3)
        fake = FakeOEIS(extra={'A999997': ('Four large terms.', [5, 6] + terms[-4:] + [8])})
        code, lines = run(['--only', 'one_diagonal_h3'], fake, self.out)
        text = '\n'.join(lines)
        self.assertEqual(code, 0)
        self.assertIn('FOUND: A999997 (4 terms agree)', text)

    def test_a_short_overlap_of_small_terms_is_listed_but_not_a_match(self):
        series = S.read_army_series(os.path.join(seqdata.HERE, 'army_series.txt'))
        terms = series[0].terms                                # all_compositions: 3, 15, 127, ...
        core = dict((k, w) for k, _, w in S.make_windows(terms, ('prefix', 'core')))['core']
        self.assertEqual(len(core), 7)
        fake = FakeOEIS(extra={'A999998': ('Shares seven small terms.', [9, 9] + core + [9])})
        code, lines = run(['--only', 'all_compositions'], fake, self.out)
        text = '\n'.join(lines)
        self.assertEqual(code, 0)
        self.assertIn('only short overlaps: A999998 (7)', text)
        self.assertNotIn('FOUND', text)

    def test_a_failed_control_stops_everything(self):
        fake = FakeOEIS(drop=('A396796',))
        code, lines = run(['--only', 'new'], fake, self.out)
        self.assertEqual(code, 3)
        self.assertIn('FAILED: A396796 not found', '\n'.join(lines))
        self.assertNotIn('no match in the OEIS', '\n'.join(lines))
        self.assertTrue(all('one_diagonal' not in u for u in fake.requests))
        self.assertIn('FAILED', report_text(self.out))

    def test_an_unknown_shape_is_never_nothing_found(self):
        fake = FakeOEIS(broken=json.dumps({'unexpected': 'shape'}))
        code, lines = run(['--only', 'new'], fake, self.out)
        self.assertEqual(code, 3)
        self.assertNotIn('no match', '\n'.join(lines))
        self.assertIn('parse', '\n'.join(lines))

    def test_html_instead_of_json_is_an_error(self):
        fake = FakeOEIS(broken='<html><body>Too many requests</body></html>')
        code, lines = run(['--only', 'new'], fake, self.out)
        self.assertEqual(code, 3)
        self.assertNotIn('no match', '\n'.join(lines))

    def test_a_network_error_in_a_search_makes_it_incomplete(self):
        fake = FakeOEIS(fail_on='7963188457134665417')
        code, lines = run(['--only', 'one_diagonal_h2'], fake, self.out)
        text = '\n'.join(lines)
        self.assertEqual(code, 1)
        self.assertIn('INCOMPLETE', text)
        self.assertNotIn('no match in the OEIS', text.split('Searches:')[1])

    def test_a099152_edit_not_yet_in(self):
        code, lines = run(['--only', 'a099152'], FakeOEIS(a099152_terms=23), self.out)
        self.assertEqual(code, 0)
        self.assertIn('A099152 still has 23 terms (a(0)..a(22)) without ours: the edit is not in the DATA field', '\n'.join(lines))

    def test_a099152_edit_in(self):
        code, lines = run(['--only', 'a099152'], FakeOEIS(a099152_terms=25), self.out)
        self.assertEqual(code, 0)
        self.assertIn('both of our new terms: the edit seems to be in', '\n'.join(lines))

    def test_army_series_and_request_count(self):
        fake = FakeOEIS()
        code, lines = run(['--only', 'army'], fake, self.out)
        self.assertEqual(code, 0, '\n'.join(lines))
        self.assertEqual('\n'.join(lines).count('no match in the OEIS'), 5)
        self.assertEqual(len(fake.requests), 4 + 10)      # 3 controls + 1 negative control + 10 army windows

    def test_all_candidates_request_count(self):
        fake = FakeOEIS()
        code, lines = run([], fake, self.out)
        self.assertEqual(code, 0, '\n'.join(lines))
        self.assertLessEqual(len(fake.requests), 36)
        self.assertGreaterEqual(len(fake.requests), 28)

    def test_a099152_one_new_term_only(self):
        table_terms = seqdata.read_bfile(os.path.join(seqdata.ROOT, 'a099152', 'b099152.txt'))
        terms = [v for _, v in sorted(table_terms)]
        fake = FakeOEIS(a099152_terms=24)                       # a(0)..a(23): ours a(23) but not a(24)
        code, lines = run(['--only', 'a099152'], fake, self.out)
        self.assertEqual(code, 0)
        self.assertIn('only one of our new terms: look at it by hand', '\n'.join(lines))
        self.assertEqual(len(terms), 25)

    def test_the_notice_is_printed_before_the_first_request(self):
        seen = []
        fake = FakeOEIS()

        def spy(url):
            seen.append(len(lines))
            return fake(url)
        lines = []
        S.main(['--delay', '0', '--outdir', self.out, '--only', 'a099152'], fetch=spy, sleep=lambda s: None,
               log=lines.append)
        text = '\n'.join(lines)
        self.assertIn('This will make 6 requests to https://oeis.org/search', text)      # 3+1 controls, 1 window, 1 id
        self.assertIn('robots.txt of oeis.org asks automated clients to keep away from /search', text)
        self.assertGreaterEqual(seen[0], 3)                      # the notice (3 lines + blank) came first

    def test_the_count_in_the_notice_is_the_number_of_requests(self):
        for only in ('new', 'army', 'a099152', 'one_diagonal_h2'):
            fake = FakeOEIS()
            lines = []
            S.main(['--delay', '0', '--outdir', self.out, '--only', only], fetch=fake, sleep=lambda s: None,
                   log=lines.append)
            said = int(next(l for l in lines if l.startswith('This will make')).split()[3])
            self.assertEqual(said, len(fake.requests), only)

    def test_a_refusal_of_the_server_is_not_retried_around(self):
        fake = FakeOEIS(fail_on='oeis.org')                      # every request fails
        code, lines = run(['--only', 'new'], fake, self.out)
        text = '\n'.join(lines)
        self.assertEqual(code, 3)
        self.assertIn('HTTP 403 or 429', text)
        self.assertIn('--print-queries', text)
        self.assertEqual(len(fake.requests), 4)                  # the four controls, nothing else
        self.assertNotIn('no match', text)

    def test_ctrl_c_keeps_what_was_done(self):
        fake = FakeOEIS()
        calls = []

        def interrupting(url):
            calls.append(url)
            if len(calls) == 9:                                  # 4 controls, 3 windows of the first row, 1 of the second
                raise KeyboardInterrupt()
            return fake(url)
        lines = []
        code = S.main(['--delay', '0', '--outdir', self.out, '--only', 'new'], fetch=interrupting,
                      sleep=lambda s: None, log=lines.append)
        self.assertEqual(code, 1)
        self.assertIn('Interrupted', '\n'.join(lines))
        text = report_text(self.out)
        self.assertIn('Interrupted: only what is listed below was finished', text)
        self.assertIn('| `one_diagonal_h2` |', text)             # the first candidate was finished
        self.assertNotIn('| `one_diagonal_h3` |', text)
        self.assertNotIn('two_diagonals_h4', text)

    def test_print_queries_needs_no_network(self):
        fake = FakeOEIS()
        code, lines = run(['--print-queries'], fake, self.out)
        self.assertEqual(code, 0)
        self.assertEqual(fake.requests, [])
        text = '\n'.join(lines)
        self.assertIn('prefix    1,1,1,3,8,30,157,1048,7929,68251', text)
        self.assertIn('id:A099152', text)

    def test_own_terms(self):
        fake = FakeOEIS()
        code, lines = run(['--terms', '3,11,53,309,2119,16687'], fake, self.out)
        self.assertEqual(code, 0)
        self.assertIn('your_terms', '\n'.join(lines))
        self.assertEqual(len(fake.requests), 1)

    def test_bad_arguments(self):
        self.assertEqual(run(['--only', 'nothing_like_this'], FakeOEIS(), self.out)[0], 2)
        self.assertEqual(run(['--terms', '1,x,3'], FakeOEIS(), self.out)[0], 2)

    def test_the_pause_is_used_between_requests_only(self):
        pauses = []
        fake = FakeOEIS()
        S.main(['--delay', '10', '--outdir', self.out, '--only', 'army'], fetch=fake, sleep=pauses.append,
               log=lambda s: None)
        self.assertEqual(len(pauses), len(fake.requests) - 1)
        self.assertTrue(all(p == 10 for p in pauses))


class PortabilityTests(unittest.TestCase):
    """The programs are meant to be run at home, on any system: an 8-bit console, a Windows checkout."""

    def test_console_safe_survives_an_8_bit_console(self):
        raw = io.BytesIO()
        stream = io.TextIOWrapper(raw, encoding='ascii', errors='strict')
        saved = sys.stdout, sys.stderr
        sys.stdout = sys.stderr = stream
        try:
            seqdata.console_safe()
            print('Kote\u0161ovec \u2264 n')
            sys.stderr.write('Kote\u0161ovec\n')
            stream.flush()
        finally:
            sys.stdout, sys.stderr = saved
        self.assertEqual(raw.getvalue(), b'Kote?ovec ? n\nKote?ovec\n')

    def test_regenerated_files_are_the_committed_ones_with_unix_line_ends(self):
        import make_files
        here = seqdata.HERE
        with tempfile.TemporaryDirectory() as tmp:
            seqdata.HERE = tmp
            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(make_files.main([]), 0)
            finally:
                seqdata.HERE = here
            made = 0
            for folder in seqdata.CANDIDATES:
                for name in ('data.txt', 'bfile.txt'):
                    mine = os.path.join(tmp, folder, name)
                    theirs = os.path.join(here, folder, name)
                    self.assertEqual(os.path.exists(mine), os.path.exists(theirs), (folder, name))
                    if os.path.exists(mine):
                        with open(mine, 'rb') as f1, open(theirs, 'rb') as f2:
                            a, b = f1.read(), f2.read()
                        self.assertNotIn(b'\r', a, (folder, name))
                        self.assertEqual(a, b.replace(b'\r\n', b'\n'), (folder, name))   # a Windows checkout may have CRLF
                        made += 1
            self.assertEqual(made, 6)                                 # five data.txt and the one bfile.txt

    def test_the_check_reads_files_with_windows_line_ends(self):
        import make_files
        here = seqdata.HERE
        with tempfile.TemporaryDirectory() as tmp:
            seqdata.HERE = tmp
            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    make_files.main([])
                    for folder in seqdata.CANDIDATES:                  # turn every file into CRLF, as a checkout may
                        for name in ('data.txt', 'bfile.txt'):
                            p = os.path.join(tmp, folder, name)
                            if os.path.exists(p):
                                with open(p, 'rb') as f:
                                    data = f.read()
                                with open(p, 'wb') as f:
                                    f.write(data.replace(b'\n', b'\r\n'))
                    self.assertEqual(make_files.main(['--check']), 0)
            finally:
                seqdata.HERE = here


if __name__ == '__main__':
    unittest.main(verbosity=1)
