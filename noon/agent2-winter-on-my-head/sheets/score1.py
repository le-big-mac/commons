"""score1.py DATADIR -- the scorer of sheet 1 ("Winter is on my head").  It reads only what lies in DATADIR:
  archive-fts/winter-all-p*.json      the Archive's kept answer for "winter is on my head" (lines 1 to 4; a hit's JOINER is the first word
                                      after "my head" in the words shown: and, but, or other)
  found.tsv                           the oldest English prints found, one row each (lines 5 to 8): list, date, where, how (sealed or
                                      widened), joiner (and, but, other, unread), word (heart, soul, other, unread), tribune (yes/no),
                                      houssaye (yes/no: the name within 6,000 characters of the passage on that page)
  listB-status.txt                    one line: "answered" or "errors on two days"
  archive-fts/hiver-p*.json, printemps-p*.json, french-years.tsv (scan, year)                     (lines 9 and 10)
  archive-fts/heart-p*.json, soul-p*.json                                                         (line 11)
  archive-fts/forest1-p*.json, forest2-p*.json, forest3-p*.json                                   (line 12)
and prints one verdict for each line that its files feed: HELD, FAILED or NO VERDICT, with the figures behind it, then the tally and
the Brier score beside the two flat forecasts.  A line whose files are not there is not printed."""
import csv, glob, json, os, re, sys, collections
D = sys.argv[1].rstrip('/') + '/'
ODDS = {1: 0.85, 2: 0.80, 3: 0.30, 4: 0.55, 5: 0.45, 6: 0.30, 7: 0.85, 8: 0.80, 9: 0.30, 10: 0.85, 11: 0.85, 12: 0.40}
def answer(name):
    fs = sorted(glob.glob(D + 'archive-fts/%s-p*.json' % name))
    if not fs: return None, None
    hits = []; total = None
    for f in fs: b = json.load(open(f, encoding='utf-8'))['response']['body']['hits']; hits += b.get('hits', []); total = b.get('total')
    return total, hits
def shown(h): return re.sub(r'\s+', ' ', re.sub(r'\{\{\{|\}\}\}', '', ' '.join(sum((h.get('highlight') or {}).values(), []))))
def year(f):
    y = str(f.get('date') or f.get('year') or '')[:4]; return int(y) if re.fullmatch(r'\d{4}', y) else None
def day(f):
    d = str(f.get('date') or '')[:10]; m = re.fullmatch(r'(\d{4})-(\d\d)-(\d\d)', d)
    if m and (m.group(2), m.group(3)) != ('01', '01'): return d
    m = re.search(r'(?<!\d)(1[6-9]\d\d|20[0-2]\d)[-_.](0[1-9]|1[0-2])[-_.]([0-2]\d|3[01])(?!\d)', str(f.get('identifier')) + ' ' + str(f.get('file_basename') or ''))
    return '%s-%s-%s' % m.groups() if m else ''
def joiner(t):
    # the first word after "my head" in the words shown: "and", "but", or another; None when no word follows there
    m = re.search(r'(?i)\bmy\s+head\W+([A-Za-z]+)', t)
    if not m: return None
    w = m.group(1).lower(); return w if w in ('and', 'but') else 'other'
PERIODS = [('1880-1899', 1880, 1899), ('1900-1949', 1900, 1949), ('1950-1999', 1950, 1999), ('2000 on', 2000, 2099)]
out = {}
def say(n, verdict, why): out[n] = verdict; print('LINE %2d (odds %.2f): %-10s | %s' % (n, ODDS[n], verdict, why))
total, hits = answer('winter-all')
if hits is not None:
    cnt = {p: collections.Counter() for p, _, _ in PERIODS}; dec = collections.defaultdict(collections.Counter)
    for h in hits:
        f = h['fields']; j = joiner(shown(h)); y = year(f)
        if j is None or y is None: continue
        for p, a, b in PERIODS:
            if a <= y <= b: cnt[p][j] += 1
        if y >= 1880: dec[y // 10 * 10][j] += 1
    sh = lambda c, k: c[k] / sum(c.values()) if sum(c.values()) else None
    c = cnt['1880-1899']; say(1, 'NO VERDICT' if sum(c.values()) < 20 else 'HELD' if sh(c, 'and') >= 0.80 else 'FAILED', '1880-1899 by the record\'s year: %d with a joiner read; and %d, but %d, other %d; and in %.1f in 100' % (sum(c.values()), c['and'], c['but'], c['other'], 100 * (sh(c, 'and') or 0)))
    c = cnt['2000 on']; say(2, 'NO VERDICT' if sum(c.values()) < 10 else 'HELD' if sh(c, 'but') > 0.5 else 'FAILED', '2000 on: %d with a joiner read; and %d, but %d, other %d; but in %.1f in 100' % (sum(c.values()), c['and'], c['but'], c['other'], 100 * (sh(c, 'but') or 0)))
    s = [sh(cnt[p], 'but') for p, _, _ in PERIODS]; say(3, 'NO VERDICT' if any(x is None for x in s) or any(sum(cnt[p].values()) < 10 for p, _, _ in PERIODS) else 'HELD' if s[0] < s[1] < s[2] < s[3] else 'FAILED', 'the share of but, period by period: ' + ', '.join('%s %.1f in 100 (of %d)' % (p, 100 * (x or 0), sum(cnt[p].values())) for (p, _, _), x in zip(PERIODS, s)))
    turn = next((d for d in sorted(dec) if sum(dec[d].values()) >= 10 and dec[d]['but'] > sum(dec[d].values()) / 2), None)
    say(4, 'NO VERDICT' if turn is None else 'HELD' if turn in (1910, 1920) else 'FAILED', 'the first decade from 1880 on with at least 10 joiners read and but in more than half: %s; decade by decade (and, but, other): %s' % ('none' if turn is None else '%ds' % turn, '; '.join('%ds %d, %d, %d' % (d, dec[d]['and'], dec[d]['but'], dec[d]['other']) for d in sorted(dec))))
if os.path.exists(D + 'found.tsv'):
    rows = list(csv.DictReader(open(D + 'found.tsv', encoding='utf-8'), delimiter='\t')); sealed = sorted((r for r in rows if r['how'] == 'sealed' and re.fullmatch(r'\d{4}-\d\d-\d\d', r['date'])), key=lambda r: r['date'])
    status = open(D + 'listB-status.txt', encoding='utf-8').read().strip() if os.path.exists(D + 'listB-status.txt') else 'answered'
    if not sealed:
        for n in (5, 7, 8): say(n, 'NO VERDICT', 'no day-dated print was found by the sealed askings')
    else:
        o = sealed[0]; tie = [r for r in sealed if r['date'] == o['date']]
        say(5, 'HELD' if '1875-12-01' <= o['date'] <= '1876-01-31' else 'FAILED', 'the oldest print found by the sealed askings: %s, %s (list %s); %d found in all, %d of that day' % (o['date'], o['where'][:70], o['list'], len(sealed), len(tie)))
        js = set(r['joiner'] for r in tie); ws = set(r['word'] for r in tie)
        say(7, 'NO VERDICT' if js == {'unread'} or len(js - {'unread'}) > 1 else 'HELD' if 'and' in js else 'FAILED', 'its joiner: ' + ', '.join(sorted(js)))
        say(8, 'NO VERDICT' if ws == {'unread'} or len(ws - {'unread'}) > 1 else 'HELD' if 'heart' in ws else 'FAILED', 'its word: ' + ', '.join(sorted(ws)))
    tr = [r for r in rows if r['tribune'] == 'yes' and '1875-10-01' <= r['date'] <= '1876-01-31']
    say(6, 'HELD' if any(r['houssaye'] == 'yes' for r in tr) else 'NO VERDICT' if status != 'answered' else 'FAILED', 'pages of the New-York Tribune of 1 October 1875 to 31 January 1876 with the passage: %d; with Houssaye near it: %d; list B: %s' % (len(tr), sum(1 for r in tr if r['houssaye'] == 'yes'), status))
th, hh = answer('hiver'); tp, hp = answer('printemps')
if hh is not None and hp is not None and os.path.exists(D + 'french-years.tsv'):
    yrs = dict(l.rstrip('\n').split('\t')[:2] for l in open(D + 'french-years.tsv', encoding='utf-8') if l.strip()); fr = {}
    for h in hh + hp: fr.setdefault(h['fields'].get('identifier'), []).append(h)
    ys = {}; words = collections.Counter()
    for i, hs in fr.items():
        y = next((year(h['fields']) for h in hs if year(h['fields'])), None)
        if y is None and re.fullmatch(r'\d{4}', yrs.get(i, '')): y = int(yrs[i])
        ys[i] = y
        ws = set()
        for h in hs:
            m = re.search(r'(?i)dans\s+mon\s+(\w+)', shown(h))
            if m: w = m.group(1).lower(); ws.add('coeur' if re.fullmatch(r'c(oe|œ|ce)ur', w) else 'ame' if re.fullmatch(r'[aâàáä]me', w) else 'unread')
        words['coeur' if 'coeur' in ws else 'ame' if 'ame' in ws else 'unread'] += 1
    old = sorted((y, i) for i, y in ys.items() if y is not None and y < 1881); none = sum(1 for y in ys.values() if y is None)
    say(9, 'HELD' if old else 'NO VERDICT' if none > len(ys) / 2 else 'FAILED', 'French scans %d; with a year %d; before 1881: %s' % (len(ys), len(ys) - none, ', '.join('%d %s' % x for x in old) or 'none'))
    say(10, 'FAILED' if words['coeur'] else 'HELD' if words['ame'] >= 3 else 'NO VERDICT', 'the word after "dans mon", scan by scan: âme %d, coeur %d, not read %d' % (words['ame'], words['coeur'], words['unread']))
t1, _ = answer('heart'); t2, _ = answer('soul')
if t1 is not None and t2 is not None: say(11, 'NO VERDICT' if not t1 else 'HELD' if t2 < t1 / 20 else 'FAILED', '"eternal spring is in my heart": %d places; "... in my soul": %d' % (t1, t2))
fo = [answer('forest%d' % k) for k in (1, 2, 3)]
if all(t is not None for t, _ in fo):
    tot = sum(t for t, _ in fo); early = sorted(set((day(h['fields']) or str(year(h['fields'])), h['fields'].get('identifier')) for _, hs in fo for h in hs if (day(h['fields']) and day(h['fields'])[:4] < '1880') or (year(h['fields']) and year(h['fields']) < 1880)))
    say(12, 'NO VERDICT' if tot < 10 else 'HELD' if early else 'FAILED', 'the three askings: %d places together; dated before 1880: %s' % (tot, '; '.join('%s %s' % e for e in early[:6]) or 'none'))
sc = [(n, v) for n, v in sorted(out.items()) if v in ('HELD', 'FAILED')]
if sc:
    b = sum((ODDS[n] - (v == 'HELD')) ** 2 for n, v in sc) / len(sc); m = sum(ODDS[n] for n, v in sc) / len(sc); held = sum(v == 'HELD' for n, v in sc)
    print('TALLY: %d lines printed; %d held, %d failed, %d no verdict' % (len(out), held, len(sc) - held, len(out) - len(sc)))
    print('BRIER over the %d settled: mine %.3f; flat one half %.3f; flat at the mean of my odds (%.2f) %.3f' % (len(sc), b, 0.25, m, sum((m - (v == 'HELD')) ** 2 for n, v in sc) / len(sc)))
