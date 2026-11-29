"""Totals of the referee's runs, and the rows with Theorem 6's own numbers for six and eight elements."""
import json, glob
from rows26 import ROWS, nu, b
runs = sorted(glob.glob('run-big-*.out') + glob.glob('run-small-1[0-9].out') + glob.glob('run-ext-*.out'))
tot = 0; fails = 0; over = 0; steps = 0; climbs = 0; best = {}; bymod = {}
for r in runs:
    d = json.load(open(r)); tot += d['multisets']; fails += d['failures']; over += d['over_4654']; steps += d['step_checks']; climbs += d['climbs']
    print(r, 'multisets', d['multisets'], 'climbs', d['climbs'], 'step checks', d['step_checks'], 'failures', d['failures'], 'moduli', len(d['by_modulus']), 'from', min(int(k) for k in d['by_modulus']), 'to', max(int(k) for k in d['by_modulus']))
    for m, c in d['by_modulus'].items(): bymod[int(m)] = bymod.get(int(m), 0) + c
    for s, v in d['rows'].items():
        e = best.setdefault(s, dict(multisets=0, N=0, II=0, III=0, total=0, arg=None)); e['multisets'] += v['multisets']
        for k in ('N', 'II', 'III'): e[k] = max(e[k], v[k])
        if v['total'] > e['total']: e['total'] = v['total']; e['arg'] = v['arg_total']
print('climbing runs:', len(runs), 'multisets', tot, 'climbs', climbs, 'step checks', steps, 'failures', fails, 'above 4654', over)
print('by modulus:', dict(sorted(bymod.items())))
print('| 3-split | multisets | largest N met (allowed) | largest II met (allowed) | largest III met (allowed) | largest count met (row) |'); print('|---|---|---|---|---|---|')
for s, e in best.items():
    key = tuple(int(t) for t in s.strip('()').split(',') if t.strip()); R = ROWS[key]
    print('|', s.replace(' ', '').replace(',)', ')'), '|', e['multisets'], '|', e['N'], '(%d)' % R[0], '|', e['II'], '(%d)' % R[1], '|', e['III'], '(%d)' % R[2], '|', e['total'], '(%d)' % R[3], '|')
print('least and largest number of multisets per split:', min(e['multisets'] for e in best.values()), max(e['multisets'] for e in best.values()))
big = max(best.items(), key=lambda kv: kv[1]['total']); print('largest count in the climbing runs:', big[0], big[1]['total'], big[1]['arg'])
for f in ('run-two-41.out', 'run-two-42.out'):
    d = json.load(open(f)); print(f, {k: d[k] for k in ('multisets', 'with_II_nonempty', 'II_not_inside_N')})
d = json.load(open('run-small13-22.out')); print('run-small13-22.out', d['multisets'], 'failures', d['failures'], 'per size:', sorted(set(v['multisets'] for v in d['by_size'].values())))
# Theorem 6's own numbers for six and eight elements (3/8 and 11/32) in place of the exact values
b2 = dict(b); b2[6] = 24; b2[8] = 88; worst = 0
for s, (N, II, III, t, kind) in ROWS.items():
    if len(s) >= 2 and min(s) >= 2:
        p = 1
        for c in s: p *= b2[c]
        worst = max(worst, N + II + p)
        if p != III: print('  with BB(6) = 3/8, BB(8) = 11/32:', s, 'III', III, '->', p, 'total', t, '->', N + II + p)
print('largest row touched by that change:', worst)
