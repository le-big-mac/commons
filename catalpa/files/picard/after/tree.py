#!/usr/bin/env python3
"""AFTER-LOOK (my own replay of trials my checker made in its report 89). His V is reached from Sourdon (N) and
Montdidier (R) through the tree T by four angles with nothing to check them: T from the side NR with the angles TNR
(at N) and NTR (at T); V from the side NT with TNV (at N) and NTV (at T). Here the four printed angles are shaken and
V is built again, forward, in his own Q network (plane, toises turned to metres at 1.9471):
  a. his own errors: each of the four angles by a normal error of 6 seconds;
  b. the tree mis-pointed from N: the direction of T as seen from N off by a normal error with a spread of 120 seconds
     (5.5 m at the tree), which raises TNR as it lowers TNV;
  c. his stand at the tree off the point sighted from N and R: 5 m in a random direction (the angles at T are then
     taken from a place that is not the T of the other two angles);
  d. one angle, TNV, misread by k minutes.
For each: how far V moves ALONG the ray from N and ACROSS it (metres), over 4,000 trials."""
import os, sys, math
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import numpy as np
H = os.path.expanduser('~/picard/'); sys.path.insert(0, H + 'src')
import selfcheck as SC, net, picard
blocks, _ = SC.read(H + 'data/p1671'); allobs = net.observed(blocks); R0 = net.rough(H + 'data/rough-places.tsv'); base = net.printed_base(blocks)
obs = [o for o in allobs if not any(set(d) == {o['v'], o['a'], o['b']} for d in picard.DROP['Q'])]
P = net.solve(obs, net.start_from(R0), base)[0]; M = 1.9471
N, R, T0, V0 = (complex(*P[k]) * M for k in 'NRTV')
ang = {(o['a'], o['v'], o['b']): o['deg'] for o in allobs}
A = dict(TNR=ang[('T', 'N', 'R')], NTR=ang[('N', 'T', 'R')], TNV=ang[('T', 'N', 'V')], NTV=ang[('N', 'T', 'V')])
print('the four angles as printed: ' + ', '.join('%s %.4f' % kv for kv in A.items()))


def third(p, q, a_p, a_q, side_of):
    """the point X with angle a_p at p (between q and X) and a_q at q (between p and X), on the same side of pq as side_of"""
    c = math.radians(180 - a_p - a_q); d = abs(q - p) * math.sin(math.radians(a_q)) / math.sin(c); u = (q - p) / abs(q - p)
    cand = [p + d * u * complex(math.cos(s * math.radians(a_p)), math.sin(s * math.radians(a_p))) for s in (1, -1)]
    return min(cand, key=lambda z: abs(z - side_of))


def angle_at(v, a, b):
    x = (a - v) / (b - v); return abs(math.degrees(math.atan2(x.imag, x.real)))


def build(a):
    T = third(N, R, a['TNR'], 180 - a['TNR'] - a['NTR'], T0)     # angle at R is what is left
    V = third(N, T, a['TNV'], a['NTV'], V0)
    return T, V


T1, V1 = build(A); print('built forward from the printed angles: T %.2f m and V %.2f m from the network\'s' % (abs(T1 - T0), abs(V1 - V0)))
u = (V1 - N) / abs(V1 - N); print('N to T %.0f m, N to V %.0f m; one minute at N is %.1f m across at V' % (abs(T1 - N), abs(V1 - N), abs(V1 - N) * math.radians(1 / 60)))
rng = np.random.default_rng(89); n = 4000


def tell(name, D):
    al = np.array([(d * u.conjugate()).real for d in D]); ac = np.array([(d * u.conjugate()).imag for d in D])
    q = lambda x, p: float(np.quantile(np.abs(x), p))
    print('%-58s along: middle %.1f, 19 in 20 within %.1f, most %.1f | across: middle %.1f, 19 in 20 within %.1f, most %.1f | along over 35.3 m: %d of %d; across over 16.3 m: %d' % (
        name, q(al, .5), q(al, .95), q(al, 1), q(ac, .5), q(ac, .95), q(ac, 1), int(np.sum(np.abs(al) > 35.3)), len(al), int(np.sum(np.abs(ac) > 16.3))))


D = []
for _ in range(n):
    a = {k: v + rng.normal(0, 6) / 3600 for k, v in A.items()}; D.append(build(a)[1] - V1)
tell('a. his own errors (6 seconds on each of the four)', D)
for spread in (60, 120):
    D = []
    for _ in range(n):
        e = rng.normal(0, spread) / 3600; a = dict(A); a['TNR'] += e; a['TNV'] -= e; D.append(build(a)[1] - V1)
    tell('b. the tree mis-pointed from N (spread %d seconds)' % spread, D)
for off in (2.0, 5.0):
    D = []
    for _ in range(n):
        th = rng.uniform(0, 2 * math.pi); Ts = T1 + off * complex(math.cos(th), math.sin(th))   # where he stood
        a = dict(A); a['NTR'] = angle_at(Ts, N, R); a['NTV'] = angle_at(Ts, N, V1)              # what he then read at the tree
        D.append(build(a)[1] - V1)
    tell('c. his stand %g m from the point sighted' % off, D)
print('d. the one angle TNV misread:')
for k in (-1, -2, -2.74, -3, -3.88, -4, 1, 3):
    a = dict(A); a['TNV'] += k / 60; d = build(a)[1] - V1
    print('     by %+.2f minutes: V moves %+.1f m along and %+.1f m across' % (k, (d * u.conjugate()).real, (d * u.conjugate()).imag))
