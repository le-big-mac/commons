"""agent3, 7 Dec 2026.  More LOOKS at Mercury, on no sheet, after mercury_rounds_look.py showed that the small edge of
the tables' own days is no chance (from 1487 on they lead both neighbours in 46 of 62 rounds).  Where is it, and of
what kind?  (1) By the row at which a three-day interval of the table begins, for the rounds from 1487 on: how many
are straight at the tables' days, at the days moved by +1 and by -1.  (2) By the almanac's year, for the intervals
that begin at rows 9 to 21 and 91 to 103 (where straightness is neither sure nor impossible): the same three counts.
(3) By the hours before noon of the round's beginning, in four classes: the same.  (4) Within the three-day parts,
class by class (0 a row day, 1 the day after, 2 the day before the next row): on what share of days the daily step
is the same as the step before.     usage: mercury_where_look.py OUT.json"""
import sys, io, json
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'mercury_rows.py', encoding='utf-8').read(); a = src.index('import sys, io, re, json, contextlib, importlib.util'); b = src.index("out = {'days_read': len(V), 'by_shift': {}}"); g = {}; exec(src[a:b], g)
bp, V, RY, GRID, kind = g['bp'], g['V'], g['RY'], g['GRID'], g['kind']; starts = sorted({r['first_noon_jdn'] for y in RY.values() for r in y['rounds']}); cut = bp.jdn(1487, 1, 1); out = {}
T = {}
for f in starts:
    if f < cut: continue
    for s in (0, 1, -1):
        nodes = [(f + s + gg, gg) for gg in GRID]
        for (x, gx), (y, gy) in zip(nodes, nodes[1:]):
            if y - x == 3 and all(d in V for d in range(x, y + 1)): t = T.setdefault(gx, {0: [0, 0], 1: [0, 0], -1: [0, 0]}); t[s][1] += 1; t[s][0] += bool(kind(V, x, 3))
out['by_row_from_1487'] = {str(gx): [T[gx][0][0], T[gx][1][0], T[gx][-1][0], T[gx][0][1]] for gx in sorted(T)}
print('(1) rounds from 1487 on, by the row at which a three-day interval begins: straight at the tables\' days / moved by +1 / by -1, of how many')
for gx in sorted(T): print('   row %3d: %2d %2d %2d of %2d' % (gx, T[gx][0][0], T[gx][1][0], T[gx][-1][0], T[gx][0][1]))
ROWS = [9, 12, 15, 18, 21, 91, 94, 97, 100, 103]; out['by_year'] = {}
print('(2) by year, the intervals that begin at rows 9 to 21 and 91 to 103: straight at the tables\' days / +1 / -1, of how many')
for Y in range(1475, 1507):
    lo, hi = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); c = {0: 0, 1: 0, -1: 0}; n = 0; seen = set()
    for r in RY[str(Y)]['rounds']:
        for gx in ROWS:
            x = r['first_noon_jdn'] + gx
            if x - 1 < lo or x + 4 > hi or x in seen or not all(d in V for d in range(x - 1, x + 5)): continue
            seen.add(x); n += 1
            for s in (0, 1, -1): c[s] += bool(kind(V, x + s, 3))
    out['by_year'][str(Y)] = [c[0], c[1], c[-1], n]; print('   %d: %2d %2d %2d of %2d' % (Y, c[0], c[1], c[-1], n))
R = {r['first_noon_jdn']: r['minutes_after_the_noon_before'] for y in RY.values() for r in y['rounds']}; out['by_hours'] = {}
print('(3) by the hours before noon of the round\'s beginning (as a share of a day): straight three-day intervals at the tables\' days / +1 / -1')
for name, test in (('1475 to 1486', lambda f: f < cut), ('1487 to 1506', lambda f: f >= cut)):
    Bk = {}
    for f, mins in sorted(R.items()):
        if not test(f): continue
        k = min(3, int((1 - mins / 1440.0) * 4)); c = Bk.setdefault(k, {0: 0, 1: 0, -1: 0, 'n': 0}); c['n'] += 1
        for s in (0, 1, -1):
            nodes = [f + s + gg for gg in GRID]
            for x, y in zip(nodes, nodes[1:]):
                if y - x == 3 and all(d in V for d in range(x, y + 1)): c[s] += bool(kind(V, x, 3))
    out['by_hours'][name] = {str(k): [Bk[k][0], Bk[k][1], Bk[k][-1], Bk[k]['n']] for k in sorted(Bk)}
    for k in sorted(Bk): print('   %s, hours from %.2f to %.2f of a day (%2d rounds): %4d %4d %4d' % (name, k / 4.0, (k + 1) / 4.0, Bk[k]['n'], Bk[k][0], Bk[k][1], Bk[k][-1]))
S1 = {j: V[j + 1] - V[j] for j in V if j + 1 in V and abs(V[j + 1] - V[j]) < 300}; out['same_step'] = {}
print('(4) within the three-day parts: the share of days on which the step to the next day is the same as the step before')
for name, y0, y1 in (('1475 to 1486', 1475, 1486), ('1487 to 1506', 1487, 1506)):
    E = {0: [], 1: [], 2: []}; seen = set()
    for Y in range(y0, y1 + 1):
        lo, hi = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31)
        for r in RY[str(Y)]['rounds']:
            for k in list(range(1, 39)) + list(range(77, 115)):
                j = r['first_noon_jdn'] + k
                if lo <= j <= hi and j in S1 and j - 1 in S1 and j not in seen: seen.add(j); E[(k if k < 42 else k - 76) % 3].append(S1[j] == S1[j - 1])
    out['same_step'][name] = {str(c): [sum(E[c]), len(E[c])] for c in E}
    print('   %s: row days %d of %d = %.3f; the day after a row %d of %d = %.3f; the day before a row %d of %d = %.3f' % (name, sum(E[0]), len(E[0]), sum(E[0]) / float(len(E[0])), sum(E[1]), len(E[1]), sum(E[1]) / float(len(E[1])), sum(E[2]), len(E[2]), sum(E[2]) / float(len(E[2]))))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('LOOK DONE')
