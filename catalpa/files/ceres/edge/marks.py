#!/usr/bin/env python3
# The marks of the yardsticks and how well they are known: for each saved run of made-up planets with no step, the 95th and 99th in 100 of
# T, T1, T0, TA, TW and Tdec, each with the range it takes when the planets are drawn again from themselves (5th to 95th of 1,000 redrawings,
# seed 1); how often T passes 29.5 (the floor known before the run); and what the correction does to the planets whose T passes the normal mark.
#   marks.py           (reads out/dry-*.tsv as named in stepsearch2.YARD, the side run and the planted runs)
import os, sys, numpy as np
OUT = os.path.expanduser('~/ceres/edge/out/'); COLS = open(OUT + 'dry-gauss-10000-s71-4.55-2.0.tsv').readline().split()
def load(n): return np.loadtxt(OUT + n + '.tsv', skiprows=1)
q = lambda v, p: float(np.percentile(v, p)); rng = np.random.default_rng(1)
def rngmark(v, p):
    b = [q(v[rng.integers(len(v), size=len(v))], p) for _ in range(1000)]; return q(b, 5), q(b, 95)
NOSTEP = ['dry-gauss-10000-s71-4.55-2.0', 'dry-t-4000-s72-3.1-1.4', 'dry-halfwander-4000-s73-4.55-2.3', 'dry-wander-4000-s74-4.55-2.8', 'dry-bend-4000-s75-4.55-2.0', 'dry-gauss-4000-s76-4.4-1.5']
PLANT = ['dry-plant-1000-s77-4.55-1.0', 'dry-plant-400-s78-4.55-1.5', 'dry-plantany-1000-s79-4.55-1.0']
G = load(NOSTEP[0]); c = lambda Z, s: Z[:, COLS.index(s)]; MARK = q(c(G, 'T'), 95); MARK1 = q(c(G, 'T1'), 95); MARKW = q(c(G, 'TW'), 95)
print(f'the marks of the independent normal planets sized to the real leftovers ({len(G)}): T {MARK:.2f}, T1 {MARK1:.2f}, TW {MARKW:.2f}')
for n in NOSTEP + PLANT:
    Z = load(n); N = len(Z); print(f'\n{n} ({N} planets); the plain fit leaves, middle: RA {q(c(Z, "left_ra"), 50):.2f}, Dec {q(c(Z, "left_dec"), 50):.2f}')
    for s in ('T', 'T1', 'T0', 'TA', 'TW', 'Tdec'):
        v = c(Z, s); a5, b5 = rngmark(v, 95); a9, b9 = rngmark(v, 99); print(f'   {s:5s} middle {q(v, 50):6.2f}; 95th {q(v, 95):6.2f} ({a5:.2f} to {b5:.2f}); 99th {q(v, 99):6.2f} ({a9:.2f} to {b9:.2f})')
    T = c(Z, 'T'); print(f'   T of 29.5 or more in {int((T >= 29.5).sum())} of {N} (1 in {N / max(1, (T >= 29.5).sum()):.1f}); of {MARK:.2f} (the normal mark) or more in {int((T >= MARK).sum())}; T1 of {MARK1:.2f} or more in {int((c(Z, "T1") >= MARK1).sum())}; TW of {MARKW:.2f} or more in {int((c(Z, "TW") >= MARKW).sum())}')
    w = np.maximum(c(Z, 'again_dec7'), c(Z, 'again_other_dec7')); p = c(Z, 'plain_dec7'); t = T >= MARK; six = c(Z, 'wrong_planted') <= 2; tr = c(Z, 'wrong_truth_split') <= 2
    print(f'   the best narrow set within two nights of the six (or of the planted set): {int(six.sum())} of {N}; within two of the best split of the planet\'s own true errors: {int(tr.sum())}; exactly the planted set: {int((c(Z, "wrong_planted") == 0).sum())}')
    print(f'   7 December: the plain fit middle {q(p, 50):.3f}; the worse of the two ways of fitting again: middle {q(w, 50):.3f}, within 0.10 in {int((w <= 0.10).sum())}, within 0.25 in {int((w <= 0.25).sum())}, nearer than the plain fit in {int((w < p).sum())} of {N}')
    if t.sum(): print(f'      among the {int(t.sum())} whose T is at the normal mark or above: the plain fit middle {q(p[t], 50):.3f}; the worse of the two ways middle {q(w[t], 50):.3f}, within 0.10 in {int((w[t] <= 0.10).sum())}, within 0.25 in {int((w[t] <= 0.25).sum())}, nearer than the plain fit in {int((w[t] < p[t]).sum())}; within two nights of the six (or the planted set) {int(six[t].sum())}; of the truth\'s own split {int(tr[t].sum())}')
    print(f'   the best step takes off more than the three smooth shapes together in {int((c(Z, "fall") > c(Z, "smooth3")).sum())} of {N}; TA below the normal planets\' own mark ({q(c(G, "TA"), 95):.2f}) in {int((c(Z, "TA") < q(c(G, "TA"), 95)).sum())}')
