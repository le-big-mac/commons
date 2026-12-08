#!/usr/bin/env python3
# A look made on 8 December 2026, AFTER the fifth sheet was sealed, scored and published, at three faults that fresh readers of its first draft named and
# that neither the checker nor I had seen (~/second/, the plan P10; the checker's list of them is ~/second/after/checker-other-items.tsv):
#   (a) the true pairing is averaged over all squares, each shifted pairing only over the squares that have a partner at that shift;
#   (b) the slope is a straight line fitted to a turning that wraps at 45 degrees;
#   (c) the alignment carries the strength R, so it could beat the shifts with no shared turning if road grids are stronger where churches keep nearer the compass.
# Nothing here was sealed. It reads what the sealed program reads, through the sealed program's own functions.
import sys, os, numpy as np
sys.path.insert(0, os.path.expanduser('~/orient/roads')); sys.argv = ['x', 'none']
import score_roads as SR
sq = SR.read(); keys = sorted(sq); ix = {k: i for i, k in enumerate(keys)}; o = np.array([sq[k]['o'] for k in keys]); lvl = np.array([sq[k]['level'] for k in keys]); H = np.array([sq[k]['roads'] for k in keys])
SETS = {'far lanes (Q1)': H[:, (1, 3)][:, :, 1:].sum((1, 2)), 'streets near a church (Q2)': H[:, 0, 0]}
PAIRS = {}
for dy, dx in SR.SHIFTS: PAIRS[(dy, dx)] = np.array([(i, ix[(k[0] + dy, k[1] + dx)]) for i, k in enumerate(keys) if (k[0] + dy, k[1] + dx) in ix])
def shifts(val_own, val_shift, ok, least=40):
    """for each shift: the mean over the squares that have a partner there, of the own-churches value and of the shifted value; SAME squares on both sides"""
    out = []
    for s, pr in PAIRS.items():
        if len(pr) == 0: continue
        i_, j_ = pr.T; m = ok[i_]
        if m.sum() >= least: out.append((float(np.mean(val_own(i_[m]))), float(np.mean(val_shift(i_[m], j_[m])))))
    return np.array(out)
def report(name, h, sel=None):
    R, rho, tot = SR.grain(h); ok = tot >= 200000.0
    if sel is not None: ok = ok & sel
    al = lambda i, j=None: R[i] * np.cos(np.radians(4 * (rho[i] - o[i if j is None else j])))
    a0 = float(np.mean(al(np.where(ok)[0]))); S = shifts(lambda i: al(i), lambda i, j: al(i, j), ok)
    print(f'{name}: {int(ok.sum())} squares')
    print(f'   as sealed: own churches {a0:+.4f} over all squares; shifts that give as much: {int((S[:, 1] >= a0).sum())} of {len(S)}')
    print(f'   (a) over the SAME squares at each shift: own less shifted, mean {np.mean(S[:, 0] - S[:, 1]):+.4f}; shifts where the shifted pairing gives as much as the own pairing of those same squares: {int((S[:, 1] >= S[:, 0]).sum())} of {len(S)}')
    c = lambda i, j=None: np.cos(np.radians(4 * (rho[i] - o[i if j is None else j])))
    S2 = shifts(lambda i: c(i), lambda i, j: c(i, j), ok)
    print(f'   (c) with no weight by strength (the cosine alone), same squares: own {np.mean(S2[:, 0]):+.4f}, shifted {np.mean(S2[:, 1]):+.4f}; shifts where shifted gives as much: {int((S2[:, 1] >= S2[:, 0]).sum())} of {len(S2)}')
    k = lambda i, j=None: R[i] * np.cos(np.radians(4 * (0.0 - o[i if j is None else j])))
    S3 = shifts(lambda i: k(i), lambda i, j: k(i, j), ok)
    print(f'   (c) the roads\' turning put at the compass (rho = 0) but their strength kept: own less shifted, mean {np.mean(S3[:, 0] - S3[:, 1]):+.4f} (against {np.mean(S[:, 0] - S[:, 1]):+.4f} with the true turning); shifts where shifted gives as much: {int((S3[:, 1] >= S3[:, 0]).sum())} of {len(S3)}')
    return R, rho, ok
def wslope(w, x, y): return (np.sum(w * x * y) - np.sum(w * x) * np.sum(w * y) / np.sum(w)) / (np.sum(w * x * x) - np.sum(w * x) ** 2 / np.sum(w))
def slopes(name, R, rho, ok):
    print(f'{name}: the slope of the roads\' turning on the churches\'')
    def run(label, m, fx, fy):
        b0 = wslope(R[m], fx(o[m]), fy(rho[m])); sh = []
        for s, pr in PAIRS.items():
            if len(pr) == 0: continue
            i_, j_ = pr.T; mm = m[i_]
            if mm.sum() >= 40: sh.append((wslope(R[i_[mm]], fx(o[i_[mm]]), fy(rho[i_[mm]])), wslope(R[i_[mm]], fx(o[j_[mm]]), fy(rho[i_[mm]]))))
        sh = np.array(sh); print(f'   {label}: {int(m.sum())} squares; slope {b0:+.3f}; with churches elsewhere, mean {np.mean(sh[:, 1]):+.3f}; shifts where the shifted slope is as large as the own slope of the same squares: {int((sh[:, 1] >= sh[:, 0]).sum())} of {len(sh)}')
    ident = lambda v: v; s4 = lambda v: np.degrees(np.sin(np.radians(4 * v))) / 4.0
    run('as sealed (a straight line; the turning runs -45 to 45)', ok, ident, ident)
    print(f'      squares whose roads\' turning lies beyond 35 degrees either way (near the wrap): {int((ok & (np.abs(rho) > 35)).sum())}; beyond 30: {int((ok & (np.abs(rho) > 30)).sum())}')
    run('(b) without the squares beyond 30 degrees', ok & (np.abs(rho) <= 30), ident, ident)
    run('(b) on the sine of four times the angle, which does not jump at the wrap (1 if the roads turn exactly as the churches)', ok, s4, s4)
R, rho, ok = report('far lanes (Q1)', SETS['far lanes (Q1)']); slopes('far lanes (Q3, Q4)', R, rho, ok)
report('streets near a church (Q2)', SETS['streets near a church (Q2)'])
report('far lanes in squares where half or more of the church sites are level (Q5)', SETS['far lanes (Q1)'], lvl >= 0.5)
