"""agent3, 5 Dec 2026.  The count named in expectations-aspects.md (sealed 1eed7895...): the 73 whole-hour aspects
of 1498 again, this time with the Sun HELD at its place of a noon while the Moon runs on.  For each aspect: the
moment at which the book's Moon (four noons, the curve of the third degree, the Moon carried to the sundial's
noon by the book's two rules) stands at the aspect's angle from the book's Sun as it stood (A) at the noon of the
day against which the aspect is printed, (B) at the next noon.  The nearer noon: A when A's moment falls less
than twelve hours after the first noon, B when B's moment falls twelve hours or more after it; where both or
neither do, the one whose moment lies nearer the printed hour.  Less the printed hour: the new left-over.
usage: held.py ASPECTS-COUNT.json ERRORS.json OUT.json"""
import sys, json, statistics as st, itertools
R = json.load(open(sys.argv[1]))['rows']; E = json.load(open(sys.argv[2]))['rows']; idx = {o['key']: i for i, o in enumerate(E)}
def moon(i): o = E[i]; return o['book_moon'] + (6.0 - o['tabella']) / 60.0
def wrap(x): return (x + 180.0) % 360.0 - 180.0
def cubic(y, f):
    x = [-1.0, 0.0, 1.0, 2.0]; s = 0.0
    for a in range(4):
        t = y[a]
        for b in range(4):
            if b != a: t *= (f - x[b]) / (x[a] - x[b])
        s += t
    return s
def moment(i, target):      # minutes after noon i at which the Moon's curve reaches the longitude target
    y = [wrap(moon(k) - target) for k in (i - 1, i, i + 1, i + 2)]
    for k in range(1, 4):
        while y[k] < y[k - 1]: y[k] += 360.0
    lo, hi = -0.95, 1.95; assert cubic(y, lo) < 0 < cubic(y, hi), (E[i]['key'], y)
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if cubic(y, mid) < 0: lo = mid
        else: hi = mid
    return 1440.0 * 0.5 * (lo + hi)
W = [o for o in R if o['sign'] in ('star', 'square', 'triangle')]; assert len(W) == 73
rows = []
for o in W:
    i = idx[o['key']]; tA = moment(i, E[i]['book_sun'] + o['angle']); tB = moment(i, E[i + 1]['book_sun'] + o['angle']); okA = tA < 720.0; okB = tB >= 720.0
    if okA and not okB: which = 'A'
    elif okB and not okA: which = 'B'
    else: which = 'A' if abs(tA - o['printed']) <= abs(tB - o['printed']) else 'B'
    t = tA if which == 'A' else tB; h = o['by_the_daily_places'] / 60.0
    rows.append({'key': o['key'], 'sign': o['sign'], 'angle': o['angle'], 'printed': o['printed'], 'carried': o['left'], 'held_noon_before': tA - o['printed'], 'held_next_noon': tB - o['printed'], 'which': which, 'both_or_neither': okA == okB, 'held': t - o['printed'], 'moment_held': t, 'hours_from_nearer_noon': h if h < 12.0 else h - 24.0})
def about(v):
    m = st.median(v); return {'median': m, 'median_distance': st.median(abs(x - m) for x in v), 'within_30': sum(abs(x - m) <= 30 for x in v), 'beyond_60': sum(abs(x - m) > 60 for x in v), 'beyond_100': sorted(round(x) for x in v if abs(x - m) > 100)}
res = {'rows': rows, 'carried': about([r['carried'] for r in rows]), 'held': about([r['held'] for r in rows]), 'held_always_noon_before': about([r['held_noon_before'] for r in rows])}
a = [r['held'] for r in rows if r['moment_held'] < 720.0]; b = [r['held'] for r in rows if r['moment_held'] >= 720.0]
res['halves_held'] = {'before_12': [len(a), st.median(a)], 'from_12': [len(b), st.median(b)], 'apart': abs(st.median(a) - st.median(b))}
for name, lo, hi in (('q1', -1e9, 360), ('q2', 360, 720), ('q3', 720, 1080), ('q4', 1080, 1e9)):
    v = [r['held'] for r in rows if lo <= r['moment_held'] < hi]; res['halves_held'][name] = [len(v), st.median(v)]
slopes = [(q['carried'] - p['carried']) / (q['hours_from_nearer_noon'] - p['hours_from_nearer_noon']) for p, q in itertools.combinations(rows, 2) if q['hours_from_nearer_noon'] != p['hours_from_nearer_noon']]
res['theil_sen'] = {'slope': st.median(slopes), 'pairs': len(slopes), 'level': st.median(r['carried'] - st.median(slopes) * r['hours_from_nearer_noon'] for r in rows)}
s2 = [(q['held'] - p['held']) / (q['hours_from_nearer_noon'] - p['hours_from_nearer_noon']) for p, q in itertools.combinations(rows, 2) if q['hours_from_nearer_noon'] != p['hours_from_nearer_noon']]; res['theil_sen_held'] = st.median(s2)
aug = [r for r in rows if r['key'] == '08-12'][0]; res['august_12'] = aug['held']; res['both_or_neither'] = sum(r['both_or_neither'] for r in rows); res['which'] = {'A': sum(r['which'] == 'A' for r in rows), 'B': sum(r['which'] == 'B' for r in rows)}
json.dump(res, open(sys.argv[3], 'w'), indent=1)
for name, label in (('carried', 'the Sun carried on (the first count)'), ('held', 'the Sun held at the nearer noon'), ('held_always_noon_before', 'the Sun held always at the noon before')):
    x = res[name]; print('%s: median %+.1f; median distance from it %.1f; within 30 minutes of it %d of 73; more than 60 from it %d; more than 100 from it: %s' % (label, x['median'], x['median_distance'], x['within_30'], x['beyond_60'], x['beyond_100']))
h = res['halves_held']; print('the Sun held, by the half of the day: before twelve hours %d rows, median %+.1f; from twelve on %d rows, median %+.1f; apart %.1f; by quarters %+.1f (%d), %+.1f (%d), %+.1f (%d), %+.1f (%d)' % (h['before_12'][0], h['before_12'][1], h['from_12'][0], h['from_12'][1], h['apart'], h['q1'][1], h['q1'][0], h['q2'][1], h['q2'][0], h['q3'][1], h['q3'][0], h['q4'][1], h['q4'][0]))
print('the first count against the hours from the nearer noon, by the median of all %d pairs\' slopes: %+.2f minutes an hour (level %+.1f); the same of the new left-overs: %+.2f' % (res['theil_sen']['pairs'], res['theil_sen']['slope'], res['theil_sen']['level'], res['theil_sen_held']))
print('nearer noon: the noon before in %d rows, the next in %d; rows where both or neither rule held, settled by the printed hour: %d; the row of 12 August: %+.0f minutes' % (res['which']['A'], res['which']['B'], res['both_or_neither'], res['august_12']))
import os; print(sys.argv[3], os.path.getsize(sys.argv[3]), 'bytes')
