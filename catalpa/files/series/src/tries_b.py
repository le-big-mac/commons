# tries_b.py (AFTERWARDS, after tries.py): the same made-up sets of figures as tries.py (the same seeds), fitted by Adams's
# formulas with the planet's eccentricity held to 0.20 or less, as exact gravity's is. Joins tries{HYP}.tsv.
#   HYP=1|2 N=400 tries_b.py -> out/tries{HYP}b.out, out/tries{HYP}b.tsv
import numpy as np, sys, os, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import firm
from firm import *
from hollows import fit_e
HYP = firm.HYP; N = int(os.environ.get('N', 400)); Wk = firm.Wm; S = Wk.S
def errors(kind, k):          # as in tries.py
    rng = np.random.default_rng(20261212 + 1000 * HYP + k + (500000 if kind == 'lasting' else 0)); z = rng.standard_normal(29)
    if kind == 'lasting':
        for i in range(9, 29): z[i] = 0.8 * z[i - 1] + np.sqrt(1 - 0.64) * z[i]
    return z * Wk.sig
def one(args):
    kind, k = args; e = errors(kind, k) if k >= 0 else np.zeros(29); c, p = fit_e(Wk, Wk.y0 + e * Wk.fac, 4.0, starts=18)[0]; lon, ecc, mN = Wk.place(p)
    return kind, k, angdiff(lon, S.true_pred), ecc, mN, c
if __name__ == '__main__':
    with Pool(14) as pool: R = pool.map(one, [('independent', -1)] + [(kind, k) for kind in ('independent', 'lasting') for k in range(N)], chunksize=4)
    T = {(r['kind'], int(r['try'])): r for r in csv.DictReader(open(os.path.expanduser(f'~/series/out/first/tries{HYP}.tsv')), delimiter='\t')}
    out = [f"hypothesis {HYP} (a' = {Wk.ap:.2f}), the formulas with the planet's eccentricity held to 0.20 or less: with no errors they put the planet {R[0][2]:+.2f} degrees from Neptune (e {R[0][3]:.3f})"]
    with open(os.path.expanduser(f'~/series/out/tries{HYP}b.tsv'), 'w') as f:
        f.write('kind\ttry\tseriesb_place\tseriesb_e\tseriesb_mass\tseriesb_chi2\n')
        for r in R[1:]: f.write(f'{r[0]}\t{r[1]}\t{r[2]:.3f}\t{r[3]:.4f}\t{r[4]:.3f}\t{r[5]:.2f}\n')
    his = {1: (3.50, 1.72), 2: (10.03, 2.41)}[HYP]; ex_his = {1: -5.52, 2: -4.60}[HYP]
    for kind in ('independent', 'lasting'):
        a = np.array([r[2] for r in R[1:] if r[0] == kind]); b = np.array([float(T[kind, r[1]]['exact_place']) for r in R[1:] if r[0] == kind]); u = np.array([float(T[kind, r[1]]['series_place']) for r in R[1:] if r[0] == kind]); n = len(a)
        eb = np.array([r[3] for r in R[1:] if r[0] == kind]); p16, p50, p84 = np.percentile(a, [16, 50, 84]); q16, q50, q84 = np.percentile(b, [16, 50, 84])
        out.append(f'  {kind} errors, his formulas (e to 0.20), {n} tries: median {p50:+.2f}, 16th and 84th of 100 {p16:+.2f} and {p84:+.2f}, spread {(p84 - p16) / 2:.2f}; ahead of Neptune {int((a > 0).sum())} ({(a > 0).mean():.3f}); '
                   f'within {his[1]:.2f} degrees of Neptune (as near as his printed place) {int((np.abs(a) <= his[1]).sum())} ({(np.abs(a) <= his[1]).mean():.3f}); at {his[0]:+.2f} or further ahead {int((a >= his[0]).sum())} ({(a >= his[0]).mean():.3f}); '
                   f'more than 60 degrees off {int((np.abs(a) > 60).sum())}; furthest behind {a.min():+.1f}, furthest ahead {a.max():+.1f}; e on its bound in {int((eb > 0.1999).sum())}')
        out.append(f'  {kind} errors, exact gravity (e to 0.20), the same sets (from tries.py): median {q50:+.2f}, 16th and 84th {q16:+.2f} and {q84:+.2f}, spread {(q84 - q16) / 2:.2f}; ahead of Neptune {int((b > 0).sum())}; within {his[1]:.2f} degrees of Neptune {int((np.abs(b) <= his[1]).sum())} ({(np.abs(b) <= his[1]).mean():.3f}); furthest behind {b.min():+.1f}, furthest ahead {b.max():+.1f}')
        out.append(f'  {kind} errors: the formulas (e to 0.20) less exact gravity, set by set: median {np.median(a - b):+.2f}; the formulas the further ahead in {int((a > b).sum())} of {n}; ahead of it by {his[0] - ex_his:.2f} or more (as on his figures) in {int((a - b >= his[0] - ex_his).sum())}; '
                   f'the formulas with e free (tries.py) were more than 60 degrees off in {int((np.abs(u) > 60).sum())}, and of those the formulas with e to 0.20 are more than 60 off in {int(((np.abs(u) > 60) & (np.abs(a) > 60)).sum())}')
    open(os.path.expanduser(f'~/series/out/tries{HYP}b.out'), 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
