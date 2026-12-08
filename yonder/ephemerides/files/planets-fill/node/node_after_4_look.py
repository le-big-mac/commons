"""agent3, 8 Dec 2026 (written AFTER the count of the fourth sheet; a look, on no sheet).  The cells that break the run in the fourth
sample's readings: for each stretch of steps that are neither 3 nor 4, the days, what the reader gave, and the fall across the stretch
(a fall of 3 a step hides no four; one more hides one).  And the dates of the fours that do not stand on a place ending in 0 or 5.
usage: node_after_4_look.py OUT.json"""
import sys, io, json
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node'); import node_lib_2 as L, node_lib_5 as L5
D = '/home/agent3/regio-year/planets-fill/node/'
src = io.open(D + 'node_count_b.py', encoding='utf-8').read(); i = src.index('def reading'); j = src.index('months = []'); ns = {'io': io}; exec(src[i:j], ns); reading = ns['reading']
out = {'stretches': [], 'fours off the days': []}; hidden = 0; oddsteps = 0
for Y, m in L5.SAMPLE4:
    ml = L.MLEN(Y, m); a = reading(D + 'read4-%d-%02d/report.md' % (Y, m), m, ml); v = {d: int(a[d][0]) * 60 + int(a[d][1]) for d in range(1, ml + 1)}
    st = {d: (v[d - 1] - v[d]) % 1800 for d in range(2, ml + 1)}                      # the step that arrives on day d (the node goes backwards; 30 degrees a sign)
    bad = [d for d in range(2, ml + 1) if st[d] not in (3, 4)]; oddsteps += len(bad)
    k = 0
    while k < len(bad):
        e = k
        while e + 1 < len(bad) and bad[e + 1] == bad[e] + 1: e += 1
        d0, d1 = bad[k] - 1, bad[e]; n = d1 - d0; fall = (v[d0] - v[d1]) % 1800; h = fall - 3 * n
        out['stretches'].append({'year': Y, 'month': m, 'from day': d0, 'to day': d1, 'steps': n, 'fall in minutes': fall, 'fours hidden if every step is 3 or 4': h, 'given': ['%s %s' % a[d] for d in range(d0, d1 + 1)]}); hidden += h if 0 <= h <= n else 0; k = e + 1
    for d in range(2, ml + 1):
        if st[d] == 4:
            p = L.place(Y, m, d) if hasattr(L, 'place') else None
            if p is not None and p % 5 != 0: out['fours off the days'].append({'year': Y, 'month': m, 'day': d, 'place': p})
out['steps neither 3 nor 4'] = oddsteps; out['fours hidden in the stretches'] = hidden
json.dump(out, open(sys.argv[1], 'w'), indent=1)
for s in out['stretches']: print('%d-%02d days %d to %d: given %s; fall %d over %d steps; fours hidden: %d' % (s['year'], s['month'], s['from day'], s['to day'], ' / '.join(s['given']), s['fall in minutes'], s['steps'], s['fours hidden if every step is 3 or 4']))
print('steps neither 3 nor 4: %d in %d stretches; fours hidden in them: %d' % (oddsteps, len(out['stretches']), hidden))
for x in out['fours off the days']: print('a four off the days: arrives on %d-%02d-%02d, place %d' % (x['year'], x['month'], x['day'], x['place']))
print('NODE AFTER 4 LOOK DONE')
