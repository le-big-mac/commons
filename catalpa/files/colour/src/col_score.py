# Is the far part of the stretch a red thing and the near part not? The scoring of the sheet on colour.
# One site: four four-channel sky meters whose files give one place. One row a clear twilight of the site
# (out/site_tw.npz: for each channel and each depth of the Sun, 4 ... 8 degrees, the brightness anomaly in magnitudes,
# positive = fainter, the mean over the units that saw the twilight). The reanalysis's high cloud along the line toward
# the Sun (out/cloud4c_<mode>.npz, the mean over the same units), gathered into five ZONES for a depth d of the Sun:
#   AWAY    arcs -6 ... -2            NEAR   arcs -1, 0            INNER  arcs +1, +2, +3
#   FAR     arcs +4 ... +(d + 3)      BEYOND arcs +(d + 4) ... +18
# (a zone's cover is the mean of its arcs' cover). For each channel and depth ONE least-squares fit of the anomaly on
# the five zones' cover: a slope is the magnitudes fainter that full cover of that zone goes with, the others held.
# Anomalies beyond 1.0 magnitude count as 1.0. The same fit for the colour, red less blue.
# Ranges: the middle 95 in 100 of DRAWS fits on five-day blocks drawn with replacement, the same blocks for every
# channel and depth in a draw; seed 20261130. "Mean over the depths 6, 7, 8": the mean of the three depths' slopes.
#   col_score.py trial [none | plant]   the cloud of five years earlier, with made-up effects put in
#   col_score.py real [dusks | dawns]
import sys
import numpy as np
O = '/home/agent1/colour/out/'; ARCS = np.arange(-6, 19, 1.0); ZN = ['AWAY', 'NEAR', 'INNER', 'FAR', 'BEYOND']; CH = ['broad750', 'broad650', 'red', 'blue']; DRAWS = 1000; SEED = 20261130; BLOCK = 5 * 86400.0; CUT = 1.0
def zones(H, d):
    ia = lambda a, b: [int(x + 6) for x in range(a, b + 1)]; return np.column_stack([H[:, ia(-6, -2)].mean(1), H[:, ia(-1, 0)].mean(1), H[:, ia(1, 3)].mean(1), H[:, ia(4, int(d) + 3)].mean(1), H[:, ia(int(d) + 4, 18)].mean(1)])
def load(mode):
    S = np.load(O + 'site_tw.npz'); Hc = np.load(O + f'cloud4c_{mode}.npz')['H'].astype(float); M = S['members']
    H = np.array([Hc[m[m >= 0]].mean(axis=0) for m in M]); return dict(t=S['t'], kind=S['kind'], A=np.clip(S['A'], -CUT, CUT), raw=S['A'].copy(), H=H, depths=S['depths'], ok=~np.isnan(H).any(axis=1))
def score(T, title):
    ok = T['ok']; t = T['t'][ok]; A = T['A'][ok]; H = T['H'][ok]; D = T['depths']; n = len(t); print(title); print(f'twilights of the site with cloud at every arc: {n} of {len(ok)}; dusks {int((T["kind"][ok] > 0).sum())}')
    blk = np.floor(t / BLOCK).astype(int); ub, inv = np.unique(blk, return_inverse=True); nb = len(ub); g = np.random.default_rng(SEED); Wt = [np.ones(nb)] + [g.multinomial(nb, np.full(nb, 1.0 / nb)).astype(float) for _ in range(DRAWS)]
    Y = {c: A[:, i] for i, c in enumerate(CH)}; Y['red less blue'] = A[:, 2] - A[:, 3]; B = {}
    for di, d in enumerate(D):
        X1 = np.column_stack([np.ones(n), zones(H, d)]); XX = np.zeros((nb, 6, 6)); np.add.at(XX, inv, X1[:, :, None] * X1[:, None, :])
        for c in Y:
            Xy = np.zeros((nb, 6)); np.add.at(Xy, inv, X1 * Y[c][:, di][:, None]); B[(c, d)] = np.array([np.linalg.solve(np.tensordot(w, XX, 1), w @ Xy)[1:] for w in Wt])
    r = lambda x: (np.percentile(x[1:], 2.5), np.percentile(x[1:], 97.5)); f = lambda x: f'{x[0]:+.3f} ({r(x)[0]:+.3f} to {r(x)[1]:+.3f})'
    print(f'five-day blocks: {nb}; draws: {DRAWS}; spread of the high cover (standard deviation) in the zones at depth 7: ' + ', '.join(f'{z} {s:.2f}' for z, s in zip(ZN, zones(H, 7.0).std(axis=0))))
    print('\n1. THE SLOPES by depth of the Sun (magnitudes fainter for full high cover of the zone, the other zones held)')
    for d in D:
        print(f'   Sun {d:.0f} down')
        for c in Y: print(f'      {c:13s}: ' + '; '.join(f'{z} {f(B[(c, d)][:, k])}' for k, z in enumerate(ZN)))
    print('\n2. MEAN OVER THE DEPTHS 6, 7, 8')
    Mn = {c: (B[(c, 6.0)] + B[(c, 7.0)] + B[(c, 8.0)]) / 3 for c in Y}
    for c in Y: print(f'   {c:13s}: ' + '; '.join(f'{z} {f(Mn[c][:, k])}' for k, z in enumerate(ZN)))
    red, blue = Mn['red'], Mn['blue']; sI = blue[:, 2] / red[:, 2]; sF = blue[:, 3] / red[:, 3]
    print('\n3. THE MEASURES (mean over the depths 6, 7, 8)')
    print(f'   FAR: red {f(red[:, 3])}; blue {f(blue[:, 3])}; blue less a third of red {f(blue[:, 3] - red[:, 3] / 3)}; red less blue {f(Mn["red less blue"][:, 3])}')
    print(f'   INNER: red {f(red[:, 2])}; blue {f(blue[:, 2])}; red less blue {f(Mn["red less blue"][:, 2])}')
    print(f'   BLUE\'S SHARE (blue\'s slope over red\'s): INNER {f(sI)}; FAR {f(sF)}; INNER less FAR {f(sI - sF)}')
    cr = blue[:, 2] * red[:, 3] - blue[:, 3] * red[:, 2]; print(f'   THE TWO PARTS\' COLOURS WITHOUT DIVIDING (blue on INNER x red on FAR, less blue on FAR x red on INNER; above nought when INNER has the larger share of blue): {cr[0]:+.4f} ({r(cr)[0]:+.4f} to {r(cr)[1]:+.4f})')
    print(f'   NEAR: broad750 {f(Mn["broad750"][:, 1])}; red {f(red[:, 1])}; blue {f(blue[:, 1])}; red less blue {f(Mn["red less blue"][:, 1])}')
    print(f'   broad750: INNER plus FAR {f(Mn["broad750"][:, 2] + Mn["broad750"][:, 3])}; AWAY {f(Mn["broad750"][:, 0])}; BEYOND {f(Mn["broad750"][:, 4])}')
    print('   FAR in red, depth by depth: ' + '; '.join(f'Sun {d:.0f} down {f(B[("red", d)][:, 3])}' for d in D))
    return B, Mn
if __name__ == '__main__':
    if sys.argv[1] == 'trial':
        T = load('lineshift'); what = sys.argv[2] if len(sys.argv) > 2 else 'none'; title = 'TRIAL on the cloud of five years earlier, nothing put in'
        if what == 'plant':
            for di, d in enumerate(T['depths']):
                Zc = zones(np.nan_to_num(T['H']), d)
                for ci, (near, inner, far) in enumerate(((-0.10, 0.12, 0.25), (-0.10, 0.10, 0.15), (-0.10, 0.15, 0.40), (-0.10, 0.08, 0.04))): T['raw'][:, ci, di] += near * Zc[:, 1] + inner * Zc[:, 2] + far * Zc[:, 3]
            T['A'] = np.clip(T['raw'], -CUT, CUT); title = 'TRIAL on the cloud of five years earlier, made-up effects put in (magnitudes for full cover; NEAR, INNER, FAR): broad750 -0.10, +0.12, +0.25; broad650 -0.10, +0.10, +0.15; red -0.10, +0.15, +0.40; blue -0.10, +0.08, +0.04 (so blue\'s share is 0.53 for INNER and 0.10 for FAR)'
        score(T, title)
    else:
        T = load('line'); kinds = [a for a in sys.argv[2:] if a in ('dusks', 'dawns')]
        if kinds: T['ok'] = T['ok'] & (T['kind'] == (1 if kinds[0] == 'dusks' else -1))
        score(T, 'REAL CLOUD, the site\'s clear twilights' + (f', {kinds[0]} alone' if kinds else ''))
