#!/usr/bin/env python3
"""Picard's own network: the places of his stations in a plane, from his printed OBSERVED angles and his first base,
by least squares. No modern coordinate enters but the rough places that start the search (and a start shaken by
2 km must end in the same network, or the program stops). The base's length is read from the print (the first
printed length of AB), not written here.

observed angles: the ANGLE lines standing before the first "Donc" in the blocks that print two or three angles
(the blocks that print one angle give a sum of others, by his own words, and the right-angled triangles of his
reduction to the meridian are no observations). The base: AB = 5663 toises. Nothing else: no printed side is used.
Output: coordinates in toises (x east, y north, roughly; the turn of the whole figure is free), each angle's
leftover in seconds, and every printed side beside the side the network gives."""
import os, sys, math
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import selfcheck as SC
import geo

TOISE0 = 1.949   # only to turn the rough places into toises for the start


def rough(path):
    R = {}
    for l in open(path, encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        p = l.rstrip('\n').split('\t'); R[p[0]] = (float(p[1]), float(p[2]))
    return R


def observed(blocks):
    obs = []
    for b in blocks:
        if 'rectangle' in b['head'] or '[' in b['name']: continue
        fd = min([s[5] for s in b['sides'] if s[0].startswith('Donc')] or [10 ** 9])
        A = [a for a in b['angles'] if a[4] < fd]
        if len(A) < 2: continue
        for a in A:
            L = SC.letters(a[0]); v = SC.angle_deg(a)
            if len(L) != 3 or v is None or any(x.startswith('[') for x in L): raise SystemExit('bad observed angle %r in %s' % (a, b['head']))
            obs.append(dict(v=L[1], a=L[0], b=L[2], deg=v, tag='p.%s %s' % (b['page'], b['head'])))
    return obs


def ang(P, o):
    u = P[o['a']] - P[o['v']]; w = P[o['b']] - P[o['v']]
    return math.degrees(math.atan2(abs(u[0] * w[1] - u[1] * w[0]), u[0] * w[0] + u[1] * w[1]))


def printed_base(blocks):
    """the base as the print gives it: the first printed length of AB"""
    for b in blocks:
        for sd in b['sides']:
            if set(SC.letters(sd[1])) == {'A', 'B'}: return ('A', 'B', SC.side_pieds(sd) / 6.0)
    raise SystemExit('no printed base AB')


def solve(obs, start, base, iters=200):
    names = sorted(set(x for o in obs for x in (o['v'], o['a'], o['b'])))
    for n in names:
        if n not in start: raise SystemExit('no rough place for station ' + n)
    idx = {n: i for i, n in enumerate(names)}
    x0 = np.array([c for n in names for c in start[n]], float)
    a0 = x0[2 * idx[base[0]]:2 * idx[base[0]] + 2].copy(); b0 = x0[2 * idx[base[1]]:2 * idx[base[1]] + 2].copy()
    az0 = math.atan2(b0[0] - a0[0], b0[1] - a0[1]); W = 1e3

    def res(x):
        P = {n: x[2 * i:2 * i + 2] for n, i in idx.items()}
        r = [(ang(P, o) - o['deg']) * 3600 for o in obs]
        A, B = P[base[0]], P[base[1]]
        r += [W * (A[0] - a0[0]), W * (A[1] - a0[1]), W * (math.hypot(*(B - A)) - base[2]),
              W * base[2] * (((math.atan2(B[0] - A[0], B[1] - A[1]) - az0 + math.pi) % (2 * math.pi)) - math.pi)]
        return np.array(r)

    x = x0.copy(); lam = 1e-3; r = res(x); c = float(r @ r)
    for it in range(iters):
        J = np.empty((len(r), len(x)))
        for j in range(len(x)):
            h = 0.05; xp = x.copy(); xp[j] += h; xm = x.copy(); xm[j] -= h; J[:, j] = (res(xp) - res(xm)) / (2 * h)
        g = J.T @ r; Hm = J.T @ J
        while True:
            dx = np.linalg.solve(Hm + lam * np.diag(np.diag(Hm) + 1e-12), -g); rn = res(x + dx); cn = float(rn @ rn)
            if cn < c or lam > 1e12: break
            lam *= 10
        if cn < c: x = x + dx; r = rn; step = float(np.max(np.abs(dx))); done = (c - cn) < 1e-9 * max(c, 1e-9) and step < 1e-4; c = cn; lam = max(lam / 10, 1e-9)
        else: done = True
        if done: break
    P = {n: x[2 * i:2 * i + 2].copy() for n, i in idx.items()}
    v = [(ang(P, o) - o['deg']) * 3600 for o in obs]
    return P, v, names, it


def start_from(R, lon0=2.4, shake=0.0, seed=0):
    rng = np.random.default_rng(seed); S = {}
    for n, (la, lo) in R.items():
        e, nn = geo.tm(la, lo, lon0); S[n] = (e / TOISE0 + rng.normal(0, shake / TOISE0) if shake else e / TOISE0, nn / TOISE0 + (rng.normal(0, shake / TOISE0) if shake else 0))
    return S


def network(datafolder, roughfile, quiet=False):
    blocks, texts = SC.read(datafolder); obs = observed(blocks); R = rough(roughfile)
    base = printed_base(blocks)
    P, v, names, it = solve(obs, start_from(R), base)
    # the same from three shaken starts: must be the same network
    worst = 0.0
    for seed in (1, 2, 3):
        P2, v2, _, _ = solve(obs, start_from(R, shake=2000.0, seed=seed), base)
        # compare shapes by the distances from A
        worst = max(worst, max(abs(np.hypot(*(P2[n] - P2['A'])) - np.hypot(*(P[n] - P['A']))) for n in names))
    if not quiet:
        print('stations %d, observed angles %d, unknowns %d, spare observations %d; iterations %d' % (len(names), len(obs), 2 * len(names) - 4, len(obs) - (2 * len(names) - 4), it))
        print('leftovers of the angles: root mean square %.1f", largest %.1f"' % (math.sqrt(sum(x * x for x in v) / len(v)), max(abs(x) for x in v)))
        print('three starts shaken by 2 km end within %.3f toises of the first in every distance from A' % worst)
    if worst > 0.05 or max(abs(x) for x in v) > 120: raise SystemExit('THE ADJUSTMENT DID NOT SETTLE: worst %.3f toises between starts, largest leftover %.0f"' % (worst, max(abs(x) for x in v)))
    return P, v, obs, names, blocks, texts


if __name__ == '__main__':
    H = os.path.expanduser('~/picard/')
    folder = sys.argv[1] if len(sys.argv) > 1 else H + 'data/p1671'
    P, v, obs, names, blocks, texts = network(folder, H + 'data/rough-places.tsv')
    print('\nANGLES WITH A LEFTOVER OVER 10 SECONDS (network less print)')
    for o, x in sorted(zip(obs, v), key=lambda t: -abs(t[1])):
        if abs(x) > 10: print('   %s%s%s %9.4f  %+6.1f"   %s' % (o['a'], o['v'], o['b'], o['deg'], x, o['tag']))
    print('\nPRINTED SIDES BESIDE THE NETWORK (toises; print less network, and as parts in 100,000)')
    seen = {}
    for b in blocks:
        for s in b['sides']:
            L = SC.letters(s[1].split(' ou ')[0]); val = SC.side_pieds(s)
            if len(L) != 2 or val is None or any(x not in P for x in L): continue
            d = float(np.hypot(*(P[L[0]] - P[L[1]]))); key = (frozenset(L), val)
            if key in seen: continue
            seen[key] = 1
            print('   %s%s  p.%-3s %-5s printed %9.2f  network %9.2f  %+6.2f  %+5.0f' % (L[0], L[1], b['page'], s[0][:5], val / 6, d, val / 6 - d, (val / 6 / d - 1) * 1e5))
