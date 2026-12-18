#!/usr/bin/env python3
"""AFTER-LOOK (made after the sealed run was seen; nothing here was forecast). Which part of Amiens cathedral was his V?
The sealed run took the survey's geodetic point on the spire (fleche). Here:
 1. the steeple points of the topographic layer on the cathedral, as offsets from the spire;
 2. for each candidate: today's bearing from Sourdon beside his 18 d 55'; the scale of his printed side NV; the scale
    of the line Coivrel-Amiens in each of his networks beside the southern scale;
 3. where each network puts V on today's map when fitted to the OTHER landmarks only (several choices of them).
No sealed file is changed; the sealed programs are imported."""
import os, sys, json, math
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import numpy as np
H = os.path.expanduser('~/picard/'); sys.path.insert(0, H + 'src')
import selfcheck as SC, geo, net, picard

T = picard.read_today(H + 'data/today.tsv'); XY = picard.plane(T)
fl = (T['V']['lat'], T['V']['lon'])
def off(la, lo): return ((lo - fl[1]) * 111200 * math.cos(math.radians(fl[0])), (la - fl[0]) * 111200)
cand = {'spire (the sealed V)': fl}
cp = [x for x in json.load(open(H + 'lit/ign/topo/V-amiens-cp.json', encoding='utf-8'))['features'] if x['properties'].get('nature') == 'Clocher']
print('1. STEEPLE POINTS OF THE TOPOGRAPHIC LAYER WITHIN 150 m OF THE SPIRE (metres east, north of it)')
near = []
for x in cp:
    lo, la = x['geometry']['coordinates'][:2]; e, n = off(la, lo)
    if math.hypot(e, n) < 150: near.append((math.hypot(e, n), x['properties']['cleabs'][-6:], la, lo, e, n))
for d, k, la, lo, e, n in sorted(near):
    print('   point %s: %+6.1f E %+6.1f N  (%.1f m, toward %03.0f degrees)' % (k, e, n, d, math.degrees(math.atan2(e, n)) % 360))
    if d > 5: cand['point ' + k] = (la, lo)
if len([c for c in cand if c.startswith('point')]) == 2:
    a, b = [cand[c] for c in cand if c.startswith('point')]; cand['between the two'] = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)

blocks, _ = SC.read(H + 'data/p1671'); allobs = net.observed(blocks); R = net.rough(H + 'data/rough-places.tsv'); base = net.printed_base(blocks)
S = picard.sides_printed(blocks); nv = S[frozenset('NV')][-1][1]
NETS = {}
for name, drop in picard.DROP.items():
    obs = [o for o in allobs if not any(set(d) == {o['v'], o['a'], o['b']} for d in drop)]
    NETS[name] = net.solve(obs, net.start_from(R), base)[0]
south = picard.helmert([(NETS['ALL'][k], XY[k]) for k in ('C', 'D', 'Z')])[0]
print('\n2. EACH CANDIDATE (the southern scale by C D Z is %.5f)' % south)
print('   candidate               bearing from Sourdon   his less today   NV scale   Coivrel-V scale: Q net    H net    ALL    (Q, H, ALL over south - 1, parts in 10,000)')
for c, (la, lo) in cand.items():
    s, a1, a2 = geo.vincenty(T['N']['lat'], T['N']['lon'], la, lo); west = 360 - a1
    xy = np.array(geo.tm(la, lo, picard.LON0)); dl = float(np.hypot(*(xy - XY['L'])))
    sc = {k: dl / float(np.hypot(*(NETS[k]['L'] - NETS[k]['V']))) for k in NETS}
    print('   %-22s  %8.4f W            %+6.1f\'         %.5f    %.5f  %.5f  %.5f   (%+.1f, %+.1f, %+.1f)' % (c, west, (18 + 55 / 60 - west) * 60, s / nv, sc['Q'], sc['H'], sc['ALL'], (sc['Q'] / south - 1) * 1e4, (sc['H'] / south - 1) * 1e4, (sc['ALL'] / south - 1) * 1e4))

print('\n3. WHERE EACH NETWORK PUTS HIS V ON TODAY\'S MAP, FITTED TO OTHER LANDMARKS ONLY (metres east, north of the spire)')
SETS = {'all seven others': 'CDILNSZ', 'the unflagged others (C D Z L)': 'CDZL', 'the five without Sourdon and Clermont (C D S Z L)': 'CDSZL', 'south and Coivrel and Sourdon (C D Z L N)': 'CDZLN'}
for sn, ks in SETS.items():
    print('   fitted to %s:' % sn)
    for name, P in NETS.items():
        sc, turn, lf, al, pc, mc = picard.helmert([(P[k], XY[k]) for k in ks])
        z = mc + al * (complex(P['V'][0], P['V'][1]) - pc); pv = (z.real - XY['V'][0], z.imag - XY['V'][1])
        rms = float(np.sqrt(np.mean(np.abs(lf) ** 2)))
        best = min(((math.hypot(pv[0] - off(*cand[c])[0], pv[1] - off(*cand[c])[1]), c) for c in cand))
        print('      %-3s  %+6.1f E %+6.1f N  (scale %.5f, leftovers of the fitted %.1f m rms); nearest candidate: %s, %.0f m off' % (name, pv[0], pv[1], sc, rms, best[1], best[0]))
