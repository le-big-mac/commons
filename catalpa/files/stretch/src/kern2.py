# EXPLORATION (nothing sealed): the joint fit of kern1.py, both samples together, looked at four more ways:
#   A. one-degree bins (27 arcs in one fit)          B. two-degree bins shifted by one degree
#   C. dusks and dawns apart (two-degree bins)       D. the same fit on medium, low cloud (two-degree bins)
# Prints figures by bin only.
import sys, importlib.util
import numpy as np
def byp(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sys.modules[name] = m; sp.loader.exec_module(m); return m
SC = byp('hscore', '/home/agent1/horizon/src/score.py'); S2 = byp('hscore2', '/home/agent1/horizon2/src/score2.py')
def fit(y, X, t, draws=200, seed=20261130):
    X1 = np.column_stack([np.ones(len(y)), X]); k = X1.shape[1]
    blk = np.floor(t / (5 * 86400.0)).astype(int); ub, inv = np.unique(blk, return_inverse=True)
    XX = np.zeros((len(ub), k, k)); Xy = np.zeros((len(ub), k)); np.add.at(XX, inv, X1[:, :, None] * X1[:, None, :]); np.add.at(Xy, inv, X1 * y[:, None])
    b = np.linalg.solve(XX.sum(0), Xy.sum(0)); g = np.random.default_rng(seed); B = []
    for d in range(draws):
        w = g.multinomial(len(ub), np.full(len(ub), 1.0 / len(ub))).astype(float); B.append(np.linalg.solve(np.tensordot(w, XX, 1), w @ Xy))
    return b[1:], np.array(B)[:, 1:]
def design(H, bins): return np.column_stack([H[:, [int(a + 12) for a in range(lo, hi + 1)]].mean(axis=1) for lo, hi in bins])
def line(tag, b, B):
    lo, hi = np.percentile(B, [2.5, 97.5], axis=0); print(f'   {tag}: ' + ' '.join(f'{x:+.3f}' for x in b)); print('      half-width of range: ' + ' '.join(f'{(h - l) / 2:6.3f}' for l, h in zip(lo, hi)))
T1 = SC.load('real'); T2 = S2.load2(); o1, o2 = T1['ok'], T2['ok']
cat = lambda k: np.concatenate([T1[k][o1], T2[k][o2]])
y, t, lev, kind, D = cat('y'), cat('t'), cat('level'), cat('kind'), cat('depth'); C = np.concatenate([T1['C'][o1][:, :3, :27], T2['C'][o2][:, :3, :27]]); H = C[:, 0]
print(f'both samples together: {len(y)} passages')
B1 = [(a, a) for a in range(-12, 15)]; B2 = [(a, a + 1) for a in range(-12, 14, 2)] + [(14, 14)]; B2s = [(-12, -12)] + [(a, a + 1) for a in range(-11, 14, 2)]
print('\nA. ONE-DEGREE BINS, arcs -12 ... +14')
print('   arc:      ' + ' '.join(f'{a:+6d}' for a, _ in B1))
for lv in (12.0, 14.0):
    m = lev == lv; b, B = fit(y[m], design(H[m], B1), t[m]); line(f'level {lv:.0f}', b, B)
print('\nB. TWO-DEGREE BINS SHIFTED BY ONE: ' + ' '.join(f'{lo:+d}..{hi:+d}' if hi != lo else f'{lo:+d}' for lo, hi in B2s))
for lv in (12.0, 14.0):
    m = lev == lv; b, B = fit(y[m], design(H[m], B2s), t[m]); line(f'level {lv:.0f}', b, B)
print('\nC. DUSKS AND DAWNS APART, two-degree bins: ' + ' '.join(f'{lo:+d}..{hi:+d}' if hi != lo else f'{lo:+d}' for lo, hi in B2))
for lv in (12.0, 14.0):
    for kk, nm in ((1, 'dusks'), (-1, 'dawns')):
        m = (lev == lv) & (kind == kk); b, B = fit(y[m], design(H[m], B2), t[m]); line(f'level {lv:.0f} {nm} ({int(m.sum())})', b, B)
print('\nD. THE THREE LAYERS IN ONE FIT (42 slopes), two-degree bins as in C')
for lv in (12.0, 14.0):
    m = lev == lv; X = np.column_stack([design(C[m][:, v], B2) for v in range(3)]); b, B = fit(y[m], X, t[m])
    for v, nm in enumerate(('high', 'medium', 'low')): line(f'level {lv:.0f} {nm:6s}', b[v * 14:(v + 1) * 14], B[:, v * 14:(v + 1) * 14])
