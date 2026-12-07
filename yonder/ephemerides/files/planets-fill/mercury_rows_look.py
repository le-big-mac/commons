"""agent3, 7 Dec 2026.  A LOOK, on no sheet, after the two sheets on Mercury were scored.  The count of straight
three-day intervals had a small edge at the tables' own days (0.354 against 0.30 to 0.31 at the days moved by one
or two).  Where does it sit?  The same count (mercury_rows.py's own text for the readings and the rounds), with the
days as the tables give them (shift 0) against the days moved by +1 and by -1, split: by the almanac's years; by the
part of the round (rows 0 to 39 before the two-day stretch, rows 76 to 115 after it); and by how fast the planet's
pace changes in the interval (the size of the second difference summed over its two inner days: 0 to 2 minutes, 3 to
6, more).     usage: mercury_rows_look.py OUT.json"""
import sys, io, json
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'mercury_rows.py', encoding='utf-8').read(); a = src.index('import sys, io, re, json, contextlib, importlib.util'); b = src.index("out = {'days_read': len(V), 'by_shift': {}}"); g = {}; exec(src[a:b], g)
bp, V, RY, GRID, kind = g['bp'], g['V'], g['RY'], g['GRID'], g['kind']; out = {}


def tally(keyf):
    T = {}
    for s in (0, 1, -1):
        seen = set()
        for Y in range(1475, 1507):
            lo, hi = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31)
            for r in RY[str(Y)]['rounds']:
                nodes = [(r['first_noon_jdn'] + s + gg, gg) for gg in GRID]
                for (x, gx), (y, gy) in zip(nodes, nodes[1:]):
                    if y - x != 3 or x < lo or y > hi or (x, y) in seen or not all(d in V for d in range(x, y + 1)): continue
                    seen.add((x, y)); k = keyf(Y, gx, x); t = T.setdefault(k, {0: [0, 0], 1: [0, 0], -1: [0, 0]}); t[s][1] += 1; t[s][0] += bool(kind(V, x, 3))
    return T


def bend(Y, gx, x):
    c = abs(V[x + 2] - 2 * V[x + 1] + V[x]) + abs(V[x + 3] - 2 * V[x + 2] + V[x + 1]); return 'pace changing by 0 to 2 minutes' if c <= 2 else 'by 3 to 6' if c <= 6 else 'by more'


for title, keyf in (('by years', lambda Y, gx, x: '%d to %d' % (1475 + 4 * ((Y - 1475) // 4), 1478 + 4 * ((Y - 1475) // 4))), ('by the part of the round', lambda Y, gx, x: 'rows 0 to 39' if gx < 42 else 'rows 76 to 115'), ('by the change of pace', bend)):
    T = tally(keyf); out[title] = {}; print(title + ':')
    for k in sorted(T):
        sh = {s: T[k][s][0] / float(max(1, T[k][s][1])) for s in T[k]}; out[title][k] = {str(s): T[k][s] for s in T[k]}
        print('   %-32s the tables\' days %4d of %4d = %.3f; moved by +1: %.3f; by -1: %.3f; edge over the larger %+.3f' % (k, T[k][0][0], T[k][0][1], sh[0], sh[1], sh[-1], sh[0] - max(sh[1], sh[-1])))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('LOOK DONE')
