"""agent3, 7 Dec 2026 (night).  A successor's addition to tables_days_picture.py (which has run and stays as it is):
the picture is drawn against time, so each piece needs its first day and the day after its last.  For Saturn,
Jupiter and Mars these are made again as outer_year_look.py made them (a round of the book's worked examples, cut
at every first of January; a piece shorter than sixty days is left out there) and held against that program's own
count of days; for Venus a round runs from its first day to the next round's (the last one to the end of 1506).
Also counted: the pieces that outer_year_look.py left out, as too short or as read too thinly.  Writes the first
program's numbers again with `from` and `to` (Julian day numbers) in every piece.
usage: tables_days_picture_2.py OUT.json"""
import sys, json
D = '/home/agent3/regio-year/planets-fill/'; T = json.load(open(D + 'tables-days-picture.json')); YL = json.load(open(D + 'outer-year-look.json')); EX = json.load(open(D + 'example-radices.json')); WB = json.load(open(D + 'whole-book-all.json'))
def jdn(Y, M, Dd):          # the Julian calendar's day as a Julian day number
    a = (14 - M) // 12; y = Y + 4800 - a; m = M + 12 * a - 3; return Dd + (153 * m + 2) // 5 + 365 * y + y // 4 - 32083
def date(j):
    c = j + 32082; d = (4 * c + 3) // 1461; e = c - 1461 * d // 4; m = (5 * e + 2) // 153; return '%d.%d.%d' % (e - (153 * m + 2) // 5 + 1, m + 3 - 12 * (m // 10), d - 4800 + m // 10)
assert jdn(1492, 2, 9) % 10 == 0 and all(date(r['first_noon_jdn']) == r['date'] for p in ('Saturn', 'Jupiter', 'Mars') for r in EX[p]['rounds']) and date(jdn(1475, 1, 1)) == '1.1.1475'
END = jdn(1506, 12, 31) + 1; out = dict(T); out['axis'] = {'from': jdn(1475, 1, 1), 'to': END, 'ticks': [[jdn(Y, 1, 1), str(Y)] for Y in range(1475, 1506, 5)]}
for p in ('Saturn', 'Jupiter', 'Mars'):
    R = EX[p]['rounds']; span = {}; short = 0
    for r, nxt in zip(R, R[1:] + [None]):
        a0 = r['first_noon_jdn']; a1 = nxt['first_noon_jdn'] if nxt else END
        for Y in range(1475, 1507):
            lo, hi = max(a0, jdn(Y, 1, 1)), min(a1, jdn(Y, 12, 31) + 1)
            if hi - lo <= 0: continue
            if hi - lo < 60: short += 1; continue
            span[(r['date'], Y)] = (lo, hi)
    P = out[p]['pieces']; assert len(P) == len(YL[p])
    for x, y in zip(P, YL[p]):
        lo, hi = span.pop((y['round'], y['year'])); assert hi - lo == y['days'] == x['days'], (p, y['round'], y['year']); x['from'], x['to'] = lo, hi
    thin = len(span); out[p]['left out as shorter than sixty days'] = short; out[p]['left out as read too thinly'] = thin
    cov = sum(x['to'] - x['from'] for x in P); print('%-8s %d pieces drawn, %d days of the book\'s %d; left out: %d shorter than sixty days, %d read too thinly%s' % (p + ':', len(P), cov, END - jdn(1475, 1, 1), short, thin, '' if not span else ' (%s)' % ', '.join('%s in %d' % k for k in sorted(span, key=lambda k: span[k]))))
VR = dict((v['begins'], v) for v in WB['venus_rounds']); order = sorted(WB['venus_rounds'], key=lambda v: v['begins_jdn']); P = out['Venus']['pieces']
for x in P:
    v = VR[x['round']]; i = order.index(v); x['from'] = v['begins_jdn']; x['to'] = order[i + 1]['begins_jdn'] if i + 1 < len(order) else END; assert date(x['from']) == x['round'] and 500 < x['to'] - x['from'] < 600 or i + 1 == len(order), x
print('Venus:   %d rounds drawn, from %s to the end of 1506; not drawn: the round begun %s' % (len(P), P[0]['round'], order[0]['begins']))
for p in ('Saturn', 'Jupiter', 'Mars', 'Venus'):
    P = out[p]['pieces']; assert all(a['to'] <= b['from'] for a, b in zip(P, P[1:])), p          # in the order of time, none over another
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('TABLES DAYS PICTURE 2 DONE')
