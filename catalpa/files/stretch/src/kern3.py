# EXPLORATION (seen, nothing sealed): the measures of kern_score.py applied to the two levels already looked at
# (12 and 14), on the cloud sampled for the two sheets (arcs -12 ... +14, so the step is fitted to b(+3) ... b(+14)).
import sys, importlib.util
import numpy as np
def byp(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sys.modules[name] = m; sp.loader.exec_module(m); return m
SC = byp('hscore', '/home/agent1/horizon/src/score.py'); S2 = byp('hscore2', '/home/agent1/horizon2/src/score2.py')
ARCS = np.arange(-12, 15, 1.0); IA = {int(a): i for i, a in enumerate(ARCS)}; EG = np.arange(3.0, 13.5001, 0.05); A3 = np.arange(3, 15, 1.0)
W3 = np.array([np.clip(e + 0.5 - A3, 0, 1) for e in EG]); W3n = (W3 ** 2).sum(axis=1)
def measures(b):
    v = b[[IA[int(a)] for a in A3]]; P = W3 @ v / W3n; k = int(np.argmin(((v[None, :] - P[:, None] * W3) ** 2).sum(axis=1)))
    return np.array([b[IA[-1]] + b[IA[0]], b[IA[1]], P[k], EG[k], b[[IA[a] for a in range(1, 15)]].sum()])
def run(name, parts):
    cat = lambda f: np.concatenate([f(T, o) for T, o in parts]); y = cat(lambda T, o: T['y'][o]); t = cat(lambda T, o: T['t'][o]); lev = cat(lambda T, o: T['level'][o]); D = cat(lambda T, o: T['depth'][o]); H = cat(lambda T, o: T['C'][o][:, 0, :27])
    blk = np.floor(t / (5 * 86400.0)).astype(int); ub = np.unique(blk); nb = len(ub); g = np.random.default_rng(20261130); Wt = [np.ones(nb)] + [g.multinomial(nb, np.full(nb, 1.0 / nb)).astype(float) for d in range(400)]; M = {}
    print(f'\n{name}: {len(y)} passages')
    for lv in (12.0, 14.0):
        m = lev == lv; X1 = np.column_stack([np.ones(int(m.sum())), H[m]]); inv = np.searchsorted(ub, blk[m]); k = 28; XX = np.zeros((nb, k, k)); Xy = np.zeros((nb, k)); o = np.argsort(inv, kind='stable'); X1, yy, inv = X1[o], y[m][o], inv[o]; cut = np.searchsorted(inv, np.arange(nb + 1))
        for j in range(nb):
            a, c = cut[j], cut[j + 1]
            if c > a: XX[j] = X1[a:c].T @ X1[a:c]; Xy[j] = X1[a:c].T @ yy[a:c]
        Bm = np.array([measures(np.linalg.solve(np.tensordot(w, XX, 1), w @ Xy)[1:]) for w in Wt]); M[lv] = Bm; r = lambda i: (np.percentile(Bm[1:, i], 2.5), np.percentile(Bm[1:, i], 97.5)); d = np.median(D[m]); f = Bm[0]
        print(f'   level {lv:.0f} (Sun {d:.2f} down): NEAR {f[0]:+.4f} ({r(0)[0]:+.4f} to {r(0)[1]:+.4f}); FIRST {f[1]:+.4f} ({r(1)[0]:+.4f} to {r(1)[1]:+.4f}); DEPTH {f[2]:+.4f} ({r(2)[0]:+.4f} to {r(2)[1]:+.4f}); OUTER END {f[3]:.2f} ({r(3)[0]:.2f} to {r(3)[1]:.2f}), less the Sun\'s depth {f[3] - d:+.2f}; SUM {f[4]:+.4f} ({r(4)[0]:+.4f} to {r(4)[1]:+.4f})')
    dd = M[14.0][:, 3] - M[12.0][:, 3]; print(f'   the outer end at level 14 less at level 12: {dd[0]:+.2f} ({np.percentile(dd[1:], 2.5):+.2f} to {np.percentile(dd[1:], 97.5):+.2f})')
T1 = SC.load('real'); T2 = S2.load2()
run('THE FIRST SET', [(T1, T1['ok'])]); run('THE SET OF 2016 TO 2023', [(T2, T2['ok'])]); run('BOTH', [(T1, T1['ok']), (T2, T2['ok'])])
