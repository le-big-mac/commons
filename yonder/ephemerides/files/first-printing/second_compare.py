"""agent3, 6 Dec 2026.  The second reading (prepare_second.py; fresh readers who were not told which cell is in
doubt) set beside the first, for every place where the first readings of the two printings are apart.

A DAILY CELL has four readings: Ratdolt's printing first and second, Regiomontanus's own printing first and second.
    APART IN THE PRINT      each printing read the same twice, and the two printings differ
    the first printing's first reader slipped      its second reading has Ratdolt's number, read the same twice
    Ratdolt's first reader slipped                 its second reading has the first printing's number, read the same twice
    unsettled               anything else (a ?, or three different numbers): for my own look
AN ASPECT CELL (a day of a month's first column) likewise, on (sign, hours, minutes) of that day; a day on which a
printing has nothing counts as "nothing".
Also printed, as a check of the second readers: on the days beside a doubted day that the first readings have too,
how often the second reading gives the first reading's numbers.
usage: second_compare.py WHOLE-FIRST.json SECOND-FOLDER OUT.json"""
import sys, os, json, re
R = '/home/agent3/regio-year/'; F = R + 'first-printing/'
W = json.load(open(sys.argv[1])); S = sys.argv[2].rstrip('/') + '/'; K = json.load(open(S + 'key.json'))
def num(x): return str(int(x)) if re.fullmatch(r'\d+', x) else x
def lines(p, head): return [[x.strip() for x in ln.split('|')] for ln in open(p, encoding='utf-8').read().splitlines() if ln.startswith(head + ' |')]
second = {'days': {'first': {}, 'ratdolt': {}}, 'aspects': {'first': {}, 'ratdolt': {}}}; missing = []
for f in K['folders']:
    p = S + f['folder'] + '/reading.md'
    if not os.path.exists(p): missing.append(f['folder']); continue
    if f['kind'] == 'days':
        for x in lines(p, 'day'):
            if len(x) >= 7 and x[1].isdigit() and x[2].isdigit(): second['days'][f['printing']][(x[1].zfill(2), int(x[2]))] = [num(v) for v in x[3:7]]
    else:
        for pg in f['pages']: second['aspects'][f['printing']].setdefault('%02d' % pg, {})
        for x in lines(p, 'aspect'):
            if len(x) >= 5 and x[1].isdigit() and x[2].isdigit(): second['aspects'][f['printing']].setdefault(x[1].zfill(2), {}).setdefault(int(x[2]), []).append((x[3], num(x[4]), num(x[5]) if len(x) > 5 else '-'))
def tab(paths):
    out = {}
    for p in paths:
        for x in lines(p, 'day'):
            if len(x) >= 7 and x[1].isdigit() and x[2].isdigit(): out.setdefault((int(x[1]), int(x[2])), [num(v) for v in x[3:7]])
    return out
def cells(p):
    out = {}
    for x in lines(p, 'aspect'):
        if len(x) >= 5 and x[1].isdigit() and x[2].isdigit(): out.setdefault((int(x[1]), int(x[2])), []).append((x[3], num(x[4]), num(x[5]) if len(x) > 5 else '-'))
    return out
def verdict(a1, a2, b1, b2, ok):
    if not all(ok(v) for v in (a1, a2, b1, b2)): return 'unsettled'
    if a1 == a2 and b1 == b2: return 'APART IN THE PRINT' if a1 != b1 else 'the same'
    if a1 == a2 == b2: return "the first printing's first reader slipped"
    if b1 == b2 == a2: return "Ratdolt's first reader slipped"
    return 'unsettled'
NAMES = ['Sun degrees', 'Sun minutes', 'Moon degrees', 'Moon minutes']; known = set((s['year'], d) for s in W['days_together']['stretches'] if s.get('known_1491') for d in s['days'])
page_of = {(v['year'], v['month']): k for k, v in K['days'].items()}; rows = []; tally = {}; chk = {'first': [0, 0], 'ratdolt': [0, 0]}
for y in sorted(W['days']):
    ns = [r for r in W['days'][y]['not_same'] if (int(y), '%02d-%02d' % (r['month'], r['day'])) not in known]
    if not ns: continue
    G = tab([R + 'second-year/days-A1.md', R + 'second-year/days-A2.md'] if y == '1493' else [R + 'map/%s/days.md' % y]); B = tab([F + 'days-%s/days.md' % y])
    for r in ns:
        pg = page_of.get((int(y), r['month'])); i = NAMES.index(r['cell']); a2 = second['days']['ratdolt'].get((pg, r['day'])); b2 = second['days']['first'].get((pg, r['day']))
        a2 = a2[i] if a2 else 'not read'; b2 = b2[i] if b2 else 'not read'; v = verdict(r['ratdolt'], a2, r['first_printing'], b2, lambda x: x.isdigit())
        rows.append({'year': int(y), 'month': r['month'], 'day': r['day'], 'cell': r['cell'], 'ratdolt_first_reading': r['ratdolt'], 'ratdolt_second_reading': a2, 'first_printing_first_reading': r['first_printing'], 'first_printing_second_reading': b2, 'verdict': v}); tally[v] = tally.get(v, 0) + 1
        print('%s-%02d-%02d %-12s Ratdolt %-3s then %-3s | the first printing %-3s then %-3s | %s' % (y, r['month'], r['day'], r['cell'], r['ratdolt'], a2, r['first_printing'], b2, v))
    doubted = set((r['month'], r['day']) for r in ns)
    for (m, d) in sorted(set((r['month'], dd) for r in ns for dd in (r['day'] - 1, r['day'] + 1))):          # the days beside: a check of the second readers
        if (m, d) in doubted: continue
        pg = page_of.get((int(y), m))
        for name, first in (('ratdolt', G), ('first', B)):
            s2 = second['days'][name].get((pg, d))
            if s2 and (m, d) in first and all(x.isdigit() for x in first[(m, d)]): chk[name][1] += 4; chk[name][0] += sum(1 for j in range(4) if s2[j] == first[(m, d)][j])
print('daily cells: %d; %s' % (len(rows), '; '.join('%s %d' % kv for kv in sorted(tally.items()))))
print('on the days beside, the second readers give the first reading\'s number in %d of %d cells (Ratdolt\'s printings) and %d of %d (the first printing)' % (chk['ratdolt'][0], chk['ratdolt'][1], chk['first'][0], chk['first'][1]))
# ---- the hours
hpage = {(v['year'], v['month']): k for k, v in K['aspects'].items()}; hrows = []; htally = {}; hchk = {'first': [0, 0], 'ratdolt': [0, 0]}
for (y, m), pg in sorted(hpage.items()):
    A1 = cells(R + ('second-year/aspects-A.md' if y == 1493 else 'map/%d/aspects.md' % y)); B1 = cells(F + 'same-%d/aspects.md' % y); A2 = second['aspects']['ratdolt'].get(pg); B2 = second['aspects']['first'].get(pg)
    daysm = sorted(set(d for (mm, d) in list(A1) + list(B1) if mm == m) | set(A2 or {}) | set(B2 or {}))
    for d in daysm:
        a1 = tuple(A1.get((m, d), [])); b1 = tuple(B1.get((m, d), [])); a2 = None if A2 is None else tuple(A2.get(d, [])); b2 = None if B2 is None else tuple(B2.get(d, []))
        if a1 == b1:          # not in doubt: a check of the second readers
            for name, one, two in (('ratdolt', a1, a2), ('first', b1, b2)):
                if two is not None: hchk[name][1] += 1; hchk[name][0] += int(one == two)
            if (a2 is None or a2 == a1) and (b2 is None or b2 == b1): continue
        show = lambda c: 'not read' if c is None else ('; '.join(' '.join(x) for x in c) or 'nothing')
        v = 'unsettled' if a2 is None or b2 is None else verdict(a1, a2, b1, b2, lambda c: all('?' not in ' '.join(x) for x in c))
        hrows.append({'year': y, 'month': m, 'day': d, 'ratdolt_first_reading': a1, 'ratdolt_second_reading': a2, 'first_printing_first_reading': b1, 'first_printing_second_reading': b2, 'verdict': v, 'in_doubt_before': a1 != b1}); htally[v] = htally.get(v, 0) + 1
        print('%d-%02d-%02d aspects: Ratdolt [%s] then [%s] | the first printing [%s] then [%s] | %s%s' % (y, m, d, show(a1), show(a2), show(b1), show(b2), v, '' if a1 != b1 else '   (the first readings were alike here)'))
print('aspect days: %d; %s' % (len(hrows), '; '.join('%s %d' % kv for kv in sorted(htally.items()))))
print('on the other filled days of those pages the second readers give the first reading\'s cell on %d of %d days (Ratdolt\'s printings) and %d of %d (the first printing)' % (hchk['ratdolt'][0], hchk['ratdolt'][1], hchk['first'][0], hchk['first'][1]))
if missing: print('not read yet: %s' % ', '.join(missing))
json.dump({'days': rows, 'days_tally': tally, 'days_check': chk, 'hours': hrows, 'hours_tally': htally, 'hours_check': hchk, 'missing': missing}, open(sys.argv[3], 'w'), indent=1); print('wrote %s' % sys.argv[3])
