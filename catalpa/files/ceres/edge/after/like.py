#!/usr/bin/env python3
# AFTER the run, and not in the plan. The checker's seventeenth report: T goes with each made-up planet's own leftovers (much left in declination
# and little in right ascension makes T large), so a yardstick sized only in the middle is unfair to T. Its fairer reference: the made-up planets
# that leave what the table leaves. This program makes the checker's figures again from my own tables, and tries the reference where the
# answer is known: on planets with no step (does it call 5 in 100 of them rare at the 1-in-20 mark?) and on planets with the step planted.
#   like.py      (reads out/real.out and the tables of made-up planets; writes nothing)
import os, re, numpy as np
B = os.path.expanduser('~/ceres/edge/out/'); COLS = open(B + 'dry-gauss-10000-s71-4.55-2.0.tsv').readline().split(); R = open(B + 'real.out').read()
g = lambda pat: float(re.search(pat, R).group(1)); PT, PT1, PTW, PTD = g(r'\nT = ([\d.]+);'), g(r'\nT1 = ([\d.]+) '), g(r'\nTW = ([\d.]+) '), g(r'\nTdec = ([\d.]+) '); LA, LD = g(r'it leaves ([\d.]+) sec in RA'), g(r'and ([\d.]+) in Dec \(rms\)')
print(f"Piazzi's table: T {PT}, T1 {PT1}, TW {PTW}, Tdec {PTD}; the fit leaves {LA} and {LD} (ratio {LD / LA:.3f})")
def load(n): return np.loadtxt(B + n + '.tsv', skiprows=1)
c = lambda Z, s: Z[:, COLS.index(s)]
KINDS = [('independent normal', 'dry-gauss-10000-s71-4.55-2.0'), ('heavy tails', 'dry-t-4000-s72-3.1-1.4'), ('half wandering', 'dry-halfwander-4000-s73-4.55-2.3'), ('all wandering', 'dry-wander-4000-s74-4.55-2.8'), ('a smooth bend', 'dry-bend-4000-s75-4.55-2.0')]
Z = {k: load(n) for k, n in KINDS}; one = lambda k, n: f'{k} of {n}: 1 in {(n + 1) / (k + 1):.0f}'          # the plan's rule: the share is (k + 1) over (n + 1)
def like(X, la, ld): return (np.abs(c(X, 'left_ra') / la - 1) <= 0.10) & (np.abs(c(X, 'left_dec') / ld - 1) <= 0.10)
def ratio(X, la, ld): return np.abs((c(X, 'left_dec') / c(X, 'left_ra')) / (ld / la) - 1) <= 0.05
print('\n1. How often a planet with NO step gives as much as the table (all planets; those whose two leftovers are each within a tenth of the table\'s; those whose leftovers\' ratio is within a twentieth of its):')
for k, n in KINDS:
    X = Z[k]; a = like(X, LA, LD); b = ratio(X, LA, LD); rk = np.corrcoef(np.argsort(np.argsort(c(X, 'T'))), np.argsort(np.argsort(c(X, 'left_dec') / c(X, 'left_ra'))))[0, 1]; rd = np.corrcoef(np.argsort(np.argsort(c(X, 'Tdec'))), np.argsort(np.argsort(c(X, 'left_dec') / c(X, 'left_ra'))))[0, 1]
    print(f'   {k:19s} T: all {one(int((c(X, "T") >= PT).sum()), len(X))}; like {one(int((c(X, "T")[a] >= PT).sum()), int(a.sum()))}; like in ratio {one(int((c(X, "T")[b] >= PT).sum()), int(b.sum()))} | Tdec: all {one(int((c(X, "Tdec") >= PTD).sum()), len(X))}; like {one(int((c(X, "Tdec")[a] >= PTD).sum()), int(a.sum()))}')
    print(f'   {"":19s} T1: all {one(int((c(X, "T1") >= PT1).sum()), len(X))}; like {one(int((c(X, "T1")[a] >= PT1).sum()), int(a.sum()))}; like in ratio {one(int((c(X, "T1")[b] >= PT1).sum()), int(b.sum()))} (95th of T1 there {np.percentile(c(X, "T1")[b], 95):.2f}) | TW: all {one(int((c(X, "TW") >= PTW).sum()), len(X))}; like {one(int((c(X, "TW")[a] >= PTW).sum()), int(a.sum()))}; like in ratio {one(int((c(X, "TW")[b] >= PTW).sum()), int(b.sum()))} (95th of TW there {np.percentile(c(X, "TW")[b], 95):.2f})')
    print(f'   {"":19s} how T goes with the ratio of the leftovers (rank correlation): {rk:+.2f}; Tdec: {rd:+.2f}; the fit leaves, 5th to 95th: RA {np.percentile(c(X, "left_ra"), 5):.2f} to {np.percentile(c(X, "left_ra"), 95):.2f}, Dec {np.percentile(c(X, "left_dec"), 5):.2f} to {np.percentile(c(X, "left_dec"), 95):.2f}')
G = Z['independent normal']; W = Z['all wandering']; P1 = load('dry-plant-1000-s77-4.55-1.0'); P5 = load('dry-plant-400-s78-4.55-1.5')
def shares(X, Y, m, same):
    """for each of the first m planets of X: the share of the normal no-step planets Y that are like it (both leftovers within a tenth of its own) and have a T as large; and the same for Tdec over all of Y"""
    out = []
    for i in range(m):
        a = like(Y, c(X, 'left_ra')[i], c(X, 'left_dec')[i])
        if same: a[i] = False
        n = int(a.sum()); k = int((c(Y, 'T')[a] >= c(X, 'T')[i]).sum()); kd = int((c(Y, 'Tdec') >= c(X, 'Tdec')[i]).sum()) - (1 if same else 0); ku = int((c(Y, 'T') >= c(X, 'T')[i]).sum()) - (1 if same else 0)
        out.append(((k + 1) / (n + 1), (kd + 1) / (len(Y) + (0 if same else 1)), (ku + 1) / (len(Y) + (0 if same else 1)), n))
    return np.array(out)
print('\n2. The reference tried where the answer is known. Each planet is judged as the table was: against the independent normal planets with no step.')
print('   "rare" = its share below 1 in 20 (below 1 in 100); by T against the planets like it; by Tdec against all; by T against all (the locked way)')
for lab, X, m, same in (('NO step, independent normal (the first 2,000)', G, 2000, True), ('NO step, heavy tails (the first 1,000)', Z['heavy tails'], 1000, False), ('NO step, half wandering (the first 1,000)', Z['half wandering'], 1000, False), ('NO step, all wandering (the first 1,000)', W, 1000, False), ('NO step, a smooth bend (the first 1,000)', Z['a smooth bend'], 1000, False),
                        ('the step on the six, errors of 1.0 (1,000)', P1, 1000, False), ('the step on the six, errors of 1.5 (400)', P5, 400, False)):
    S = shares(X, G, m, same); print(f'   {lab:46s} T, like: {int((S[:, 0] < 0.05).sum()):4d} ({int((S[:, 0] < 0.01).sum())}) of {m}; Tdec: {int((S[:, 1] < 0.05).sum()):4d} ({int((S[:, 1] < 0.01).sum())}); T, all: {int((S[:, 2] < 0.05).sum()):4d} ({int((S[:, 2] < 0.01).sum())}); like planets to judge by, middle {np.median(S[:, 3]):.0f}, fewest {int(S[:, 3].min())}')
print('\n3. The search\'s set against the best split of the planet\'s own true errors, EXACTLY the same nights:')
for k, n in KINDS: print(f'   no step, {k}: {int((c(Z[k], "wrong_truth_split") == 0).sum())} of {len(Z[k])}')
print(f'   the step on the six, errors of 1.0: {int((c(P1, "wrong_truth_split") == 0).sum())} of {len(P1)}; errors of 1.5: {int((c(P5, "wrong_truth_split") == 0).sum())} of {len(P5)}')
print('\n4. Fitting again by luck. The worse of the two ways within 0.04 degrees of the true place on 7 December (the table\'s were 0.033 and 0.039):')
MK = np.percentile(c(G, 'T'), 95)
for k, n in KINDS:
    X = Z[k]; w = np.maximum(c(X, 'again_dec7'), c(X, 'again_other_dec7')); t = c(X, 'T') >= MK; d = c(X, 'Tdec') >= PTD
    print(f'   no step, {k}: {int((w <= 0.04).sum())} of {len(X)}; of the {int(t.sum())} whose T passes the normal mark: {int((w[t] <= 0.04).sum())}; of the {int(d.sum())} whose Tdec is as large as the table\'s: within 0.04 in {int((w[d] <= 0.04).sum())}, nearer than the plain fit in {int((w[d] < c(X, "plain_dec7")[d]).sum())}')
for lab, X in (('errors of 1.0', P1), ('errors of 1.5', P5)):
    w = np.maximum(c(X, 'again_dec7'), c(X, 'again_other_dec7')); print(f'   the step on the six, {lab}: {int((w <= 0.04).sum())} of {len(X)}; Tdec at or above the normal planets\' 95th ({np.percentile(c(G, "Tdec"), 95):.2f}) in {int((c(X, "Tdec") >= np.percentile(c(G, "Tdec"), 95)).sum())}; T at or above its own ({MK:.2f}) in {int((c(X, "T") >= MK).sum())}')
