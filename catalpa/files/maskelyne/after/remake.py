#!/usr/bin/env python3
"""AFTER THE RUN: figures of my checker's report (check-self-77) made again by my own program before I tell them.
 A. Maskelyne's twenty figures against single pairings, with and without the chief semi-annual term in MY star places.
 B. His ten with the limb west and his ten with it east: his mean, and the mean of my star means.
 C. The drift with a rate for each side.
 D. Zach's 80 zenith distances (p. 690) made again: mine reduced to 1774.0 by his way, with refraction put back,
    less his print; rho Cassiopeiae under each reading of its misprint; the places more than a second out.
Readings: after/data-xi (xi Draconis changed as Zach changed it), rho Cassiopeiae from my 7S."""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import sys, math, json
import numpy as np
sys.path.insert(0, os.path.expanduser('~/maskelyne/src')); sys.path.insert(0, os.path.expanduser('~/maskelyne/after'))
import reduce as R, stars as ST, zach_replay as ZR
H = os.path.expanduser('~/maskelyne/'); R.DATA = H + 'after/data-xi/'; NUT0 = list(ST.NUT); L = []


def pr(s=''):
    print(s); L.append(s)


def ready(nut):
    ST.NUT = nut; O, SL = R.load(); ID, m2, n = R.identify(O, SL, quiet=True); R.prepare(O, ID); return O, ID


pr('== A. Maskelyne\'s twenty: his figure against the nearest single pairing (one south reading less one north reading of that star in that face)')
for name, nut in (('my places in full', NUT0), ('without the chief semi-annual term', [t for t in NUT0 if t[:5] != (-2, 0, 0, 2, 2)]), ('the 18.6-year term alone', [t for t in NUT0 if t[:5] == (0, 0, 0, 0, 1)])):
    O, ID = ready(nut); Hh = R.his_twenty(O); d = [abs(h['nearest'] - h['his']) for h in Hh]
    found = [h['nearest'] - h['his'] for h in Hh if abs(h['nearest'] - h['his']) <= 0.3]
    pr('   %-36s within 0.3": %2d; within 0.15": %2d; within 0.1": %2d of 20; over those within 0.3", mine less his: mean %+.2f", scatter %.2f"' % (name, sum(x <= 0.3 for x in d), sum(x <= 0.15 for x in d), sum(x <= 0.1 for x in d),
       sum(found) / len(found), math.sqrt(sum((x - sum(found) / len(found)) ** 2 for x in found) / max(1, len(found) - 1))))
O, ID = ready(NUT0); Hh = R.his_twenty(O)
pr('== B. his ten in each face')
for face in 'WE':
    hh = [h for h in Hh if h['face'] == face]
    pr('   limb %s: his mean %.2f"; the mean of my star means (every pairing) for the same ten %.2f"' % ('west' if face == 'W' else 'east', sum(h['his'] for h in hh) / len(hh), sum(h['mean'] for h in hh) / len(hh)))
pr('== C. the drift with a rate for each side')
use = [o for o in O if o['y'] is not None and not o['colons']]; labs = sorted(set(o['star'] for o in use)); ix = {s: i for i, s in enumerate(labs)}; ns = len(labs)
A = np.zeros((len(use), ns + 5)); b = np.zeros(len(use))
for i, o in enumerate(use):
    f = 1.0 if o['face'] == 'E' else -1.0
    A[i, ix[o['star']]] = 1.0; A[i, ns] = -1.0 if o['side'] == 'N' else 0.0; A[i, ns + (1 if o['side'] == 'S' else 2)] = f; A[i, ns + (3 if o['side'] == 'S' else 4)] = f * (o['jd'] - R.JDM) / 10.0; b[i] = o['y']
x = np.linalg.lstsq(A, b, rcond=None)[0]; r = b - A @ x; s2 = float(r @ r) / (len(use) - ns - 5); cov = np.linalg.inv(A.T @ A) * s2
pr('   the difference of latitude %.2f" (formal error %.2f"); the drift in ten days: south side %+.2f" (%.2f"), north side %+.2f" (%.2f")' % (x[ns], math.sqrt(cov[ns, ns]), x[ns + 3], math.sqrt(cov[ns + 3, ns + 3]), x[ns + 4], math.sqrt(cov[ns + 4, ns + 4])))
pr('== D. Zach\'s zenith distances (p. 690) made again')
Z = ZR.table(H + 'after/zachdata/zach-690.tsv')
JD0 = ST.jd_of(1774, 1, 1)
def reduced(nut):
    O, ID = ready(nut); out = {}
    for o in O:
        if o['y'] is None:
            continue
        m0 = ST.apparent(ID[o['star']], JD0, parts=True)['mean_dec'] / ST.AS       # the mean declination of 1 Jan 1774
        o['zr'] = o['z'] - (o['dec'] - m0)                                          # the reading freed of what changed since then
    for st in sorted(set(o['star'] for o in O if o['y'] is not None)):
        for side in 'SN':
            e = [o['zr'] for o in O if o['star'] == st and o['side'] == side and o['face'] == 'E' and o['y'] is not None]
            w = [o['zr'] for o in O if o['star'] == st and o['side'] == side and o['face'] == 'W' and o['y'] is not None]
            out[(st, side)] = (sum(e) / len(e) if e else None, sum(w) / len(w) if w else None)
    return out
for name, nut in (('my places in full', NUT0), ('without the chief semi-annual term', [t for t in NUT0 if t[:5] != (-2, 0, 0, 2, 2)])):
    M = reduced(nut); coll = {}
    for side in 'SN':
        c = [0.5 * (e - w) for (st, sd), (e, w) in M.items() if sd == side and e is not None and w is not None]; coll[side] = sum(c) / len(c)
    D = []
    for z in Z:
        for side, pre in (('S', 's'), ('N', 'n')):
            if not z[pre + 'n'] or (z['label'], side) not in M:
                continue
            his = (int(z[pre + 'd']) * 3600 + int(z[pre + 'm']) * 60 + float(z[pre + 's'])) * (1 if z[pre + 'AB'] == 'B' else -1)
            e, w = M[(z['label'], side)]
            mine = 0.5 * (e + w) if e is not None and w is not None else (e - coll[side] if e is not None else w + coll[side])
            mine += 57.0 * math.tan(mine * ST.AS)                                # refraction put back on (he took it off), a round constant
            D.append((his - mine, z['label'], side))
    med = {side: sorted(d for d, _, s in D if s == side)[len([1 for d, _, s in D if s == side]) // 2] for side in 'SN'}
    dev = [(d - med[s], lab, s) for d, lab, s in D]
    pr('   %s: his less mine, the middle value: south %+.2f", north %+.2f" (my reading of the catalogue and his differ by a constant for each star; what matters is how far a place lies from its station\'s middle)' % (name, med['S'], med['N']))
    pr('      within half a second of the station\'s middle: %d of %d; more than a second off: %s' % (sum(abs(d) <= 0.5 for d, _, _ in dev), len(dev), '; '.join('%s %s %+.2f' % (lab, s, d) for d, lab, s in sorted(dev, key=lambda t: -abs(t[0])) if abs(d) > 1.0)))
    if name.startswith('my places'):
        r_s = [d for d, lab, s in dev if lab == '7 rho Cas' and s == 'S'][0]; r_n = [d for d, lab, s in dev if lab == '7 rho Cas' and s == 'N'][0]
        pr('      rho Cassiopeiae as printed (0 25 26,96 A and 0 26 0,94 A): south %+.2f", north %+.2f" from the middles. With the south read 0 25 6,96: south %+.2f". With the north read 0 26 20,94: north %+.2f".' % (r_s, r_n, r_s + 20.0, r_n - 20.0))
open(H + 'after/out/remake.out', 'w').write('\n'.join(L) + '\n')
