#!/usr/bin/env python3
# Could the table alone have shown a step in the declinations?        stepsearch.py null N SEED [t] | plant N SEED SIGMA | real
# A smooth bend in the errors is swallowed by the orbit and leaves nothing in what the fit leaves over. A STEP is not smooth: the orbit takes up
# its smooth part and the jumps at its edges stay in the leftovers. So, using nothing but the table:
#   1. fit the orbit as before (fit.py), and take what is left over and the fit's slopes there;
#   2. for every set S of nights made of ONE or TWO runs of consecutive nights (each run at least two nights; at least two nights outside S),
#      reckon by how much the sum of squares would fall if the declinations of S were all lowered by one free amount (to first order: the part of
#      the set's indicator that the orbit cannot take up, laid against the leftovers);
#   3. the statistic T is the largest such fall, set against what is then left: T = fall / ((sum - fall) / (degrees of freedom - 1)), so that it
#      does not depend on how large the errors are taken to be;
#   4. the best set, its amount, and the orbit fitted again with that amount taken off the declinations of the set.
# null : made-up planets like the printed path with independent errors and NO step: how large T comes by chance (t = heavy-tailed errors).
# plant: the same with a step of 4.56 sec planted on the six nights 1, 2, 3 January and 2, 5, 8 February and errors of SIGMA in declination.
# real : Piazzi's table. NOT RUN before the sheet is locked.
import os, sys, math
sys.path.insert(0, os.path.expanduser('~/ceres/src')); mode = sys.argv[1]; ARGS = sys.argv[2:]; sys.argv = sys.argv[:1]
import numpy as np, astro as A, obs, fit as Fm, dry as D
from multiprocessing import Pool
O, CT, T0, T7 = D.O, D.CT, D.T0, D.T7; UA = np.array([o['mark'] != '::' for o in O]); UD = np.array([not o['est'] for o in O])
NI = [i for i in range(len(O)) if UD[i]]; NN = len(NI); assert NN == 19          # the nineteen nights with a declination that enters, in order of time
HIGH = [O[i]['date'][5:] in ('01-01', '01-02', '01-03', '02-02', '02-05', '02-08') for i in NI]
def sets():
    out = []
    runs = [(a, b) for a in range(NN) for b in range(a + 1, NN)]
    for a, b in runs:
        if NN - (b - a + 1) >= 2: out.append(tuple(range(a, b + 1)))
    for a, b in runs:
        for c, d in runs:
            if c >= b + 2 and NN - (b - a + 1) - (d - c + 1) >= 2: out.append(tuple(range(a, b + 1)) + tuple(range(c, d + 1)))
    return out
SETS = sets(); ONE = sum(1 for a in range(NN) for b in range(a + 1, NN) if NN - (b - a + 1) >= 2)          # the first ONE sets are the single runs
def search(M):
    """M: observations (dicts). Returns the plain fit, T, the best set (indices into the nineteen), its amount (sec), the fall, and the fit again."""
    F = Fm.fit(M); P = F['P']; x = F['x']; r = P.res(x); J = np.empty((len(r), 6))
    for k in range(6):
        d = np.zeros(6); d[k] = Fm.STEPS6[k]; J[:, k] = (P.res(x + d) - P.res(x - d)) / (2 * Fm.STEPS6[k])
    Q, _ = np.linalg.qr(J); rp = r - Q @ (Q.T @ r)          # the leftovers with anything the orbit could still take up removed (nothing, at the fit)
    row = {}; k = 0
    for i, (wa, wd) in enumerate(P.w):
        if wa > 0: k += 1
        if wd > 0: row[i] = (k, wd); k += 1
    C = np.zeros((len(r), NN))
    for j, i in enumerate(NI): C[row[i][0], j] = row[i][1]          # one column for each night: its declination's weight in its row
    Cp = C - Q @ (Q.T @ C); G = Cp.T @ Cp; g = Cp.T @ rp; chi = float(r @ r); dof = len(r) - 6; best = (-1, None, 0, 0)
    best1 = (-1, None, 0)
    for n_, S in enumerate(SETS):
        idx = list(S); num = g[idx].sum(); den = G[np.ix_(idx, idx)].sum()
        if den <= 1e-9: continue
        fall = num * num / den
        if fall > best[0]: best = (fall, S, num / den, den)
        if n_ < ONE and fall > best1[0]: best1 = (fall, S, num / den)
    fall, S, amount, den = best; T = fall / ((chi - fall) / (dof - 1)); F['T1'] = best1[0] / ((chi - best1[0]) / (dof - 1)); F['S1'] = best1[1]; F['amount1'] = best1[2]
    M2 = [dict(m) for m in M]
    for j in S: M2[NI[j]]['dec'] -= amount / 3600.0
    F2 = Fm.fit(M2, x0=x); return F, T, S, amount, fall, F2
def wrong(S):
    w = sum(1 for j in range(NN) if (j in S) != HIGH[j]); return min(w, NN - w)
def one(args):
    k, seed, kind, sig = args; rng = np.random.default_rng([seed, k])
    while True:
        x1 = D.draw(rng)
        if x1 is not None and D.like(x1): break
    r, v = A.kepler(tuple(x1[:3]), tuple(x1[3:]), T0 - CT[0].t); xt = np.array(r + v); n = len(O)
    if kind == 't': za = rng.standard_t(3, n) * (0.6745 / 0.7649); zd = rng.standard_t(3, n) * (0.6745 / 0.7649)
    else: za = rng.standard_normal(n); zd = rng.standard_normal(n)
    ed = zd * sig; j = 0
    if kind == 'plant':
        for i in range(n):
            if UD[i]:
                if HIGH[j]: ed[i] += 4.56
                j += 1
    tr = [Fm.apparent(xt, T0, c) for c in CT]; at, dt = Fm.astrometric(xt, T0, T7)
    M = [dict(t=o['t'], ra=a + x / 3600 / math.cos(math.radians(d)) * Fm.SRA, dec=d + y / 3600, use_ra=bool(p), use_dec=bool(q)) for o, (a, d), x, y, p, q in zip(O, tr, za, ed, UA, UD)]
    F, T, S, amount, fall, F2 = search(M); a1, d1 = Fm.astrometric(F['x'], F['t0'], T7); a2, d2 = Fm.astrometric(F2['x'], F2['t0'], T7)
    return [T, amount, fall, len(S), wrong(S), A.sep(at, dt, a1, d1), A.sep(at, dt, a2, d2), F['chi2'], F2['chi2'], F['T1'], wrong(F['S1'])]
q = lambda v, p: float(np.percentile(v, p))
if __name__ == '__main__':
    if mode in ('null', 'plant'):
        N, seed = int(ARGS[0]), int(ARGS[1]); kind = 'plant' if mode == 'plant' else ('t' if len(ARGS) > 2 and ARGS[2] == 't' else 'gauss'); sig = float(ARGS[2]) if mode == 'plant' else Fm.SDEC
        with Pool(12) as pool: R = np.array(pool.map(one, [(k, seed, kind, sig) for k in range(N)], chunksize=2))
        name = f'{mode}-{N}-s{seed}-{ARGS[2] if len(ARGS) > 2 else "gauss"}'; np.savetxt(os.path.expanduser(f'~/ceres/edge/out/{name}.tsv'), R, fmt='%.5g', delimiter='\t', header='T\tamount\tfall\tnights_in_set\twrong_side\tplain_dec7\tagain_dec7\tchi2\tchi2_again\tT_one_run\twrong_side_one_run', comments='')
        print(f'{N} made-up planets like the path, seed {seed}; ' + ('NO step, independent errors' + (' with heavy tails' if kind == 't' else '') if mode == 'null' else f'a step of 4.56 sec planted on the six nights, declination errors of {sig} sec') + f'; {len(SETS)} sets of nights searched')
        print(f'   T: middle {q(R[:, 0], 50):.1f}; 90th in 100 {q(R[:, 0], 90):.1f}; 95th {q(R[:, 0], 95):.1f}; 99th {q(R[:, 0], 99):.1f}; largest {R[:, 0].max():.1f}')
        print(f'   with single runs only ({ONE} sets): T middle {q(R[:, 9], 50):.1f}; 90th {q(R[:, 9], 90):.1f}; 95th {q(R[:, 9], 95):.1f}; 99th {q(R[:, 9], 99):.1f}; its best set has at most two on the wrong side in {int((R[:, 10] <= 2).sum())} of {N}')
        print(f'   the amount found for the best set: middle of its size {q(np.abs(R[:, 1]), 50):.2f} sec (5th {q(np.abs(R[:, 1]), 5):.2f}, 95th {q(np.abs(R[:, 1]), 95):.2f}); nights in the best set: middle {q(R[:, 3], 50):.0f}')
        print(f'   the best set against the six planted nights: at most two on the wrong side in {int((R[:, 4] <= 2).sum())} of {N}; none in {int((R[:, 4] == 0).sum())}')
        print(f'   7 December, distance from the true place: the plain fit middle {q(R[:, 5], 50):.3f} (90th {q(R[:, 5], 90):.3f}); fitted again with the best set lowered: middle {q(R[:, 6], 50):.3f} (90th {q(R[:, 6], 90):.3f}); the second nearer than the first in {int((R[:, 6] < R[:, 5]).sum())} of {N}; the second within 0.25 deg in {int((R[:, 6] <= 0.25).sum())}, the first in {int((R[:, 5] <= 0.25).sum())}')
        for thr in [float(z) for z in os.environ.get('THR', '').split(',') if z]:
            m = R[:, 0] >= thr; print(f'   T of {thr:.1f} or more: {int(m.sum())} of {N}' + (f'; among those: at most two on the wrong side {int((R[m, 4] <= 2).sum())}; fitted again, middle {q(R[m, 6], 50):.3f}, within 0.25 deg {int((R[m, 6] <= 0.25).sum())}, nearer than the plain fit {int((R[m, 6] < R[m, 5]).sum())}' if m.sum() else ''))
    elif mode == 'real':
        B = os.path.expanduser('~/ceres/'); TD = B + 'lit/jpl-ceres/'
        def body(fn): t = open(TD + fn, encoding='utf-8', errors='replace').read(); return [[x.strip() for x in l.split(',')] for l in t[t.index('$$SOE') + 5:t.index('$$EOE')].strip().split('\n')]
        M = [dict(o) for o in O]
        for m in M: m['use_ra'] = (m['mark'] != '::'); m['use_dec'] = (not m['est'])
        F, T, S, amount, fall, F2 = search(M); G = {w[0]: (float(w[3]), float(w[4])) for w in body('geocentre.txt')}; at, dt = G['1801-Dec-07 18:00']
        a1, d1 = Fm.astrometric(F['x'], F['t0'], T7); a2, d2 = Fm.astrometric(F2['x'], F2['t0'], T7); nights = [O[NI[j]]['date'][5:] for j in S]
        print(f'Piazzi\'s table: {len(SETS)} sets of nights searched; the plain fit\'s sum of squares {F["chi2"]:.1f} on {F["dof"]}')
        print(f'T = {T:.1f}; the best set: {", ".join(nights)} ({len(S)} nights), to be lowered by {amount:+.2f} sec; the sum of squares would fall by {fall:.1f} (fitted again it is {F2["chi2"]:.1f})')
        print(f'against the six high nights of the step sheet: {wrong(S)} of 19 on the wrong side')
        print(f'7 December: the plain fit {A.sep(at, dt, a1, d1):.3f} deg from JPL\'s place; fitted again with the best set lowered: {A.sep(at, dt, a2, d2):.3f} deg')
        n1 = [O[NI[j]]['date'][5:] for j in F['S1']]; print(f'with single runs only: T = {F["T1"]:.1f}; the best run: {n1[0]} to {n1[-1]} ({len(n1)} nights), to be lowered by {F["amount1"]:+.2f} sec; {wrong(F["S1"])} of 19 on the wrong side')
        for fn in ('null-2000-s41-gauss.tsv', 'null-1000-s42-t.tsv'):
            Z = np.loadtxt(B + 'edge/out/' + fn, skiprows=1); print(f'   among the {len(Z)} made-up planets of {fn} (no step): T was {T:.1f} or more in {int((Z[:, 0] >= T).sum())} (their 95th in 100 is {q(Z[:, 0], 95):.1f}, their 99th {q(Z[:, 0], 99):.1f}); with single runs only, {F["T1"]:.1f} or more in {int((Z[:, 9] >= F["T1"]).sum())} (95th {q(Z[:, 9], 95):.1f}, 99th {q(Z[:, 9], 99):.1f})')
