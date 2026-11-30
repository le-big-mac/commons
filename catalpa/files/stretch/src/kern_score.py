# Which stretch of the line toward the Sun matters on its own, and how its two ends move as the Sun sinks.
# For each brightness level: ONE least-squares fit of the twilight's anomaly on the high cloud cover at every sampled arc
# (-6 ... +18 degrees from the meter, + toward the Sun; 25 slopes and a constant). A slope is what full cover at that arc
# goes with when the cover at every other arc is held as it is (degrees of the Sun's depth; negative = fainter).
# From the slopes b(a) of a level:
#   NEAR      b(-1) + b(0): cloud over the meter and a degree behind it
#   FIRST     b(+1): the first arc toward the Sun
#   DEPTH     the stretch's depth P and its OUTER END E, from the step that fits b(+3) ... b(+18) best: b(a) = P * w(a),
#             w = 1 for arcs wholly inside E, 0 for arcs wholly beyond, the share inside for the arc that holds E
#             (an arc a stands for a - 0.5 ... a + 0.5); E is tried from 3.0 to 17.5 in steps of 0.05
#   SUM       b(+1) + ... + b(+18): full cover all the way toward the Sun
#   AWAY      b(-6) + ... + b(-2): full cover on the side away from the Sun
#   INNER, OUTER   the mean of b(+3), b(+4), b(+5) and the mean of b(+8), b(+9), b(+10)
#   REACH     the arc at which the running sum b(+1) + b(+2) + ... reaches 0.85 of SUM (straight-line within the arc that
#             crosses it; an arc a stands for a - 0.5 ... a + 0.5): a second measure of the far end, which does not
#             care whether the end is sharp (the checker's; for a level stretch from arc +1 to E it is 0.5 + 0.85 (E - 0.5))
# Across the levels: the slope of E against the Sun's depth in the middle of the level's passages (least squares over the
# levels), and the mean of E less that depth.
# Ranges: the middle 95 in 100 of DRAWS fits on five-day blocks of time drawn with replacement, the same blocks for every
# level in a draw; seed 20261130.
#   kern_score.py trial [none | moving | fixed]   the first set's cloud of five years earlier, with a made-up stretch put in
#   kern_score.py real                            both sets, the cloud of each passage's own hour
#   kern_score.py real first | reserve            one set alone
#   kern_score.py real dusks | dawns              both sets, the dusks or the dawns alone
# After the scoring as the lines have it (anomalies beyond 0.3 counted as 0.3), 'real' prints the same once more with the cut
# at 1.0: NOT SCORED, to show what the cut does to SUM, DEPTH and NEAR at the deeper levels.
# Prints figures by level and arc only (no meter, no place).
import sys, importlib.util
import numpy as np
def byp(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sys.modules[name] = m; sp.loader.exec_module(m); return m
KS = byp('ksample', '/home/agent1/kernel/src/kern_sample.py')
ARCS = KS.ARCS; LEVELS = (10.0, 11.0, 13.0, 15.0, 16.0); BLOCK = 5 * 86400.0; DRAWS = 1000; SEED = 20261130; EGRID = np.arange(3.0, 17.5001, 0.05)
IA = {int(a): i for i, a in enumerate(ARCS)}
def load(which, mode):
    R = KS.table(which); H = np.load(f'/home/agent1/kernel/out/cloud_{which}_{mode}.npz')['H'].astype(float); assert len(R) == len(H)
    return dict(t=np.array([r[2] for r in R]), kind=np.array([r[3] for r in R]), level=np.array([r[4] for r in R]), depth=np.array([r[5] for r in R]), y=np.clip(np.array([r[6] for r in R]), -0.3, 0.3), raw=np.array([r[6] for r in R]), H=H, ok=~np.isnan(H).any(axis=1))
def both(parts):
    return {k: np.concatenate([p[k] for p in parts]) for k in parts[0]}
def wstep(e, arcs): return np.clip(e + 0.5 - arcs, 0.0, 1.0)
A3 = np.arange(3, 19, 1.0); W3 = np.array([wstep(e, A3) for e in EGRID]); W3n = (W3 ** 2).sum(axis=1)
def edge(b):
    """the step that fits b(+3) ... b(+18) best: returns its outer end E and its depth P"""
    v = b[[IA[int(a)] for a in A3]]; P = W3 @ v / W3n; err = ((v[None, :] - P[:, None] * W3) ** 2).sum(axis=1); k = int(np.argmin(err)); return EGRID[k], P[k]
def reach(b, q=0.85):
    v = b[[IA[a] for a in range(1, 19)]]; c = np.cumsum(v); tot = c[-1]
    if tot >= 0: return np.nan                                  # no stretch: no reach
    k = int(np.argmax(c <= q * tot)); prev = c[k - 1] if k > 0 else 0.0
    return (k + 1) - 0.5 + (q * tot - prev) / (c[k] - prev)
def measures(b):
    E, P = edge(b); return np.array([b[IA[-1]] + b[IA[0]], b[IA[1]], P, E, b[[IA[a] for a in range(1, 19)]].sum(), b[[IA[a] for a in range(-6, -1)]].sum(), b[[IA[a] for a in (3, 4, 5)]].mean(), b[[IA[a] for a in (8, 9, 10)]].mean(), reach(b)])
def score(T, title, levels=LEVELS):
    ok = T['ok']; print(title); print(f'passages with cloud at every arc: {int(ok.sum())} of {len(ok)}')
    blk = np.floor(T['t'] / BLOCK).astype(int); ub = np.unique(blk[ok]); nb = len(ub); k = len(ARCS) + 1; XX = {}; Xy = {}; D = {}; N = {}
    for lv in levels:
        m = ok & (T['level'] == lv); N[lv] = int(m.sum()); D[lv] = float(np.median(T['depth'][m])) if N[lv] else np.nan
        X1 = np.column_stack([np.ones(N[lv]), T['H'][m]]); y = T['y'][m]; inv = np.searchsorted(ub, blk[m]); o = np.argsort(inv, kind='stable'); X1, y, inv = X1[o], y[o], inv[o]
        cut = np.searchsorted(inv, np.arange(nb + 1)); XX[lv] = np.zeros((nb, k, k)); Xy[lv] = np.zeros((nb, k))
        for j in range(nb):
            a, c = cut[j], cut[j + 1]
            if c > a: XX[lv][j] = X1[a:c].T @ X1[a:c]; Xy[lv][j] = X1[a:c].T @ y[a:c]
    g = np.random.default_rng(SEED); Wt = [np.ones(nb)] + [g.multinomial(nb, np.full(nb, 1.0 / nb)).astype(float) for d in range(DRAWS)]
    B = {lv: np.array([np.linalg.solve(np.tensordot(w, XX[lv], 1), w @ Xy[lv])[1:] for w in Wt]) for lv in levels}          # row 0 is the fit itself
    M = {lv: np.array([measures(b) for b in B[lv]]) for lv in levels}
    rng = lambda x: (np.nanpercentile(x[1:], 2.5), np.nanpercentile(x[1:], 97.5))
    print(f'five-day blocks: {nb}; draws: {DRAWS}')
    print('\n1. THE SLOPES, arc by arc (degrees of the Sun\'s depth for full high cover at that arc, the other arcs held)')
    print('   arc:                       ' + ' '.join(f'{int(a):+6d}' for a in ARCS))
    for lv in levels:
        print(f'   level {lv:.0f} (Sun {D[lv]:.2f} down; {N[lv]:6d}): ' + ' '.join(f'{x:+.3f}' for x in B[lv][0]))
        print('      half-width of the range:   ' + ' '.join(f'{(np.percentile(B[lv][1:, i], 97.5) - np.percentile(B[lv][1:, i], 2.5)) / 2:6.3f}' for i in range(len(ARCS))))
    print('\n2. THE MEASURES, level by level')
    for lv in levels:
        f = M[lv][0]; r = [rng(M[lv][:, i]) for i in range(9)]
        print(f'   level {lv:.0f} (Sun {D[lv]:.2f} down): NEAR {f[0]:+.4f} ({r[0][0]:+.4f} to {r[0][1]:+.4f}); FIRST {f[1]:+.4f} ({r[1][0]:+.4f} to {r[1][1]:+.4f}); DEPTH {f[2]:+.4f} ({r[2][0]:+.4f} to {r[2][1]:+.4f}); OUTER END {f[3]:.2f} ({r[3][0]:.2f} to {r[3][1]:.2f}), less the Sun\'s depth {f[3] - D[lv]:+.2f} ({r[3][0] - D[lv]:+.2f} to {r[3][1] - D[lv]:+.2f}); SUM {f[4]:+.4f} ({r[4][0]:+.4f} to {r[4][1]:+.4f}); AWAY {f[5]:+.4f} ({r[5][0]:+.4f} to {r[5][1]:+.4f}); INNER {f[6]:+.4f}, OUTER {f[7]:+.4f}, INNER less half of OUTER {f[6] - f[7] / 2:+.4f} ({rng(M[lv][:, 6] - M[lv][:, 7] / 2)[0]:+.4f} to {rng(M[lv][:, 6] - M[lv][:, 7] / 2)[1]:+.4f}); REACH {f[8]:.2f} ({r[8][0]:.2f} to {r[8][1]:.2f})')
    if len(levels) >= 3:
        print('\n3. ACROSS THE LEVELS')
        use = [lv for lv in levels if rng(M[lv][:, 4])[1] < 0]; print(f'   levels whose SUM has a range wholly below nought (only these have an outer end that counts): {", ".join(f"{lv:.0f}" for lv in use) or "none"}')
        if len(use) < 4: print('   FEWER THAN FOUR SUCH LEVELS: the lines on the outer end are void'); return B, M, D
        d = np.array([D[lv] for lv in use]); E = np.array([M[lv][:, 3] for lv in use]); dc = d - d.mean(); sl = (dc[:, None] * (E - E.mean(axis=0))).sum(axis=0) / (dc ** 2).sum(); off = (E - d[:, None]).mean(axis=0)
        print(f'   THE OUTER END AGAINST THE SUN\'S DEPTH: slope {sl[0]:+.3f} degree a degree ({rng(sl)[0]:+.3f} to {rng(sl)[1]:+.3f}); the outer end less the Sun\'s depth, mean over the levels: {off[0]:+.2f} ({rng(off)[0]:+.2f} to {rng(off)[1]:+.2f})')
        da = np.array([D[lv] for lv in levels]); dc = da - da.mean()
        for nm, i in (('NEAR', 0), ('FIRST', 1), ('DEPTH', 2), ('SUM', 4), ('AWAY', 5)):
            V = np.array([M[lv][:, i] for lv in levels]); s2 = (dc[:, None] * (V - V.mean(axis=0))).sum(axis=0) / (dc ** 2).sum(); mn = V.mean(axis=0)
            print(f'   {nm}: mean over the levels {mn[0]:+.4f} ({rng(mn)[0]:+.4f} to {rng(mn)[1]:+.4f}); its slope against the Sun\'s depth {s2[0]:+.4f} a degree ({rng(s2)[0]:+.4f} to {rng(s2)[1]:+.4f})')
        Rc = np.array([M[lv][:, 8] for lv in use]); dcu = d - d.mean(); slr = (dcu[:, None] * (Rc - Rc.mean(axis=0))).sum(axis=0) / (dcu ** 2).sum()
        print(f'   REACH AGAINST THE SUN\'S DEPTH: slope {slr[0]:+.3f} degree a degree ({rng(slr)[0]:+.3f} to {rng(slr)[1]:+.3f})')
        if all(lv in use for lv in (10.0, 11.0, 15.0, 16.0)):
            for nm, i in (('REACH', 8), ('OUTER END', 3)):
                st = (M[11.0][:, i] - M[10.0][:, i]) + (M[16.0][:, i] - M[15.0][:, i]); print(f'   THE OUTERMOST STEPS TOGETHER, {nm}: at level 11 less at level 10, plus at level 16 less at level 15: {st[0]:+.2f} ({rng(st)[0]:+.2f} to {rng(st)[1]:+.2f}); the Sun\'s depth differs by {D[11.0] - D[10.0] + D[16.0] - D[15.0]:.2f}')
        lo, hi = use[0], use[-1]; dd = M[hi][:, 3] - M[lo][:, 3]
        print(f'   the outer end at level {hi:.0f} less at level {lo:.0f}: {dd[0]:+.2f} ({rng(dd)[0]:+.2f} to {rng(dd)[1]:+.2f}); the Sun\'s depth differs by {D[hi] - D[lo]:.2f}')
    return B, M, D
if __name__ == '__main__':
    if sys.argv[1] == 'trial':
        T = load('first', 'shifted'); what = sys.argv[2] if len(sys.argv) > 2 else 'none'; ok = T['ok']; title = 'TRIAL on the first set with the cloud of five years earlier, nothing put in'
        if what in ('moving', 'fixed'):
            e = T['depth'] + 3.0 if what == 'moving' else np.full(len(ok), 8.0); a = ARCS[None, :]; w = np.clip(e[:, None] + 0.5 - a, 0.0, 1.0) * (a >= 1); add = -0.035 * (w * np.nan_to_num(T['H'])).sum(axis=1) + 0.05 * np.nan_to_num(T['H'][:, IA[0]])
            T['y'] = np.clip(T['y'] + add, -0.3, 0.3); T['raw'] = T['raw'] + add
            title = 'TRIAL on the first set with the cloud of five years earlier, a made-up stretch put in: -0.035 a degree from arc +1 to ' + ("each passage's own Sun's depth + 3.0" if what == 'moving' else '8.0 at every level') + ', and +0.05 at arc 0'
        score(T, title); T['y'] = np.clip(T['raw'], -1.0, 1.0); print('\n' + '=' * 60); score(T, 'NOT SCORED: THE SAME WITH THE ANOMALIES CUT AT 1.0 INSTEAD OF 0.3')
    else:
        sets = [a for a in sys.argv[2:] if a in ('first', 'reserve')] or ['first', 'reserve']; kinds = [a for a in sys.argv[2:] if a in ('dusks', 'dawns')]; T = both([load(s, 'real') for s in sets])
        if kinds: T['ok'] = T['ok'] & (T['kind'] == (1 if kinds[0] == 'dusks' else -1))
        score(T, 'REAL CLOUD, ' + (' and '.join({'first': 'the first set (2024 to 2026)', 'reserve': 'the set of 2016 to 2023'}[s] for s in sets)) + (f', {kinds[0]} alone' if kinds else ''))
        T['y'] = np.clip(T['raw'], -1.0, 1.0); print('\n' + '=' * 60); score(T, 'NOT SCORED: THE SAME WITH THE ANOMALIES CUT AT 1.0 INSTEAD OF 0.3')
