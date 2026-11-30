# EXPLORATION (nothing sealed): which stretch of the line toward the Sun matters ON ITS OWN? The sheets' pictures give
# the slope at each distance alone, and cloud comes in wide fields, so every point speaks for its neighbours. Here the
# high cover at all the sampled arcs goes into ONE fit (two-degree bins), level by level, so that each bin's figure is
# what full cover there goes with when the other bins are held as they are.
#   kern1.py            both samples, real cloud
#   kern1.py plant      the first sample's cloud of five years earlier, with a made-up box put into the anomalies
# Prints figures by bin only (no meter, no place).
import sys, importlib.util
import numpy as np
def byp(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sys.modules[name] = m; sp.loader.exec_module(m); return m
SC = byp('hscore', '/home/agent1/horizon/src/score.py'); S2 = byp('hscore2', '/home/agent1/horizon2/src/score2.py')
ARCS = np.arange(-12, 15, 1.0); BINS = [(a, a + 1) for a in range(-12, 14, 2)] + [(14, 14)]          # 13 pairs and the last arc alone
def design(H):
    return np.column_stack([H[:, [int(a + 12) for a in range(lo, hi + 1)]].mean(axis=1) for lo, hi in BINS])
def fit(y, X, t, draws=300, seed=20261130):
    X1 = np.column_stack([np.ones(len(y)), X]); k = X1.shape[1]
    blk = np.floor(t / (5 * 86400.0)).astype(int); ub, inv = np.unique(blk, return_inverse=True)
    XX = np.zeros((len(ub), k, k)); Xy = np.zeros((len(ub), k)); np.add.at(XX, inv, X1[:, :, None] * X1[:, None, :]); np.add.at(Xy, inv, X1 * y[:, None])
    b = np.linalg.solve(XX.sum(0), Xy.sum(0)); g = np.random.default_rng(seed); B = []
    for d in range(draws):
        w = g.multinomial(len(ub), np.full(len(ub), 1.0 / len(ub))).astype(float); B.append(np.linalg.solve(np.tensordot(w, XX, 1), w @ Xy))
    return b[1:], np.array(B)[:, 1:]
def show(name, y, H, t, lev, D):
    print(f'\n{name}')
    print('   bin (degrees from the meter, + toward the Sun): ' + ' '.join(f'{lo:+d}..{hi:+d}' if hi != lo else f'{lo:+d}' for lo, hi in BINS))
    for lv in (12.0, 14.0):
        m = lev == lv; b, B = fit(y[m], design(H[m]), t[m]); lo, hi = np.percentile(B, [2.5, 97.5], axis=0)
        print(f'   level {lv:.0f} (Sun {np.median(D[m]):.1f} down; {int(m.sum())} passages): ' + ' '.join(f'{x:+.3f}' for x in b))
        print('      low end of range:                          ' + ' '.join(f'{x:+.3f}' for x in lo))
        print('      high end of range:                         ' + ' '.join(f'{x:+.3f}' for x in hi))
        clear = [(BINS[i], b[i]) for i in range(len(b)) if hi[i] < 0]
        print(f'      sum of all bins {b.sum():+.3f} ({np.percentile(B.sum(1), 2.5):+.3f} to {np.percentile(B.sum(1), 97.5):+.3f}); bins whose range is wholly below nought: ' + ', '.join(f'{lo_:+d}..{hi_:+d}' for (lo_, hi_), v in clear))
        c = np.array([(lo_ + hi_) / 2 for lo_, hi_ in BINS]); neg = np.minimum(b, 0); cen = (c * neg).sum() / neg.sum(); cd = [(c * np.minimum(bb, 0)).sum() / np.minimum(bb, 0).sum() for bb in B]
        print(f'      weighted middle of the negative bins: {cen:.2f} degrees ({np.percentile(cd, 2.5):.2f} to {np.percentile(cd, 97.5):.2f})')
if len(sys.argv) > 1 and sys.argv[1] == 'plant':
    T = SC.load('shifted'); ok = T['ok']; H = T['C'][ok][:, 0, :27]; y = T['y'][ok].copy(); t = T['t'][ok]; lev = T['level'][ok]; D = T['depth'][ok]
    show('TRIAL, nothing put in: the first sample with the cloud of five years earlier', y, H, t, lev, D)
    box = H[:, [int(a + 12) for a in range(3, 8)]].mean(axis=1)                     # arcs +3 ... +7, full cover there = -0.20
    show('TRIAL, a box put in: -0.20 degree for full high cover over arcs +3 to +7 (so bins +2..+3: -0.04, +4..+5: -0.08, +6..+7: -0.08), nothing elsewhere', np.clip(y - 0.20 * box, -0.3, 0.3), H, t, lev, D)
else:
    T = SC.load('real'); ok = T['ok']; show('THE FIRST SAMPLE (2024 to 2026), real cloud', T['y'][ok], T['C'][ok][:, 0, :27], T['t'][ok], T['level'][ok], T['depth'][ok])
    T = S2.load2(); ok = T['ok']; show('THE SECOND SAMPLE (2016 to 2023), real cloud', T['y'][ok], T['C'][ok][:, 0, :27], T['t'][ok], T['level'][ok], T['depth'][ok])
