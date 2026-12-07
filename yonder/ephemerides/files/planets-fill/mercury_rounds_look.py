"""agent3, 7 Dec 2026.  A third LOOK, on no sheet: is the small edge of the tables' own days in Mercury's straight
three-day stretches more than chance?  Round by round (the rounds of radix-years-mercury.json; a round's intervals
all taken with it, whatever year they fall in): the number of the table's three-day intervals that are straight at
the tables' days, at the days moved by +1 and by -1.  Then, for 1475 to 1486 and for 1487 to 1506 (by the round's
beginning): in how many rounds the tables' days have more straight intervals than BOTH of the others, in how many
fewer than both, and the sums.  If the three alignments were alike, the tables' days would lead both others in
about a third of the rounds or fewer (ties count for none).     usage: mercury_rounds_look.py OUT.json"""
import sys, io, json
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'mercury_rows.py', encoding='utf-8').read(); a = src.index('import sys, io, re, json, contextlib, importlib.util'); b = src.index("out = {'days_read': len(V), 'by_shift': {}}"); g = {}; exec(src[a:b], g)
bp, V, RY, GRID, kind = g['bp'], g['V'], g['RY'], g['GRID'], g['kind']; starts = sorted({r['first_noon_jdn'] for y in RY.values() for r in y['rounds']}); out = {}
cut = bp.jdn(1487, 1, 1); G = {'1475 to 1486': [], '1487 to 1506': []}
for f in starts:
    c = {}
    for s in (0, 1, -1):
        nodes = [f + s + gg for gg in GRID]; n = k = 0
        for x, y in zip(nodes, nodes[1:]):
            if y - x == 3 and all(d in V for d in range(x, y + 1)): n += 1; k += bool(kind(V, x, 3))
        c[s] = (k, n)
    if min(c[s][1] for s in c) >= 20: G['1475 to 1486' if f < cut else '1487 to 1506'].append(c)
for name, L in G.items():
    lead = sum(c[0][0] > max(c[1][0], c[-1][0]) for c in L); behind = sum(c[0][0] < min(c[1][0], c[-1][0]) for c in L); tot = {s: sum(c[s][0] for c in L) for s in (0, 1, -1)}
    out[name] = {'rounds': len(L), 'tables_days_lead_both': lead, 'tables_days_behind_both': behind, 'straight': {str(s): tot[s] for s in tot}}
    print('%s: %d rounds read nearly whole; the tables\' days have more straight three-day intervals than both others in %d, fewer than both in %d; straight in all: %d at the tables\' days, %d and %d at the days moved by +1 and -1' % (name, len(L), lead, behind, tot[0], tot[1], tot[-1]))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('LOOK DONE')
