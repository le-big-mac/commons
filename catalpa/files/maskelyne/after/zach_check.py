#!/usr/bin/env python3
"""Zach's two tables (1814, vol. 2, pp. 689-690) held to themselves and to my count: does each arc equal the difference
of its two zenith distances, do the arcs give his mean 54.651, the collimations his two means, and do his numbers of
observations agree with mine star by star? Nothing of mine is reduced here."""
import os, sys
H = os.path.expanduser('~/maskelyne/')
def rows(p):
    out = []; head = None
    for line in open(p, encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        w = line.rstrip('\n').split('\t')
        if head is None:
            head = w; continue
        out.append(dict(zip(head, w + [''] * (len(head) - len(w)))))
    return out
Z = rows(H + 'after/zachdata/zach-690.tsv'); C = rows(H + 'after/zachdata/zach-689.tsv')
mine = {}
for i, line in enumerate(open(H + 'data/obs.tsv', encoding='utf-8')):
    if i:
        w = line.split('\t'); mine.setdefault(w[3], {'S': 0, 'N': 0, 'SE': 0, 'SW': 0, 'NE': 0, 'NW': 0}); mine[w[3]][w[0]] += 1; mine[w[3]][w[0] + w[5]] += 1
print('== each arc against the difference of its two zenith distances (A south of the zenith, B north)')
bad = 0; arcs = []; sS = sN = 0
for z in Z:
    sS += int(z['sn'])
    zs = (int(z['sd']) * 3600 + int(z['sm']) * 60 + float(z['ss'])) * (1 if z['sAB'] == 'B' else -1)
    if not z['nn']:
        print('   %-12s south only (%s obs)' % (z['label'], z['sn'])); continue
    sN += int(z['nn'])
    zn = (int(z['nd']) * 3600 + int(z['nm']) * 60 + float(z['ns'])) * (1 if z['nAB'] == 'B' else -1)
    d = zs - zn; arcs.append((z['label'], float(z['arc']), z['mark']))
    if abs(d - float(z['arc'])) > 0.011:
        bad += 1; print('   %-12s printed arc %.2f, the zenith distances give %.2f  (differ by %+.2f)' % (z['label'], float(z['arc']), d, d - float(z['arc'])))
print('rows that do not close: %d of %d' % (bad, len(arcs)))
m = sum(a for _, a, _ in arcs) / len(arcs); print('mean of his %d arcs: %.3f (he prints 54.651); without the %d he marks with colons: %.3f' % (len(arcs), m, sum(1 for a in arcs if a[2]), sum(a for _, a, k in arcs if not k) / sum(1 for a in arcs if not a[2])))
print('his numbers of observations: south %d, north %d, together %d (his text: 169 and 168, 337); mine %d and %d' % (sS, sN, sS + sN, sum(v['S'] for v in mine.values()), sum(v['N'] for v in mine.values())))
print('== star by star, where his number differs from mine')
for z in Z:
    v = mine.get(z['label'])
    if v is None:
        print('   %-12s not among my labels' % z['label']); continue
    if int(z['sn']) != v['S'] or (int(z['nn']) if z['nn'] else 0) != v['N']:
        print('   %-12s his %s south, %s north; mine %d south (east %d, west %d), %d north (west %d, east %d)' % (z['label'], z['sn'], z['nn'] or '0', v['S'], v['SE'], v['SW'], v['N'], v['NW'], v['NE']))
print('== collimation: his means')
for side in 'SN':
    c = [float(r['coll']) for r in C if r['side'] == side]; n = [int(r['n']) for r in C if r['side'] == side]
    print('   %s: %d stars, plain mean %.3f (he prints %s); weighted by observations %.3f; largest %.2f, smallest %.2f; observations %d' % (side, len(c), sum(c) / len(c), '6.72' if side == 'S' else '6.52', sum(a * b for a, b in zip(c, n)) / sum(n), max(c), min(c), sum(n)))
for r in C:
    v = mine.get(r['label'])
    if v and int(r['n']) != v[r['side']]:
        print('   %s %-12s his %s observations in the collimation table, mine %d' % (r['side'], r['label'], r['n'], v[r['side']]))
