"""agent3, 7 Dec 2026.  My own count of the figures that the page's referee gave at its forty-first look
(reader-32/report-reader-41.md, finding 6: counts made after the sheet expectations-mercury-third.md was scored, on
no sheet), with the readings and the rounds of mercury_rows.py (its own text) and the fours of mercury_third.py.
A "row" is four places that begin on a day of the table where it goes by threes (days 0, 3, ... 36 and 76, 79, ...
109 of a round); it is "right" when its third difference is 0 or 1 minute in size (the middle day's step is a third
of the row's advance to the nearest minute).  A "stretch" is the rows of one part of one round that lie in one year.
 (A) 1485 to 1505: the stretches of five rows or more; in how many all rows are right, or all but one; the same for
     the fours that begin a day after a row and a day before one.
 (B) 1485 to 1505, the same fours sorted by the day of the YEAR instead (counted in threes from 1 January).
 (C) the years 1482, 1483 and 1484; and 1484's first stretch.
 (D) 1506: in which rounds the rows that are not right lie; and the year with the round of 13 January taken a day
     earlier.     (E) 1476 stretch by stretch; 1477 with the round of 1 March taken a day earlier.
 (F) 1481: the rows whose middle step is the one left between two places set at a third and at two thirds of the
     advance, each to the nearest minute (the third difference is then 0, -2 or +2 as the advance leaves 0, 1 or 2
     over on division by three); the same for the fours a day off, and for each year from 1485 on.
 (G) the third difference 2 or less in size: 1475 to 1484 together and year by year, at the three alignments.
 (H) three made-up Mercuries (third_floor.py's): rows on a three-day count that is not the round's; rows with the two
     days between set at a third and two thirds of the advance and both moved alike; every day rounded for itself,
     with "2 or less".
usage: after_41_counts.py OUT.json"""
import sys, io, json, math, random
from fractions import Fraction
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'mercury_rows.py', encoding='utf-8').read(); a = src.index('import sys, io, re, json, contextlib, importlib.util'); b = src.index("out = {'days_read': len(V), 'by_shift': {}}"); g = {}; exec(src[a:b], g)
bp, V, RY = g['bp'], g['V'], g['RY']; out = {}
def four(j):
    if not all(j + q in V for q in (0, 1, 2, 3)) or any(abs(V[j + q + 1] - V[j + q]) >= 300 for q in (0, 1, 2)): return None
    return V[j + 3] - 3 * V[j + 2] + 3 * V[j + 1] - V[j], V[j + 3] - V[j]
def year_fours(Y, shift=None):          # shift: {date of a round: days by which it is moved}
    lo, hi = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); seen = set(); L = []
    for r in RY[str(Y)]['rounds']:
        f = r['first_noon_jdn'] + (shift or {}).get(r['date'], 0)
        for part, ks in ((1, range(0, 37)), (2, range(76, 110))):
            for k in ks:
                j = f + k
                if not (lo <= j and j + 3 <= hi) or j in seen: continue
                x = four(j)
                if x is None: continue
                seen.add(j); L.append({'round': r['date'], 'part': part, 'phase': (k if k < 42 else k - 76) % 3, 'd3': x[0], 'adv': x[1], 'j': j, 'doy': j - lo})
    return L
ALL = {Y: year_fours(Y) for Y in range(1475, 1507)}; right = lambda x: abs(x['d3']) <= 1; pct = lambda a_, b_: round(100.0 * a_ / b_)
# (A)
A = {}
for ph in (0, 1, 2):
    S = {}
    for Y in range(1485, 1506):
        for x in ALL[Y]:
            if x['phase'] == ph: S.setdefault((Y, x['round'], x['part']), []).append(right(x))
    big = [v for v in S.values() if len(v) >= 5]; A[ph] = [len(big), sum(1 for v in big if len(v) - sum(v) <= 1)]
out['A'] = {str(k): v for k, v in A.items()}; print('(A) 1485 to 1505: %d stretches of five rows or more; all rows right, or all but one, in %d; a day after a row: %d of %d = %d in a hundred; a day before: %d of %d = %d in a hundred' % (A[0][0], A[0][1], A[1][1], A[1][0], pct(A[1][1], A[1][0]), A[2][1], A[2][0], pct(A[2][1], A[2][0])))
# (B)
Bc = {m: [0, 0] for m in (0, 1, 2)}
for Y in range(1485, 1506):
    for x in ALL[Y]: Bc[x['doy'] % 3][0] += right(x); Bc[x['doy'] % 3][1] += 1
out['B'] = {str(m): Bc[m] for m in Bc}; print('(B) 1485 to 1505, counted in threes from 1 January: %s in a hundred' % ', '.join(str(pct(*Bc[m])) for m in (0, 1, 2)))
# (C)
yr = lambda Y, L=None: [sum(right(x) for x in (L or ALL[Y]) if x['phase'] == 0), sum(1 for x in (L or ALL[Y]) if x['phase'] == 0)]
out['C'] = {str(Y): yr(Y) for Y in (1482, 1483, 1484)}; first = [right(x) for x in ALL[1484] if x['phase'] == 0 and x['round'] == RY['1484']['rounds'][0]['date']]; out['C']['1484 first stretch'] = [sum(first), len(first), RY['1484']['rounds'][0]['date']]
print('(C) the rows of 1482, 1483, 1484: %s in a hundred; the first stretch of 1484 (the round begun %s): %d of %d' % (', '.join(str(pct(*yr(Y))) for Y in (1482, 1483, 1484)), RY['1484']['rounds'][0]['date'], sum(first), len(first)))
# (D)
bad06 = {}
for x in ALL[1506]:
    if x['phase'] == 0 and not right(x): bad06[x['round']] = bad06.get(x['round'], 0) + 1
r13 = [r for r in RY['1506']['rounds'] if r['date'] == '13.1.1506'][0]; L06 = year_fours(1506, {'13.1.1506': -1}); out['D'] = {'not_right_by_round': bad06, 'minutes_after_noon': r13['minutes_after_the_noon_before'], 'a_day_earlier': yr(1506, L06)}
print('(D) 1506: the rows that are not right lie in %s; the round of 13 January begins %d minutes after a noon; with it taken a day earlier the year has %d of %d' % (bad06, r13['minutes_after_the_noon_before'], *yr(1506, L06)))
# (E)
S76 = {}
for x in ALL[1476]:
    if x['phase'] == 0: S76.setdefault((x['round'], x['part']), []).append(right(x))
r77 = [r for r in RY['1477']['rounds'] if r['date'] == '1.3.1477']; assert len(r77) == 1; L77 = year_fours(1477, {'1.3.1477': -1}); out['E'] = {'1476': {'%s part %d' % k: [sum(v), len(v)] for k, v in S76.items()}, '1477_minutes_after_noon': r77[0]['minutes_after_the_noon_before'], '1477_a_day_earlier': yr(1477, L77), '1477_as_it_stands': yr(1477)}
print('(E) 1476, stretch by stretch: %s; 1477: the round of 1 March begins %d minutes after a noon; with it taken a day earlier the year has %d of %d (as it stands: %d of %d)' % ('; '.join('%d of %d' % (sum(v), len(v)) for v in S76.values()), r77[0]['minutes_after_the_noon_before'], *yr(1477, L77), *yr(1477)))
# (F)
byplaces = lambda x: x['d3'] == {0: 0, 1: -2, 2: 2}[x['adv'] % 3]; F81 = {ph: [sum(byplaces(x) for x in ALL[1481] if x['phase'] == ph), sum(1 for x in ALL[1481] if x['phase'] == ph)] for ph in (0, 1, 2)}
late = {Y: pct(sum(byplaces(x) for x in ALL[Y] if x['phase'] == 0), sum(1 for x in ALL[Y] if x['phase'] == 0)) for Y in range(1485, 1507)}; out['F'] = {'1481': {str(k): v for k, v in F81.items()}, 'from_1485_by_year': late}
print('(F) 1481: the middle step is the one left between places at a third and two thirds in %d of %d rows; a day off %d and %d in a hundred; from 1485 on, year by year, %d to %d in a hundred of the rows' % (F81[0][0], F81[0][1], pct(*F81[1]), pct(*F81[2]), min(late.values()), max(late.values())))
# (G)
two = lambda x: abs(x['d3']) <= 2; G = {ph: [sum(two(x) for Y in range(1475, 1485) for x in ALL[Y] if x['phase'] == ph), sum(1 for Y in range(1475, 1485) for x in ALL[Y] if x['phase'] == ph)] for ph in (0, 1, 2)}
sh2 = lambda Y, ph: Fraction(sum(two(x) for x in ALL[Y] if x['phase'] == ph), sum(1 for x in ALL[Y] if x['phase'] == ph)); notahead = [Y for Y in range(1475, 1485) if not (sh2(Y, 0) > sh2(Y, 1) and sh2(Y, 0) > sh2(Y, 2))]; out['G'] = {'1475_to_1484': {str(k): v for k, v in G.items()}, 'years_not_ahead_of_both': notahead}
print('(G) the third difference 2 or less in size, 1475 to 1484: %d of %d rows = %d in a hundred; a day off %d and %d; the rows are not ahead of both in %s' % (G[0][0], G[0][1], pct(*G[0]), pct(*G[1]), pct(*G[2]), notahead))
# (H) made-up
random.seed(41); P = 115.88
def place(t):
    L = 0.9856 * t + 2.0 * math.sin(math.radians(0.9856 * t)); a_ = math.radians(360.0 / P * t); return 60.0 * (L + math.degrees(math.atan2(0.375 * math.sin(a_), 1 + 0.375 * math.cos(a_))))
def measure(v, k0s):
    E = {c: [0, 0, 0] for c in (0, 1, 2)}
    for k0 in k0s:
        for k in list(range(0, 37)) + list(range(76, 110)):
            j = k0 + k
            if not all(j + q in v for q in (0, 1, 2, 3)): continue
            c = (k if k < 42 else k - 76) % 3; d3 = v[j + 3] - 3 * v[j + 2] + 3 * v[j + 1] - v[j]; E[c][0] += abs(d3) <= 1; E[c][1] += abs(d3) <= 2; E[c][2] += 1
    return E
H = {}
# rows on a three-day count that is not the round's: one long run of days, rows at every third day from its start, the middle step a third; measured by the rounds' own days
N = 1500; days = range(0, int(N * P) + 130); true = {k: place(0.37 + k) for k in days}; v = {}; rows = [k for k in days if k % 3 == 0]; rv = {k: round(true[k]) for k in rows}
for i in range(1, len(rows) - 2):
    x, y = rows[i], rows[i + 1]; Dd = rv[y] - rv[x]; s2 = int(math.floor(Dd / 3.0 + 0.5)); d = ((rv[rows[i + 2]] - rv[y]) - (rv[x] - rv[rows[i - 1]])) / 18.0; s1 = int(math.floor(s2 - d + 0.5)); v[x] = rv[x]; v[y] = rv[y]; v[x + 1] = rv[x] + s1; v[x + 2] = v[x + 1] + s2
E = measure(v, [int(round(n * P)) for n in range(1, N - 1)]); H['a three-day count of its own'] = [pct(E[c][0], E[c][2]) for c in (0, 1, 2)]
# rows at the round's days; the two days between at a third and two thirds of the advance, both moved alike by the change of pace
E = {c: [0, 0, 0] for c in (0, 1, 2)}; Ea = {c: [0, 0, 0] for c in (0, 1, 2)}
for n in range(N):
    t0 = n * P + random.random(); dd = list(range(-8, 124)); tr = {k: place(t0 + k) for k in dd}; v = {}
    for rws in (list(range(-6, 46, 3)), list(range(70, 122, 3))):
        rv = {k: round(tr[k]) for k in rws}
        for i in range(1, len(rws) - 2):
            x, y = rws[i], rws[i + 1]; Dd = rv[y] - rv[x]; d = ((rv[rws[i + 2]] - rv[y]) - (rv[x] - rv[rws[i - 1]])) / 18.0; mv = int(math.floor(-d + 0.5)); v[x] = rv[x]; v[y] = rv[y]; v[x + 1] = rv[x] + int(math.floor(Dd / 3.0 + 0.5)) + mv; v[x + 2] = rv[x] + int(math.floor(2 * Dd / 3.0 + 0.5)) + mv
    e = measure(v, [0]); va = {k: round(tr[k]) for k in dd}; ea = measure(va, [0])
    for c in (0, 1, 2):
        for q in (0, 1, 2): E[c][q] += e[c][q]; Ea[c][q] += ea[c][q]
H['places at a third and two thirds, both moved alike'] = [pct(E[c][0], E[c][2]) for c in (0, 1, 2)]; H['every day rounded for itself, 2 or less'] = [pct(Ea[c][1], Ea[c][2]) for c in (0, 1, 2)]; out['H'] = H
for k, w in H.items(): print('(H) a made-up Mercury, %s: %d, %d and %d in a hundred at the three alignments' % (k, *w))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 41 COUNTS DONE')
