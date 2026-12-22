#!/usr/bin/env python3
"""Search the OEIS by terms for the candidate sequences of this repository.

The computer on which the repository was prepared cannot reach the OEIS search, so this program is meant to be
run by the author on a computer with an ordinary internet connection. It needs Python 3.6 or newer and nothing
else (no packages).

    python3 oeis/search_by_terms.py                    all candidates: about 30 searches, 10 seconds apart
    python3 oeis/search_by_terms.py --print-queries    no network: print the searches, to paste into the box
                                                       of https://oeis.org by hand
    python3 oeis/search_by_terms.py --only new         only the five new rows (also: army, a099152)
    python3 oeis/search_by_terms.py --terms 3,11,53,309,2119,16687     one search of your own
    python3 oeis/search_by_terms.py --list             the names of the candidates

What it does. For every candidate sequence it takes up to three windows of consecutive terms (the beginning, the
core without the small leading terms, the tail) and asks the OEIS for the sequences that contain them
(https://oeis.org/search?q=...&fmt=json, the JSON output described on the OEIS wiki page "JSON Format"). For
every sequence returned it measures the longest run of terms that agree with ours.

Controls. Before the real searches it asks for three rows that are in the OEIS already (A000255, A002464,
A396796) and for one window that cannot be there. If a control behaves otherwise, the answers of the OEIS are not
read correctly, the program stops and says so: an answer "nothing found" is worth something only if the program
is known to find what exists.

robots.txt. The file https://oeis.org/robots.txt asks automated clients to wait 10 seconds between requests and
to keep away from /search (and from other paths). This program waits 10 seconds between requests (--delay) and
makes about 30 requests in all, once, for the use of one person; it says so every time it starts. Whether to run
it is your decision: if you would rather not, use --print-queries and paste the lines into the search box by
hand. If the OEIS answers with HTTP 403 or 429, stop and do it by hand; the program does not try to get around a
refusal.

The result is written to oeis/search_results/<date>_<time>.md (the report) and ..._raw.json (what the OEIS
returned, trimmed). Exit status: 0 the search ran and the controls passed, 1 a network or HTTP error or an
interruption (the report holds what was done), 2 the arguments are wrong, 3 a control failed.
"""
import argparse
import datetime
import http.client
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seqdata  # noqa: E402

BASE = 'https://oeis.org/search'
USER_AGENT = 'rook-to-queen-oeis-check/1.0 (+https://github.com/SergeyChere/rook-to-queen)'
STRONG = 8          # this many agreeing consecutive terms: the same or an overlapping sequence
STRONG_DIGITS = 30  # or an agreeing run of terms with this many digits in all (4 terms of 8 digits cannot be chance)
SHOW = 4            # a sequence returned for a window agrees with it on at least this many terms; fewer is ignored
NEGATIVE_CONTROL = [31415926535897932384, 62643383279502884197, 16939937510582097494, 59230781640628620899]


class ParseError(Exception):
    """The answer of the OEIS is not in a shape that this program understands."""


class Candidate(object):
    def __init__(self, label, title, terms, group, kinds=('prefix', 'core', 'tail'), expect=None, fetch_id=None):
        self.label = label
        self.title = title
        self.terms = terms
        self.group = group              # new, army, a099152, control
        self.kinds = kinds              # which windows to use
        self.expect = expect            # the A-number a control must find
        self.fetch_id = fetch_id        # an A-number to read directly (id:A...)


# ---------------------------------------------------------------------------------------------------------------
# windows and queries

def _digits(v):
    return len(str(abs(v)))


def _take(terms, start, min_terms, max_terms, min_digits):
    end, total = start, 0
    while end < len(terms) and (end - start < min_terms or (total < min_digits and end - start < max_terms)):
        total += _digits(terms[end])
        end += 1
    return terms[start:end]


def make_windows(terms, kinds=('prefix', 'core', 'tail')):
    """[(kind, start index, [terms])]: windows of consecutive terms, without duplicates, at least 4 terms long."""
    wins = []
    if 'prefix' in kinds:
        wins.append(('prefix', 0, terms[:min(len(terms), 10)]))
    if 'core' in kinds:
        s = next((i for i, v in enumerate(terms) if abs(v) >= 3), 0)
        wins.append(('core', s, _take(terms, s, 5, 9, 24)))
    if 'tail' in kinds:
        k = 4
        while k < min(8, len(terms)) and sum(_digits(v) for v in terms[-k:]) < 45:
            k += 1
        k = min(k, len(terms))
        wins.append(('tail', len(terms) - k, terms[-k:]))
    seen, out = set(), []
    for kind, s, w in wins:
        key = tuple(w)
        if len(w) >= 4 and key not in seen:
            seen.add(key)
            out.append((kind, s, w))
    return out


def query_string(window):
    return ','.join(str(v) for v in window)


def build_url(q, start=0):
    return '%s?%s' % (BASE, urllib.parse.urlencode({'q': q, 'fmt': 'json', 'start': start}, safe=',:'))


# ---------------------------------------------------------------------------------------------------------------
# reading the answers

def parse_body(body):
    text = body.strip()
    if not text:
        raise ParseError('empty answer')
    try:
        return json.loads(text)
    except ValueError:
        raise ParseError('the answer is not JSON: %s' % text[:160].replace('\n', ' '))


def extract_results(obj):
    """(total or None, [results]). The OEIS has used several shapes: a list of results, an object with "count",
    "start" and "results" (the list may be null), and null for no results. Anything else is an error: it must
    never be taken for "nothing found"."""
    if obj is None:
        return 0, []
    if isinstance(obj, str):
        if 'no match' in obj.lower():
            return 0, []
        raise ParseError('unexpected text answer: %s' % obj[:160])
    total = None
    if isinstance(obj, dict):
        if 'results' not in obj and obj.get('count') == 0:
            return 0, []
        if 'results' not in obj:
            raise ParseError('an object without "results", with the keys %s' % sorted(obj)[:8])
        total = obj.get('count') if isinstance(obj.get('count'), int) else None
        res = obj['results'] if obj['results'] is not None else []
    elif isinstance(obj, list):
        res = obj
    else:
        raise ParseError('unexpected JSON of type %s' % type(obj).__name__)
    out = []
    for r in res:
        if not isinstance(r, dict) or 'number' not in r or 'data' not in r:
            raise ParseError('a result without "number" or "data"')
        out.append(r)
    return (total if total is not None else len(out)), out


def a_number(r):
    try:
        return 'A%06d' % int(r['number'])
    except (TypeError, ValueError):
        return str(r['number'])


def result_terms(r):
    try:
        return [int(x) for x in str(r['data']).split(',') if x.strip()]
    except ValueError:
        return []


def best_overlap(ours, theirs):
    """The longest run of consecutive equal terms when `theirs` is slid along `ours`: (length, i in ours, j in theirs)."""
    best = (0, 0, 0)
    for i in range(len(ours)):
        for j in range(len(theirs)):
            k = 0
            while i + k < len(ours) and j + k < len(theirs) and ours[i + k] == theirs[j + k]:
                k += 1
            if k > best[0]:
                best = (k, i, j)
    return best


def summarize(ours, results):
    """[{A, name, offset, keyword, overlap, i, j, theirs_len, run_digits, data_end}] for the returned sequences."""
    rows = []
    for r in results:
        theirs = result_terms(r)
        k, i, j = best_overlap(ours, theirs)
        rows.append({'A': a_number(r), 'name': str(r.get('name', ''))[:140], 'offset': r.get('offset'),
                     'keyword': r.get('keyword'), 'overlap': k, 'i': i, 'j': j, 'theirs_len': len(theirs),
                     'run_digits': sum(_digits(v) for v in ours[i:i + k]),
                     'data_end': theirs[-3:] if theirs else []})
    return rows


# ---------------------------------------------------------------------------------------------------------------
# the network

def fetch_live(url, timeout=60, retries=3, pause=30, sleep=time.sleep, user_agent=USER_AGENT):
    """The body of the answer. Waits and tries again on 429/503 and on network errors."""
    for attempt in range(retries):
        req = urllib.request.Request(url, headers={'User-Agent': user_agent, 'Accept': 'application/json'})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read().decode('utf-8', errors='replace')
        except urllib.error.HTTPError as e:
            if e.code in (429, 503) and attempt + 1 < retries:
                sleep(pause * (attempt + 1))
                continue
            raise
        except (urllib.error.URLError, OSError):
            if attempt + 1 < retries:
                sleep(pause)
                continue
            raise


class Searcher(object):
    """Makes the requests one after another, with the pause between them, and keeps what came back."""

    def __init__(self, fetch, delay, sleep=time.sleep, log=print):
        self.fetch = fetch
        self.delay = delay
        self.sleep = sleep
        self.log = log
        self.count = 0
        self.raw = []                  # trimmed copies of the answers

    def ask(self, q, tag):
        if self.count:
            self.sleep(self.delay)
        self.count += 1
        url = build_url(q)
        entry = {'tag': tag, 'q': q, 'url': url}
        self.raw.append(entry)
        body = ''
        try:
            body = self.fetch(url)
            total, results = extract_results(parse_body(body))
            entry['total'] = total
            entry['results'] = [{k: r.get(k) for k in ('number', 'name', 'data', 'offset', 'keyword')} for r in results]
            return total, results, None
        except ParseError as e:
            entry['error'] = 'parse: %s' % e
            entry['body_start'] = body[:2000]
            return None, [], entry['error']
        except (urllib.error.HTTPError, urllib.error.URLError, OSError, http.client.HTTPException) as e:
            entry['error'] = 'network: %s' % e
            return None, [], entry['error']


# ---------------------------------------------------------------------------------------------------------------
# candidates

def read_army_series(path):
    out = []
    with open(path, encoding='utf-8') as f:
        for line in f:
            if line.startswith('#') or not line.strip():
                continue
            label, what, terms = [x.strip() for x in line.split('|')]
            out.append(Candidate(label, what, [int(x) for x in terms.split(',')], 'army', kinds=('prefix', 'core')))
    return out


def load_candidates():
    table = seqdata.load_table()
    cands = []
    for folder, (dirs, h) in seqdata.CANDIDATES.items():
        title = '%s, range h = %d' % ('one diagonal' if dirs == 1 else 'two diagonals', h)
        cands.append(Candidate(folder, title, seqdata.row_terms(table, dirs, h), 'new'))
    b = seqdata.read_bfile(os.path.join(seqdata.ROOT, 'a099152', 'b099152.txt'))
    a099152 = [v for _, v in sorted(b)]
    cands.append(Candidate('a099152_extension', 'A099152 with our a(23), a(24): is the edit already in the OEIS?',
                           a099152, 'a099152', kinds=(), fetch_id='A099152'))
    cands.extend(read_army_series(os.path.join(seqdata.HERE, 'army_series.txt')))
    controls = []
    for (dirs, h), anum in sorted(seqdata.KNOWN_ROWS.items()):
        controls.append(Candidate(
            'control_d%d_h%d' % (dirs, h),
            'control: %s, h = %d, must be found as %s' % ('one diagonal' if dirs == 1 else 'two diagonals', h, anum),
            seqdata.row_terms(table, dirs, h), 'control', kinds=('core',), expect=anum))
    return cands, controls


def a099152_window(terms):
    return ('last four', len(terms) - 4, terms[-4:])


def windows_for(c):
    if c.group == 'a099152':
        return [a099152_window(c.terms)]
    return make_windows(c.terms, c.kinds)


# ---------------------------------------------------------------------------------------------------------------
# running

def run_candidate(searcher, c, log):
    """The outcome of one candidate: its windows with what the OEIS returned for each."""
    out = {'label': c.label, 'title': c.title, 'group': c.group, 'n_terms': len(c.terms), 'windows': [],
           'found': {}, 'errors': [], 'id_read': None}
    for kind, start, w in windows_for(c):
        q = query_string(w)
        total, results, err = searcher.ask(q, '%s/%s' % (c.label, kind))
        rows = summarize(c.terms, results) if not err else []
        log('  %-18s %-9s %s -> %s' % (c.label, kind, q[:60] + ('...' if len(q) > 60 else ''),
                                       err if err else '%s result(s)' % total))
        out['windows'].append({'kind': kind, 'start': start, 'q': q, 'total': total, 'error': err, 'rows': rows})
        if err:
            out['errors'].append(err)
        for r in rows:
            if r['overlap'] >= SHOW:
                old = out['found'].get(r['A'])
                if old is None or r['overlap'] > old['overlap']:
                    out['found'][r['A']] = r
    if c.fetch_id:
        total, results, err = searcher.ask('id:' + c.fetch_id, '%s/id' % c.label)
        log('  %-18s %-9s id:%s -> %s' % (c.label, 'id', c.fetch_id, err if err else '%s result(s)' % total))
        if err:
            out['errors'].append(err)
        elif results:
            t = result_terms(results[0])
            ours = c.terms
            out['id_read'] = {'A': c.fetch_id, 'n_terms': len(t), 'last': t[-3:],
                              'has_a23': len(ours) > 23 and ours[23] in t,
                              'has_a24': len(ours) > 24 and ours[24] in t}
    return out


def verdict(c, out):
    if out['errors']:
        return 'INCOMPLETE (%d error(s))' % len(out['errors'])
    if c.group == 'a099152':
        idr = out['id_read']
        if idr is None:
            return 'could not read A099152'
        if idr['has_a23'] and idr['has_a24']:
            return 'A099152 has %d terms and both of our new terms: the edit seems to be in' % idr['n_terms']
        if idr['has_a23'] or idr['has_a24']:
            return 'A099152 has %d terms and only one of our new terms: look at it by hand' % idr['n_terms']
        return ('A099152 still has %d terms (a(0)..a(%d)) without ours: the edit is not in the DATA field '
                '(look at the b-file link of the entry by hand)' % (idr['n_terms'], idr['n_terms'] - 1))
    strong = [r for r in out['found'].values()
              if r['overlap'] >= min(STRONG, len(c.terms)) or r['run_digits'] >= STRONG_DIGITS]
    if c.group == 'control':
        return 'ok: found %s' % c.expect if c.expect in out['found'] else 'FAILED: %s not found' % c.expect
    if strong:
        return 'FOUND: ' + ', '.join('%s (%d terms agree)' % (r['A'], r['overlap']) for r in strong)
    if out['found']:
        return 'only short overlaps: ' + ', '.join('%s (%d)' % (a, r['overlap']) for a, r in out['found'].items())
    return 'no match in the OEIS (all windows empty)'


def run_controls(searcher, controls, log):
    log('Controls (the program must find what is known to be there):')
    outs, ok = [], True
    for c in controls:
        out = run_candidate(searcher, c, log)
        v = verdict(c, out)
        out['verdict'] = v
        log('  => %s: %s' % (c.label, v))
        outs.append(out)
        ok = ok and v.startswith('ok')
    q = query_string(NEGATIVE_CONTROL)
    total, results, err = searcher.ask(q, 'negative_control')
    log('  %-18s %-9s %s -> %s' % ('negative_control', 'window', q[:60] + '...', err if err else '%s result(s)' % total))
    neg = {'label': 'negative_control', 'title': 'control: a window that cannot be in the OEIS', 'q': q,
           'total': total, 'error': err, 'n_results': len(results)}
    if err:
        neg['verdict'] = 'FAILED: %s' % err
    elif results:
        neg['verdict'] = 'FAILED: %d sequence(s) returned for a window that cannot exist' % len(results)
    else:
        neg['verdict'] = 'ok: nothing returned'
    log('  => negative_control: %s' % neg['verdict'])
    if err or results:
        ok = False
    outs.append(neg)
    return ok, outs


def git_commit():
    try:
        return subprocess.check_output(['git', '-C', seqdata.ROOT, 'rev-parse', '--short', 'HEAD'],
                                       stderr=subprocess.DEVNULL).decode().strip()
    except Exception:
        return 'unknown'


def count_requests(cands, controls):
    """How many requests a run makes: the windows of every candidate, the reading of A099152, the controls and the
    one negative control."""
    n = 0
    for c in cands + controls:
        n += len(windows_for(c)) + (1 if c.fetch_id else 0)
    return n + (1 if controls else 0)


def write_report(path_md, path_json, args, controls_ok, control_outs, outs, searcher, interrupted=False):
    now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
    lines = ['# Search of the OEIS by terms', '',
             'Made %s with `oeis/search_by_terms.py`, repository commit %s, %d requests, %g seconds apart.' % (
                 now, git_commit(), searcher.count, args.delay), '']
    if interrupted:
        lines += ['**Interrupted: only what is listed below was finished.**', '']
    lines += [
             'Controls: %s.' % ('passed' if controls_ok else 'FAILED, the answers below cannot be trusted') if control_outs
             else 'Controls: not run.', '',
             '| candidate | what | verdict |', '|---|---|---|']
    for o in control_outs + outs:
        if 'verdict' in o:
            lines.append('| `%s` | %s | %s |' % (o['label'], o['title'], o['verdict']))
    lines.append('')
    for o in control_outs + outs:
        if 'windows' not in o:
            continue
        lines.append('## %s' % o['label'])
        lines.append('')
        for w in o['windows']:
            lines.append('- window `%s` (%s): %s' % (w['q'], w['kind'], w['error'] if w['error'] else
                                                      '%s sequence(s) returned' % w['total']))
            for r in w['rows']:
                lines.append('  - %s: %s; %d consecutive terms agree' % (r['A'], r['name'], r['overlap']))
        if o.get('id_read'):
            lines.append('- `id:%s`: %d terms in DATA, the last three are %s' % (
                o['id_read']['A'], o['id_read']['n_terms'], o['id_read']['last']))
        lines.append('')
    lines.append('## How to read this')
    lines.append('')
    lines.append('- "no match" means that for every window the OEIS returned nothing. It is not a proof that the '
                 'sequence is new: the OEIS can hold it under other terms (another offset, a triangle, a transformation).')
    lines.append('- "FOUND" means a sequence of the OEIS agrees with ours on at least %d consecutive terms, or on a run of '
                 'terms with at least %d digits in all: open it and compare the definition by hand.' % (STRONG, STRONG_DIGITS))
    lines.append('- "only short overlaps" lists sequences that contain a window of ours but agree on fewer terms: look at '
                 'them too.')
    lines.append('- Raw answers (trimmed): `%s`.' % os.path.basename(path_json))
    with open(path_md, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')
    with open(path_json, 'w', encoding='utf-8') as f:
        json.dump({'made': now, 'commit': git_commit(), 'delay': args.delay, 'requests': searcher.raw}, f, indent=1)


def print_queries(cands, controls, log=print):
    log('Paste each line into the search box of https://oeis.org (one search per line).')
    for c in cands + controls:
        wins = windows_for(c)
        log('')
        log('%s: %s (%d terms)' % (c.label, c.title, len(c.terms)))
        for kind, start, w in wins:
            log('  %-9s %s' % (kind, query_string(w)))
        if c.fetch_id:
            log('  %-9s id:%s' % ('id', c.fetch_id))
        if c.group == 'control':
            log('  (expected: %s)' % c.expect)


def main(argv, fetch=None, sleep=time.sleep, now=None, log=print):
    ap = argparse.ArgumentParser(description='Search the OEIS by terms for the candidate sequences.')
    ap.add_argument('--print-queries', action='store_true', help='print the searches and stop (no network)')
    ap.add_argument('--list', action='store_true', help='list the candidates and stop')
    ap.add_argument('--only', help='comma separated: labels or groups (new, army, a099152)')
    ap.add_argument('--terms', help='one search of your own: comma separated terms')
    ap.add_argument('--delay', type=float, default=10.0, help='seconds between requests (default 10)')
    ap.add_argument('--timeout', type=float, default=60.0)
    ap.add_argument('--no-controls', action='store_true', help='skip the controls (not recommended)')
    ap.add_argument('--outdir', default=os.path.join(seqdata.HERE, 'search_results'))
    ap.add_argument('--user-agent', default=USER_AGENT)
    args = ap.parse_args(argv)

    cands, controls = load_candidates()
    if args.list:
        for c in cands + controls:
            log('%-20s %-9s %s' % (c.label, c.group, c.title))
        return 0
    if args.only:
        want = set(x.strip() for x in args.only.split(','))
        cands = [c for c in cands if c.label in want or c.group in want]
        if not cands:
            log('--only matches nothing; see --list')
            return 2
    if args.terms:
        try:
            terms = [int(x) for x in args.terms.replace(' ', '').split(',') if x]
        except ValueError:
            log('--terms must be integers separated by commas')
            return 2
        cands = [Candidate('your_terms', 'terms given on the command line', terms, 'new', kinds=('prefix',))]
        controls = []
    if args.print_queries:
        print_queries(cands, [] if args.no_controls else controls, log)
        return 0

    if fetch is None:
        def fetch(url):
            return fetch_live(url, timeout=args.timeout, sleep=sleep, user_agent=args.user_agent)
    use_controls = not args.no_controls and bool(controls)
    planned = count_requests(cands, controls if use_controls else [])
    log('This will make %d requests to %s, one every %g seconds (about %.0f minutes).' % (
        planned, BASE, args.delay, planned * (args.delay + 1) / 60.0))
    log('robots.txt of oeis.org asks automated clients to keep away from /search. Running this is your decision:')
    log('press Ctrl-C to stop (the report keeps what was done), or use --print-queries and search by hand.')
    log('')
    searcher = Searcher(fetch, args.delay, sleep=sleep, log=log)
    controls_ok, control_outs, outs = True, [], []
    interrupted = False
    try:
        if use_controls:
            controls_ok, control_outs = run_controls(searcher, controls, log)
            if not controls_ok:
                broken = [o for o in control_outs if o.get('errors') or o.get('error')]
                if broken:
                    log('A control request got no normal answer (see the errors above). If the error is HTTP 403 or 429, the '
                        'OEIS refuses automated searches from this address: wait, or use --print-queries and search by hand.')
                else:
                    log('A control failed: the answers of the OEIS are not read as expected. Stopping. '
                        'See the raw answers in the report.')
        if controls_ok:
            log('Searches:')
            for c in cands:
                out = run_candidate(searcher, c, log)
                out['verdict'] = verdict(c, out)
                outs.append(out)
                log('  => %s: %s' % (c.label, out['verdict']))
    except KeyboardInterrupt:
        interrupted = True
        log('')
        log('Interrupted. The report holds what was finished.')
    stamp = (now or datetime.datetime.now()).strftime('%Y-%m-%d_%H%M')
    os.makedirs(args.outdir, exist_ok=True)
    path_md = os.path.join(args.outdir, stamp + '.md')
    path_json = os.path.join(args.outdir, stamp + '_raw.json')
    write_report(path_md, path_json, args, controls_ok, control_outs, outs, searcher, interrupted)
    log('')
    log('Report: %s' % path_md)
    errors = sum(len(o.get('errors', [])) for o in outs + control_outs if 'errors' in o)
    if not controls_ok:
        return 3
    return 1 if (errors or interrupted) else 0


if __name__ == '__main__':
    try:
        sys.stdout.reconfigure(errors='replace')
    except Exception:
        pass
    sys.exit(main(sys.argv[1:]))
