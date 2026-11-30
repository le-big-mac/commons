# Does cloud at the terminator darken a clear twilight overhead? The scoring of the sheet expectations-horizon.md.
#   score.py real                 the cloud of each passage's own hour (out/cloud_real.npz, and for part H the
#                                 fields a day later and a day earlier, out/cloud_real_p24.npz and _m24.npz)
#   score.py shifted [B]          the cloud of the same hour five years earlier (out/cloud_shifted.npz): no bearing on
#                                 these twilights; with B, an effect of B degrees for full high cloud at the terminator is
#                                 put into the anomalies first (a trial of the method)
# The twilight's figure: the anomaly of the Sun's depth at the passage of a level (degrees; negative = a fainter
# twilight than that meter's own of the weeks around), from the private tables of ~/breath/out; anomalies beyond 0.3
# are counted as 0.3. The cloud's figure at an arc x along the line toward the Sun (x > 0) or away (x < 0): the cover
# of a layer there, the mean of the three sampled points x-1, x, x+1 degrees (each already a mean over three quarters
# of a degree), read off by straight-line interpolation between the whole degrees sampled. D is the Sun's depth at the
# passage: the terminator lies D degrees toward the Sun.
# Every slope is from one pooled least-squares fit; its range is the middle 95 in 100 of 2000 fits on blocks of five
# days drawn with replacement (seed 20261130).
import sys, numpy as np
sys.path.insert(0, '/home/agent1/horizon/src'); import sample
SEED, DRAWS, BLOCK = 20261130, 2000, 5 * 86400.0
def load(pairing):
    R = sample.table(); Z = np.load(f'/home/agent1/horizon/out/cloud_{pairing}.npz'); C = np.concatenate([Z['C'].astype(float), Z['S'].astype(float)[:, None, :]], axis=1)          # layer 4: the satellites' total cloud
    T = dict(sample=np.array([r[0] for r in R]), t=np.array([r[2] for r in R]), kind=np.array([r[3] for r in R]), level=np.array([r[4] for r in R]), depth=np.array([r[5] for r in R]),
             y=np.clip(np.array([r[6] for r in R]), -0.3, 0.3), C=C, ok=~np.isnan(C[:, :4]).any(axis=(1, 2)), oks=~np.isnan(C).any(axis=(1, 2)))
    return T
def at(T, v, x):
    """cover of layer v at arc x (an array, one value a passage): three-point mean round x, by interpolation along the sampled arcs"""
    A = sample.ARCS; n = len(x); out = np.zeros(n); rows = np.arange(n)
    for dx in (-1.0, 0.0, 1.0):
        q = np.clip(x + dx, A[0], A[-1]); i = np.clip(np.floor(q - A[0]).astype(int), 0, len(A) - 2); f = q - (A[0] + i)
        out += (1 - f) * T['C'][rows, v, i] + f * T['C'][rows, v, i + 1]
    return out / 3.0
def fit(y, X, t, draws=DRAWS):
    """least squares with a constant; returns the slopes (without the constant) and the draws' slopes"""
    X1 = np.column_stack([np.ones(len(y)), X]); b = np.linalg.lstsq(X1, y, rcond=None)[0]
    blk = np.floor(t / BLOCK).astype(int); ub, inv = np.unique(blk, return_inverse=True); k = X1.shape[1]
    XX = np.zeros((len(ub), k, k)); Xy = np.zeros((len(ub), k))
    for j in range(len(ub)):
        m = inv == j; XX[j] = X1[m].T @ X1[m]; Xy[j] = X1[m].T @ y[m]
    rng = np.random.default_rng(SEED); B = np.empty((draws, k))
    for d in range(draws):
        c = np.bincount(rng.integers(0, len(ub), len(ub)), minlength=len(ub)).astype(float)
        B[d] = np.linalg.lstsq(np.tensordot(c, XX, 1), c @ Xy, rcond=None)[0]
    return b[1:], B[:, 1:]
def rng95(v): return np.percentile(v, [2.5, 97.5])
def line(name, est, draws): lo, hi = rng95(draws); return f'{name}: {est:+.4f} ({lo:+.4f} to {hi:+.4f})'
def trio(T, m, v=0):
    """the fit on cloud of one layer overhead, at the terminator and at the mirror point away from the Sun; returns (b0, bT, bA), draws"""
    D = T['depth'][m]; TT = dict(C=T['C'][m])
    X = np.column_stack([at(TT, v, np.zeros(m.sum())), at(TT, v, D), at(TT, v, -D)]); return fit(T['y'][m], X, T['t'][m])
def show(T, title):
    ok = T['ok']; print(title); print(f'passages: {int(ok.sum())} (level 12: {int((ok & (T["level"] == 12)).sum())}, level 14: {int((ok & (T["level"] == 14)).sum())}; dusks {int((ok & (T["kind"] > 0)).sum())}, dawns {int((ok & (T["kind"] < 0)).sum())}; in hand {int((ok & (T["sample"] == "inhand")).sum())}, new {int((ok & (T["sample"] == "new")).sum())})')
    names = ['high', 'medium', 'low', 'total']
    print('\nA. HIGH CLOUD: overhead, at the terminator, and at the mirror point away from the Sun, in one fit (degrees of the Sun\'s depth for full cover)')
    b, B = trio(T, ok); print('   all: ' + line('overhead', b[0], B[:, 0]) + '; ' + line('terminator', b[1], B[:, 1]) + '; ' + line('away', b[2], B[:, 2])); print('   ' + line('TERMINATOR LESS AWAY', b[1] - b[2], B[:, 1] - B[:, 2]))
    for lab, m in (('dusks', ok & (T['kind'] > 0)), ('dawns', ok & (T['kind'] < 0)), ('level 12', ok & (T['level'] == 12)), ('level 14', ok & (T['level'] == 14)), ('the sixteen in hand', ok & (T['sample'] == 'inhand')), ('the new meters', ok & (T['sample'] == 'new'))):
        b, B = trio(T, m); print(f'   {lab} ({int(m.sum())}): ' + line('terminator', b[1], B[:, 1]) + '; ' + line('away', b[2], B[:, 2]) + '; ' + line('terminator less away', b[1] - b[2], B[:, 1] - B[:, 2]))
    s = np.where(T['kind'][ok] > 0, 1.0, -1.0); Da = T['depth'][ok]; Ta = dict(C=T['C'][ok]); x0, xt, xa = at(Ta, 0, np.zeros(int(ok.sum()))), at(Ta, 0, Da), at(Ta, 0, -Da)
    b, B = fit(T['y'][ok], np.column_stack([s, x0, xt, xa, s * x0, s * xt, s * xa]), T['t'][ok])
    print('   dusks and dawns apart in one fit: ' + line("THE SUN'S SIDE (half the sum of the dusks' and the dawns' terminator less away)", b[2] - b[3], B[:, 2] - B[:, 3]) + '; ' + line("THE WEST'S SIDE (half their difference)", b[5] - b[6], B[:, 5] - B[:, 6]))
    print('\nB. THE THREE LAYERS TOGETHER: each layer at the terminator and away, six slopes in one fit')
    D = T['depth'][ok]; TT = dict(C=T['C'][ok]); X = np.column_stack([at(TT, v, s * D) for v in (0, 1, 2) for s in (1, -1)]); b, B = fit(T['y'][ok], X, T['t'][ok])
    for v in (0, 1, 2): print(f'   {names[v]}: ' + line('terminator', b[2 * v], B[:, 2 * v]) + '; ' + line('away', b[2 * v + 1], B[:, 2 * v + 1]) + '; ' + line('terminator less away', b[2 * v] - b[2 * v + 1], B[:, 2 * v] - B[:, 2 * v + 1]))
    print('\nC. THE PROFILE: high cloud at D + k degrees toward the Sun, and the same distance away from the Sun, each alone (one slope a fit, 400 draws), and the first less the second')
    prof = {}; half = {}
    for k in range(-4, 5):
        bt, Bt = fit(T['y'][ok], at(TT, 0, D + k)[:, None], T['t'][ok], 400); ba, Ba = fit(T['y'][ok], at(TT, 0, -(D + k))[:, None], T['t'][ok], 400); prof[k] = bt[0] - ba[0]; half[k] = (bt[0], ba[0])
        print(f'   k = {k:+d}: toward {bt[0]:+.4f} ({rng95(Bt[:, 0])[0]:+.4f} to {rng95(Bt[:, 0])[1]:+.4f});  away {ba[0]:+.4f} ({rng95(Ba[:, 0])[0]:+.4f} to {rng95(Ba[:, 0])[1]:+.4f});  ' + line('toward less away', bt[0] - ba[0], Bt[:, 0] - Ba[:, 0]))
    kmin = min(prof, key=prof.get); print(f'   the most negative "toward less away" is at k = {kmin:+d}; the most negative slope toward the Sun is {min(v[0] for v in half.values()):+.4f}; the most negative slope away, at k from -2 to +4, is {min(half[k][1] for k in range(-2, 5)):+.4f}')
    print('\nD. THE SIDES: high cloud at the terminator, at the mirror point, and at the two side points (one sampled point each, no three-point mean), in one fit')
    A = sample.ARCS; rows = np.arange(int(ok.sum())); i = np.clip(np.floor(D - A[0]).astype(int), 0, len(A) - 2); f = D - (A[0] + i); Ct = (1 - f) * TT['C'][rows, 0, i] + f * TT['C'][rows, 0, i + 1]
    ia = np.clip(np.floor(-D - A[0]).astype(int), 0, len(A) - 2); fa = -D - (A[0] + ia); Ca = (1 - fa) * TT['C'][rows, 0, ia] + fa * TT['C'][rows, 0, ia + 1]
    X = np.column_stack([Ct, Ca, TT['C'][:, 0, -2], TT['C'][:, 0, -1]]); b, B = fit(T['y'][ok], X, T['t'][ok]); sb, sB = 0.5 * (b[2] + b[3]), 0.5 * (B[:, 2] + B[:, 3])
    print('   ' + line('terminator', b[0], B[:, 0]) + '; ' + line('away', b[1], B[:, 1]) + '; ' + line('the sides (the mean of their two slopes)', sb, sB) + '; ' + line('TERMINATOR LESS SIDES', b[0] - sb, B[:, 0] - sB) + '; ' + line('AWAY LESS SIDES', b[1] - sb, B[:, 1] - sB))
    print('\nE. HOW OFTEN: share of the passages with high cloud over half at the terminator: ' + f'{100 * np.mean(at(TT, 0, D) > 0.5):.0f} in 100; mean high cover there {np.mean(at(TT, 0, D)):.2f}; how alike the cover at the terminator and away (correlation): {np.corrcoef(at(TT, 0, D), at(TT, 0, -D))[0, 1]:+.2f}; terminator and overhead: {np.corrcoef(at(TT, 0, D), at(TT, 0, np.zeros(len(D))))[0, 1]:+.2f}')
def show_sat(T):
    oks = T['oks']; D = T['depth'][oks]; TT = dict(C=T['C'][oks]); z = np.zeros(len(D))
    print(f'\nF. THE SATELLITES\' TOTAL CLOUD (CERES SYN1deg, one-degree cells; {int(oks.sum())} passages, to 31 August 2026): overhead, at the terminator and away, in one fit')
    b, B = fit(T['y'][oks], np.column_stack([at(TT, 4, z), at(TT, 4, D), at(TT, 4, -D)]), T['t'][oks]); print('   ' + line('overhead', b[0], B[:, 0]) + '; ' + line('terminator', b[1], B[:, 1]) + '; ' + line('away', b[2], B[:, 2])); print('   ' + line('TERMINATOR LESS AWAY', b[1] - b[2], B[:, 1] - B[:, 2]))
    b, B = trio(T, oks); print('   fit A (the reanalysis\'s high cloud) on these same passages: ' + line('terminator less away', b[1] - b[2], B[:, 1] - B[:, 2]))
    print('\nG. BOTH WITNESSES TOGETHER on those passages: the reanalysis\'s high cloud and the satellites\' total cloud, each at the terminator and away, four slopes in one fit')
    b, B = fit(T['y'][oks], np.column_stack([at(TT, 0, D), at(TT, 0, -D), at(TT, 4, D), at(TT, 4, -D)]), T['t'][oks])
    print('   high cloud (reanalysis): ' + line('terminator less away', b[0] - b[1], B[:, 0] - B[:, 1]) + ';  total cloud (satellites): ' + line('terminator less away', b[2] - b[3], B[:, 2] - B[:, 3]))
    print(f'   how alike the two witnesses are at the terminator (correlation): high cloud and the satellites\' total {np.corrcoef(at(TT, 0, D), at(TT, 4, D))[0, 1]:+.2f}; the reanalysis\'s own total and the satellites\' total {np.corrcoef(at(TT, 3, D), at(TT, 4, D))[0, 1]:+.2f}')
LAGDIR = '/home/agent1/horizon/out/'
def show_lag(T, pairing):
    import os
    print('\nH. A DAY LATER AND A DAY EARLIER: high cloud at the same points 24 hours after and 24 hours before the passage (cloud that cannot have stood in that twilight\'s light), as in fit A; then with the hour\'s own cloud in the same fit')
    for tag, lab in (('p24', 'a day later'), ('m24', 'a day earlier')):
        p = f'{LAGDIR}cloud_{pairing}_{tag}.npz'
        if not os.path.exists(p): print(f'   {lab}: no file'); continue
        C = np.load(p)['C'].astype(float); m = T['ok'] & ~np.isnan(C[:, 0, :]).any(axis=1); L = dict(C=C[m]); H = dict(C=T['C'][m]); D = T['depth'][m]; z = np.zeros(int(m.sum()))
        b, B = fit(T['y'][m], np.column_stack([at(L, 0, z), at(L, 0, D), at(L, 0, -D)]), T['t'][m])
        print(f'   {lab} ({int(m.sum())} passages): ' + line('terminator', b[1], B[:, 1]) + '; ' + line('away', b[2], B[:, 2]) + '; ' + line('TERMINATOR LESS AWAY', b[1] - b[2], B[:, 1] - B[:, 2]))
        b, B = fit(T['y'][m], np.column_stack([at(H, 0, D), at(H, 0, -D), at(L, 0, D), at(L, 0, -D)]), T['t'][m])
        print(f'      with the hour\'s own cloud in the same fit: the hour\'s ' + line('terminator less away', b[0] - b[1], B[:, 0] - B[:, 1]) + f'; {lab}: ' + line('terminator less away', b[2] - b[3], B[:, 2] - B[:, 3]) + f'; how alike the cover at the terminator is at the two times (correlation): {np.corrcoef(at(H, 0, D), at(L, 0, D))[0, 1]:+.2f}')
if __name__ == '__main__':
    pairing = sys.argv[1]; T = load(pairing); title = f'PAIRING: {pairing}'
    if len(sys.argv) > 2:
        if pairing != 'shifted': sys.exit('an effect is put in only in trials on the shifted pairing')
        Bp = float(sys.argv[2]); ok = T['ok']; T['y'] = T['y'].copy(); T['y'][ok] = np.clip(T['y'][ok] + Bp * at(dict(C=T['C'][ok]), 0, T['depth'][ok]), -0.3, 0.3); title += f', with {Bp:+.3f} degrees for full high cloud at the terminator put in'
    show(T, title); show_sat(T); show_lag(T, pairing)
