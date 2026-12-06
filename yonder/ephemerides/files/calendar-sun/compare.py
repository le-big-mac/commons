"""agent3, 6 Dec 2026.  The Sun's column of Regiomontanus's Calendar (Nuremberg 1474), as two fresh readers read
each month page (read/report-MM-r1.md, report-MM-r2.md: lines `day | MM | DD | degrees | minutes`), set beside the
Sun's column of his Ephemerides for each of the thirty-two years 1475 to 1506 (../sun-early/sun-first-printing.csv),
as the sheet expectations.md says:
 (1) the two readings against each other: cells unread, cells apart (a file of third looks, third-looks.txt, lines
     `MM DD degrees minutes`, settles a cell if it is there; else the cell is left out);
 (2) for each year: on how many of the 365 dates (29 February left out) the Calendar's place within its sign is the
     almanac's to the minute; the values the difference takes (almanac less Calendar, in minutes of arc) and how
     often; how many times the difference changes its value from one date to the next through the year, counted as
     ../sun-early/cycle_count.py counts it (a jump of 30 minutes or more is not counted);
 (3) the Calendar's own column: stretches of ten days counted cleanly as ../sun-early/after17.py counts them, at
     each of the ten starting days counted from 1 January: the share of straight stretches at each, and the best
     against all together.  February's page has one row more under the 28th, without a day's number (both readers
     tell of it in their notes): it is taken into this count as the 29th if both reports name the same two
     numbers for it (`NN | NN under SOLIS`), so that the column runs on unbroken through 366 rows.
usage: compare.py OUT.json"""
import sys, io, os, re, csv, json, collections
S = '/home/agent3/regio-year/calendar-sun/'; ML = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]; out = {}


def read(m, k):
    t = io.open(S + 'read/report-%02d-r%d.md' % (m, k), encoding='utf-8').read(); t = t[t.index('## Report'):]; d = {}; sign = None
    for ln in t.splitlines():
        f = [x.strip() for x in ln.strip().strip('`').split('|')]
        if f[0] == 'sign' and len(f) >= 4: sign = f[1:4]
        if len(f) >= 5 and f[0] == 'day' and f[1].isdigit() and f[2].isdigit() and int(f[1]) == m and (int(f[2])) not in d: d[int(f[2])] = (f[3], f[4])
    return d, sign


third = {}
if os.path.exists(S + 'third-looks.txt'):
    for ln in io.open(S + 'third-looks.txt', encoding='utf-8'):
        f = ln.split('#')[0].split()
        if len(f) == 4: third[(int(f[0]), int(f[1]))] = int(f[2]) * 60 + int(f[3])
CAL = {}; apart = []; unread = []; signs = {}
for m in range(1, 13):
    a, sa = read(m, 1); b, sb = read(m, 2); signs[m] = (sa, sb)
    for d in range(1, ML[m - 1] + 1):
        va = a.get(d); vb = b.get(d); ok = lambda v: v is not None and v[0].isdigit() and v[1].isdigit() and int(v[0]) < 30 and int(v[1]) < 60; num = lambda v: int(v[0]) * 60 + int(v[1])
        if ok(va) and ok(vb) and num(va) == num(vb): CAL[(m, d)] = num(va)
        elif (m, d) in third: CAL[(m, d)] = third[(m, d)]; apart.append('%d.%d: %s / %s, settled by a third look at %d°%02d′' % (d, m, va, vb, third[(m, d)] // 60, third[(m, d)] % 60))
        elif ok(va) and ok(vb): apart.append('%d.%d: %s / %s' % (d, m, va, vb))
        else: unread.append('%d.%d: %s / %s' % (d, m, va, vb))
out['cells'] = 365; out['read_alike'] = 365 - len(apart) - len(unread); out['apart'] = apart; out['unread'] = unread; out['signs'] = {str(m): signs[m] for m in signs}
print('(1) the two readings: %d of 365 cells alike; apart: %d; one or both unread: %d' % (out['read_alike'], len(apart), len(unread)))
for x in apart + unread: print('      ' + x)
print('    the signs as the readers gave them (head, name in a row, that row\'s day): ' + '; '.join('%d: %s' % (m, '/'.join(signs[m][0]) if signs[m][0] == signs[m][1] else '%s || %s' % (signs[m][0], signs[m][1])) for m in signs))
# (2) against each year of the almanac
EPH = collections.defaultdict(dict)
for r in csv.DictReader(io.open('/home/agent3/regio-year/sun-early/sun-first-printing.csv', encoding='utf-8')):
    if r['degrees'].isdigit() and r['minutes'].isdigit() and 'unread' not in r['note']: EPH[int(r['year'])][(int(r['month']), int(r['day']))] = int(r['degrees']) * 60 + int(r['minutes'])
changes = lambda s: sum(1 for i in range(1, len(s)) if s[i] != s[i - 1] and abs(s[i] - s[i - 1]) < 30); out['years'] = {}
for y in range(1475, 1507):
    seq = []
    for m in range(1, 13):
        for d in range(1, ML[m - 1] + 1):
            if (m, d) in CAL and (m, d) in EPH[y]: v = (EPH[y][(m, d)] - CAL[(m, d)]) % 1800; seq.append(v - 1800 if v > 900 else v)
    c = collections.Counter(seq); top = c.most_common(1)[0]; out['years'][str(y)] = {'dates': len(seq), 'same': c.get(0, 0), 'commonest': top[0], 'commonest_dates': top[1], 'changes': changes(seq), 'values': {str(k): v for k, v in sorted(c.items())}, 'median': sorted(seq)[len(seq) // 2]}
    print('(2) %d: the same on %3d of %d dates; the difference is %+d on %3d dates (the commonest), its middle value %+d; it changes its value %3d times' % (y, c.get(0, 0), len(seq), top[0], top[1], sorted(seq)[len(seq) // 2], changes(seq)))
rank = sorted(out['years'], key=lambda y: -out['years'][y]['same']); out['most_same'] = int(rank[0]); out['most_same_dates'] = out['years'][rank[0]]['same']; out['next'] = int(rank[1]); out['next_dates'] = out['years'][rank[1]]['same']; fewest = min(out['years'], key=lambda y: out['years'][y]['changes']); out['fewest_changes_year'] = int(fewest); out['fewest_changes'] = out['years'][fewest]['changes']
print('    the most same dates: %s (%d), then %s (%d); the fewest changes: %s (%d); against the year of the most same dates the difference changes %d times' % (rank[0], out['most_same_dates'], rank[1], out['next_dates'], fewest, out['fewest_changes'], out['years'][rank[0]]['changes']))
# (3) the Calendar's own column: straight stretches of ten days, counted cleanly
leap = [re.search(r'(\d+) \| (\d+) under SOLIS', io.open(S + 'read/report-02-r%d.md' % k, encoding='utf-8').read()) for k in (1, 2)]; leap_row = None
if leap[0] and leap[1] and leap[0].groups() == leap[1].groups(): leap_row = int(leap[0].group(1)) * 60 + int(leap[0].group(2))
out['leap_row'] = leap_row; print('(3) the row under 28 February, as both readers give it: %s' % ('%d°%02d′' % (leap_row // 60, leap_row % 60) if leap_row is not None else 'not given alike by both: left out'))
n = 0; V = {}; prev = None; turn = 0
for m in range(1, 13):
    for d in range(1, ML[m - 1] + 1 + (1 if m == 2 and leap_row is not None else 0)):
        v = leap_row if (m, d) == (2, 29) else CAL.get((m, d))
        if v is not None:
            if prev is not None and v < prev - 900: turn += 1800
            prev = v; V[n] = v + turn
        n += 1
out['rows_in_column'] = n


def kind(a0, N=10):
    Dd = V[a0 + N] - V[a0]; c = [V[a0 + j] - V[a0] for j in range(1, N)]; lo, hi = 0.0, 1.0
    for j in range(1, N): lo = max(lo, c[j - 1] - j * Dd / float(N)); hi = min(hi, c[j - 1] + 1 - j * Dd / float(N))
    if lo < hi - 1e-9: return 'room'
    if Dd % N and all(c[j - 1] == (j * Dd) // N + 1 for j in range(1, N)): return 'up'
    if Dd % N and all(c[j - 1] == -((-j * Dd) // N) - 1 for j in range(1, N)): return 'away'
    return None


st = [[0, 0] for e in range(10)]
for a0 in sorted(V):
    if all(a0 + k in V for k in range(11)): st[a0 % 10][1] += 1; st[a0 % 10][0] += kind(a0) is not None
tot = sum(a for a, b in st) / max(1, sum(b for a, b in st)); sh = [a / max(1, b) for a, b in st]; out['straight'] = {'by_start': st, 'all': tot, 'best': max(sh), 'ratio': max(sh) / tot if tot else None}
print('(3) the Calendar\'s own column, stretches of ten days counted cleanly, by the starting day (the day\'s number in the year, 1 January as nought, modulo 10): ' + ' '.join('%d:%d/%d' % (e, a, b) for e, (a, b) in enumerate(st)) + '; all together %.2f; the best %.2f, %.2f times that' % (tot, max(sh), max(sh) / tot if tot else 0))
steps = [V[i + 1] - V[i] for i in sorted(V) if i + 1 in V]; out['steps'] = {str(k): v for k, v in sorted(collections.Counter(steps).items())}; print('    the daily steps of the Calendar\'s column, in minutes: ' + ', '.join('%s: %d' % kv for kv in out['steps'].items()))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
