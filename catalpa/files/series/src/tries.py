# tries.py (AFTERWARDS; its own short sheet, sheet/expectations-tries.md, was written before it ran): made-up figures
# with errors, fitted by Adams's formulas (least squares) and by exact gravity at the same distance (e up to 0.20).
#   HYP=1|2  N=400  tries.py     -> out/tries{HYP}.out, out/tries{HYP}.tsv
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import firm
from firm import *
HYP = firm.HYP; N = int(os.environ.get('N', 400)); Wk = firm.Wm; S = Wk.S
mach.FAMILIES['a2'] = (Wk.ap, Wk.ap, 0.20); S.load(grid([Wk.ap], [0, 0.05, 0.10, 0.15, 0.20], 12, 120)); prepare(S)
def errors(kind, k):
    rng = np.random.default_rng(20261212 + 1000 * HYP + k + (500000 if kind == 'lasting' else 0)); z = rng.standard_normal(29)
    if kind == 'lasting':          # the 21 three-year errors a chain: each keeps 0.8 of the one before, the size unchanged
        for i in range(9, 29): z[i] = 0.8 * z[i - 1] + np.sqrt(1 - 0.64) * z[i]
    return z * Wk.sig          # seconds of true longitude
def one(args):
    kind, k = args; e = errors(kind, k) if k >= 0 else np.zeros(29)
    b = Wk.fit(Wk.y0 + e * Wk.fac); lon, ecc, mN = Wk.place(b[1]); x = search(S, S.proj(S.w * (S.y + e)), 'a2', 12)
    return kind, k, angdiff(lon, S.true_pred), ecc, mN, b[0], angdiff(x['pred'], S.true_pred), x['x'][1], x['x'][4], x['chi2']
if __name__ == '__main__':
    with Pool(14) as pool: R = pool.map(one, [('independent', -1)] + [(kind, k) for kind in ('independent', 'lasting') for k in range(N)], chunksize=4)
    out = []; f0 = R[0]; out.append(f"hypothesis {HYP} (a' = {Wk.ap:.2f}): with no errors the formulas put the planet {f0[2]:+.2f} and exact gravity {f0[6]:+.2f} degrees from Neptune")
    with open(os.path.expanduser(f'~/series/out/tries{HYP}.tsv'), 'w') as f:
        f.write('kind\ttry\tseries_place\tseries_e\tseries_mass\tseries_chi2\texact_place\texact_e\texact_mass\texact_chi2\n')
        for r in R[1:]: f.write(f'{r[0]}\t{r[1]}\t{r[2]:.3f}\t{r[3]:.4f}\t{r[4]:.3f}\t{r[5]:.2f}\t{r[6]:.3f}\t{r[7]:.4f}\t{r[8]:.3f}\t{r[9]:.2f}\n')
    his = {1: (3.50, 1.72), 2: (10.03, 2.41)}[HYP]; ex_his = {1: -5.52, 2: -4.60}[HYP]
    for kind in ('independent', 'lasting'):
        a = np.array([r[2] for r in R[1:] if r[0] == kind]); b = np.array([r[6] for r in R[1:] if r[0] == kind]); n = len(a)
        for name, v, ref in (('his formulas', a, his[0]), ('exact gravity', b, ex_his)):
            p16, p50, p84 = np.percentile(v, [16, 50, 84]); far = int((np.abs(v) > 60).sum())
            out.append(f'  {kind} errors, {name}, {n} tries: median {p50:+.2f}, 16th and 84th of 100 {p16:+.2f} and {p84:+.2f}, spread {(p84 - p16) / 2:.2f}; ahead of Neptune {int((v > 0).sum())} ({(v > 0).mean():.3f}); '
                       f'within {his[1]:.2f} degrees of Neptune (as near as his printed place) {int((np.abs(v) <= his[1]).sum())} ({(np.abs(v) <= his[1]).mean():.3f}); '
                       + (f'at {ref:+.2f} or further ahead {int((v >= ref).sum())} ({(v >= ref).mean():.3f})' if ref > 0 else f'at {ref:+.2f} or nearer the planet or ahead {int((v >= ref).sum())} ({(v >= ref).mean():.3f})') + f'; more than 60 degrees off {far}')
        out.append(f'  {kind} errors: the two answers of one set differ (formulas less exact gravity) by a median of {np.median(a - b):+.2f}; the formulas are the further ahead in {int((a > b).sum())} of {n}; ahead by {his[0] - ex_his:.2f} or more (as on his figures) in {int((a - b >= his[0] - ex_his).sum())}')
    open(os.path.expanduser(f'~/series/out/tries{HYP}.out'), 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
