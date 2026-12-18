#!/usr/bin/env python3
"""AFTER-LOOK (after the sealed run; nothing here was forecast). Line by line: today's metres over the toises of each of
his three networks, for lines between landmarks, as parts in 10,000 over or under the southern scale (the fit to C D Z).
Landmarks: the sealed eight; R at the northern church of Montdidier (geodetic sheet; where his networks put it, see
beside.out); V also at each west tower of Amiens cathedral (see amiens.out). + means his line is too SHORT, - too LONG."""
import os, sys, math, json
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import numpy as np
H = os.path.expanduser('~/picard/'); sys.path.insert(0, H + 'src')
import selfcheck as SC, geo, net, picard
T = picard.read_today(H + 'data/today.tsv'); BN = picard.read_today(H + 'data/beside-north.tsv')
pts = {k: (v['lat'], v['lon']) for k, v in T.items()}; pts['R'] = (BN['R']['lat'], BN['R']['lon'])
cp = {x['properties']['cleabs'][-6:]: x['geometry']['coordinates'][:2] for x in json.load(open(H + 'lit/ign/topo/V-amiens-cp.json', encoding='utf-8'))['features']}
pts['Vn'] = (cp['348169'][1], cp['348169'][0]); pts['Vs'] = (cp['348166'][1], cp['348166'][0])
XY = {k: np.array(geo.tm(la, lo, picard.LON0)) for k, (la, lo) in pts.items()}
blocks, _ = SC.read(H + 'data/p1671'); allobs = net.observed(blocks); R0 = net.rough(H + 'data/rough-places.tsv'); base = net.printed_base(blocks)
NETS = {}
for name, drop in picard.DROP.items():
    obs = [o for o in allobs if not any(set(d) == {o['v'], o['a'], o['b']} for d in drop)]
    NETS[name] = net.solve(obs, net.start_from(R0), base)[0]
south = {n: picard.helmert([(P[k], XY[k]) for k in 'CDZ'])[0] for n, P in NETS.items()}
print('southern scale (C D Z): ' + '  '.join('%s %.5f' % kv for kv in south.items()))
st = lambda k: 'V' if k.startswith('V') else k
LINES = [('C', 'D'), ('C', 'Z'), ('D', 'Z'), ('D', 'S'), ('C', 'I'), ('D', 'I'), ('C', 'L'), ('D', 'L'), ('Z', 'L'), ('C', 'R'), ('D', 'R'), ('I', 'L'), ('I', 'R'), ('L', 'R'), ('I', 'N'), ('L', 'N'), ('R', 'N'),
         ('L', 'V'), ('R', 'V'), ('C', 'V'), ('L', 'Vn'), ('R', 'Vn'), ('C', 'Vn'), ('L', 'Vs'), ('R', 'Vs'), ('N', 'V'), ('N', 'Vn'), ('N', 'Vs')]
print('line     km     Q net    H net    ALL     (parts in 10,000 against the southern scale; 1 m on the line is the last column)')
for a, b in LINES:
    d = float(np.hypot(*(XY[a] - XY[b]))); r = []
    for n, P in NETS.items():
        dn = float(np.hypot(*(P[st(a)] - P[st(b)]))); r.append((d / dn / south[n] - 1) * 1e4)
    print('%-2s-%-2s  %6.1f  %+7.1f  %+7.1f  %+7.1f     %.1f' % (a, b, d / 1000, r[1], r[2], r[0], 1e4 / d))
