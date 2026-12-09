#!/usr/bin/env python3
# AFTER the run, and not in any plan. The search of the table alone could not tell a step from a slow wander. Can the TRUE places?
# The nineteen declination errors (printed less true, from ~/ceres/out/score-real.out) are laid against two accounts of them:
#   STEP   : two levels, the nights of one level being one or two runs of consecutive nights (the narrow family of the plan, 3,213 sets),
#            with independent normal scatter about the levels;
#   WANDER : one level, and errors linked from night to night: a share w of the variance wanders (link exp(-days/tau)), the rest is
#            independent; tau from half a day to forty days, w from a tenth to the whole.
# D = the best log-likelihood under STEP less the best under WANDER. The measure was chosen after the figures were seen (I knew of the
# two jumps of four seconds between nights one day apart), so it is tried FIRST where the answer is known:
#   stepwander.py plant     made-up errors on Piazzi's nineteen nights: wanders of several lengths and shares (no step), and steps
#   stepwander.py real      Piazzi's errors, set against those, and against errors drawn from each account as fitted to them
#   stepwander.py wide      (after the checker's nineteenth report) the same with the step's nights taken from other families: the plan's wide
#                           family (one to three runs, single nights allowed: fixed by a rule that owes nothing to the answer) and single runs
import os, sys, re, math, numpy as np
sys.path.insert(0, os.path.expanduser('~/ceres/src')); sys.path.insert(0, os.path.expanduser('~/ceres/edge')); mode = sys.argv[1]; sys.argv = sys.argv[:1]
import obs
O = obs.load(); ND = [i for i, o in enumerate(O) if not o['est']]; NN = 19; assert len(ND) == NN; TT = np.array([O[i]['t'] for i in ND]); DT = np.abs(TT[:, None] - TT[None, :])
def narrow():
    out = []; runs = [(a, b) for a in range(NN) for b in range(a + 1, NN)]
    for a, b in runs:
        if NN - (b - a + 1) >= 2: out.append(tuple(range(a, b + 1)))
    for a, b in runs:
        for c, d in runs:
            if c >= b + 2 and NN - (b - a + 1) - (d - c + 1) >= 2: out.append(tuple(range(a, b + 1)) + tuple(range(c, d + 1)))
    return out
SN = narrow(); assert len(SN) == 3213; IN = np.zeros((NN, len(SN)))
for n, S in enumerate(SN): IN[list(S), n] = 1.0
CNT = IN.sum(0); SIX = [O[i]['date'][5:] in ('01-01', '01-02', '01-03', '02-02', '02-05', '02-08') for i in ND]
TAUS = [0.5, 1, 1.5, 2, 3, 4, 5, 7, 10, 14, 20, 30, 40]; WS = [0.1, 0.25, 0.4, 0.55, 0.7, 0.85, 1.0]; GRID = []
for tau in TAUS:
    for w in WS:
        C = w * np.exp(-DT / tau) + (1 - w) * np.eye(NN) + 1e-9 * np.eye(NN); Ci = np.linalg.inv(C); one = np.ones(NN); GRID.append((tau, w, Ci, float(np.linalg.slogdet(C)[1]), Ci @ one, float(one @ Ci @ one)))
def step_ll(E):
    """E: sets of errors (m, 19). The best two-level split of each: (log-likelihood, index of the set, the step)"""
    Ec = E - E.mean(1, keepdims=True); s = Ec @ IN; bss = s * s * NN / (CNT * (NN - CNT)); k = bss.argmax(1); tss = (Ec ** 2).sum(1); rss = np.maximum(tss - bss[np.arange(len(E)), k], 1e-12)
    d = s[np.arange(len(E)), k] * NN / (CNT[k] * (NN - CNT[k])); return -0.5 * NN * (np.log(2 * math.pi * rss / NN) + 1), k, d
def wander_ll(E):
    best = np.full(len(E), -np.inf); arg = np.zeros(len(E), int)
    for g, (tau, w, Ci, ld, c1, c11) in enumerate(GRID):
        mu = (E @ c1) / c11; R = E - mu[:, None]; qf = np.einsum('ij,jk,ik->i', R, Ci, R); ll = -0.5 * (NN * (np.log(2 * math.pi * qf / NN) + 1) + ld); m = ll > best; best[m] = ll[m]; arg[m] = g
    return best, arg
def D(E):
    ls, k, d = step_ll(E); lw, g = wander_ll(E); return ls - lw, k, d, g
def draw_wander(rng, m, tau, w, s):
    C = w * np.exp(-DT / tau) + (1 - w) * np.eye(NN); L = np.linalg.cholesky(C + 1e-9 * np.eye(NN)); return s * (rng.standard_normal((m, NN)) @ L.T)
def draw_step(rng, m, mask, d, s): return s * rng.standard_normal((m, NN)) + d * np.asarray(mask, float)[None, :]
q = lambda v, p: float(np.percentile(v, p)); M = 20000
def differ(S, mask):
    w = sum(1 for j in range(NN) if (j in S) != bool(mask[j])); return min(w, NN - w)
if mode == 'plant':
    rng = np.random.default_rng(91); print(f'made-up errors on the nineteen nights, {M} sets of each kind; D = best log-likelihood under STEP less best under WANDER')
    print('NO step, a wander (length in days, share wandering; total scatter 2.4 sec, though D does not feel the size):')
    marks = {}
    for tau in (1, 2, 5, 10, 20):
        for w in (0.5, 1.0):
            d_, k, _, _ = D(draw_wander(rng, M, tau, w, 2.4)); marks[(tau, w)] = q(d_, 95); print(f'   {tau:4.0f} d, share {w:.1f}: D middle {q(d_, 50):+.2f}; 95th in 100 {q(d_, 95):+.2f}; 99th {q(d_, 99):+.2f}; 999th in 1,000 {q(d_, 99.9):+.2f}; largest {d_.max():+.2f}')
    d_, _, _, _ = D(draw_wander(rng, M, 1.0, 0.0, 2.4)); print(f'   no link at all (independent errors): D middle {q(d_, 50):+.2f}; 95th {q(d_, 95):+.2f}; 99th {q(d_, 99):+.2f}; 999th in 1,000 {q(d_, 99.9):+.2f}')
    top = max(marks.values()); print(f'   the highest of the ten wanders\' 95th marks: {top:+.2f}')
    print('a STEP of 4.56 sec on the six nights, independent scatter about the two levels:')
    for s in (0.8, 1.0, 1.5, 2.0):
        d_, k, dd, _ = D(draw_step(rng, M, SIX, 4.56, s)); ex = np.mean([differ(SN[j], SIX) == 0 for j in k[:2000]])
        print(f'   scatter {s:.1f}: D middle {q(d_, 50):+.2f} (5th {q(d_, 5):+.2f}, 95th {q(d_, 95):+.2f}); above the highest wander mark in {int((d_ > top).sum())} of {M}; the best split is exactly the six in {ex * 100:.0f} of 100 (first 2,000)')
elif mode == 'real':
    txt = open(os.path.expanduser('~/ceres/out/score-real.out')).read(); blk = txt[txt.index('the rows against the truth'):]; E = []
    for i in ND:
        m = re.search(r'\n\s+' + O[i]['date'] + r'\s+([+-][\d.]+)x?\s+([+-][\d.]+)x?', blk); assert m, O[i]['date']; E.append(float(m.group(2)))
    E = np.array(E)[None, :]; assert E.shape == (1, NN); print('the nineteen declination errors (printed less true, sec): ' + ' '.join(f'{v:+.1f}' for v in E[0]))
    d0, k, dd, g = D(E); S = SN[int(k[0])]; tau, w = GRID[int(g[0])][:2]; ls, _, _ = step_ll(E); rss = math.sqrt(float(((E - E.mean()) ** 2).sum() - (((E - E.mean()) @ IN)[0, k[0]] ** 2) * NN / (CNT[k[0]] * (NN - CNT[k[0]]))) / NN)
    print(f'STEP, best: the nights {", ".join(O[ND[j]]["date"][5:] for j in S)} stand {dd[0]:+.2f} sec from the rest, scatter about the two levels {rss:.2f} sec; against the six: {differ(S, SIX)} of 19 on the wrong side')
    print(f'WANDER, best: length {tau} days, share wandering {w}; total scatter {E.std():.2f} sec')
    print(f'D = {d0[0]:+.2f}')
    rng = np.random.default_rng(92); print(f'how often made-up errors with NO step give a D as large ({M} sets of each kind):')
    for lab, X in [(f'the wander as fitted ({tau} d, share {w})', draw_wander(rng, M, tau, w, 1.0))] + [(f'a wander of {t} d, share {ww}', draw_wander(rng, M, t, ww, 1.0)) for t in (1, 2, 5, 10, 20) for ww in (0.5, 1.0)] + [('independent errors', draw_wander(rng, M, 1.0, 0.0, 1.0))]:
        dx, _, _, _ = D(X); kk = int((dx >= d0[0]).sum()); print(f'   {lab:38s}: {kk:5d} of {M}' + (f' (1 in {M / kk:.0f})' if kk else f' (fewer than 1 in {M})') + f'; their 95th {q(dx, 95):+.2f}, 99th {q(dx, 99):+.2f}')
    print('and where the real D lies among made-up errors WITH the step (4.56 sec on the six nights):')
    for s in (0.8, 1.0, 1.5, 2.0):
        dx, _, _, _ = D(draw_step(rng, M, SIX, 4.56, s)); print(f'   scatter {s:.1f}: D middle {q(dx, 50):+.2f} (5th {q(dx, 5):+.2f}, 95th {q(dx, 95):+.2f}); the real D is larger than {100 * float((dx < d0[0]).mean()):.0f} in 100 of them')
elif mode == 'wide':
    import itertools
    SW = []
    for k_ in (1, 2, 3):
        for cut in itertools.combinations(range(NN + 1), 2 * k_):
            S_ = tuple(j for q_ in range(k_) for j in range(cut[2 * q_], cut[2 * q_ + 1]))
            if len(S_) < NN: SW.append(S_)
    assert len(SW) == 43794; IW = np.zeros((NN, len(SW)))
    for n, S_ in enumerate(SW): IW[list(S_), n] = 1.0
    ONE = 168; FAM = {'narrow (one or two runs)': (IN, SN), 'wide (one to three runs, single nights)': (IW, SW), 'single runs': (IN[:, :ONE], SN[:ONE])}
    def step_fam(E, I):
        cnt = I.sum(0); out = np.empty(len(E)); arg = np.empty(len(E), int)
        for a in range(0, len(E), 500):
            X = E[a:a + 500]; Ec = X - X.mean(1, keepdims=True); s_ = Ec @ I; bss = s_ * s_ * NN / (cnt * (NN - cnt)); k = bss.argmax(1); rss = np.maximum((Ec ** 2).sum(1) - bss[np.arange(len(X)), k], 1e-12)
            out[a:a + 500] = -0.5 * NN * (np.log(2 * math.pi * rss / NN) + 1); arg[a:a + 500] = k
        return out, arg
    txt = open(os.path.expanduser('~/ceres/out/score-real.out')).read(); blk = txt[txt.index('the rows against the truth'):]; E = []
    for i in ND:
        m = re.search(r'\n\s+' + O[i]['date'] + r'\s+([+-][\d.]+)x?\s+([+-][\d.]+)x?', blk); E.append(float(m.group(2)))
    E = np.array(E)[None, :]; lw0, _ = wander_ll(E); D0 = {}
    for lab, (I, sets) in FAM.items():
        ls, k = step_fam(E, I); D0[lab] = float(ls[0] - lw0[0]); print(f"Piazzi's errors, {lab}: D = {D0[lab]:+.2f}; the best set: {', '.join(O[ND[j]]['date'][5:] for j in sets[int(k[0])])}")
    rng = np.random.default_rng(93); print(f'how often made-up errors with NO step give a D as large as Piazzi\'s, family by family ({M} sets of each kind):')
    for lab, X in [('independent errors', draw_wander(rng, M, 1.0, 0.0, 1.0))] + [(f'a wander of {t} d, share {ww}', draw_wander(rng, M, t, ww, 1.0)) for t in (1, 2, 5, 10, 20) for ww in (0.5, 1.0)]:
        lw, _ = wander_ll(X); row = []
        for fl, (I, sets) in FAM.items():
            ls, _ = step_fam(X, I); kk = int(((ls - lw) >= D0[fl]).sum()); row.append(f'{fl.split(" (")[0]}: {kk} of {M} (1 in {(M + 1) / (kk + 1):.0f})')
        print(f'   {lab:30s}: ' + '; '.join(row))
