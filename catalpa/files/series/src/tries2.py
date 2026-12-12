# tries2.py (AFTERWARDS, with Uranus's two tied terms in: see fit2.py): the same made-up sets of figures as tries.py (the
# same seeds), fitted by Adams's formulas with the planet's eccentricity up to 0.20, beside exact gravity's answers on the
# same sets (from tries.py's table, which do not depend on the formulas).   HYP=1|2 N=400 tries2.py -> out/tries2-{HYP}.out, .tsv
import numpy as np, sys, os, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fit2
from fit2 import *
HYP = firm.HYP; N = int(os.environ.get('N', 400)); Wk = W2(list(EARLY_V), 7.0, HYP); S = Wk.S
def errors(kind, k):          # as in tries.py
    rng = np.random.default_rng(20261212 + 1000 * HYP + k + (500000 if kind == 'lasting' else 0)); z = rng.standard_normal(29)
    if kind == 'lasting':
        for i in range(9, 29): z[i] = 0.8 * z[i - 1] + np.sqrt(1 - 0.64) * z[i]
    return z * Wk.sig
def one(args):
    kind, k = args; e = errors(kind, k) if k >= 0 else np.zeros(29); c, p = Wk.fit(Wk.y0 + e * Wk.fac, ecap=4.0); lon, ecc, mN = Wk.place(p)
    return kind, k, Wk.off(p), ecc, mN, c
if __name__ == '__main__':
    with Pool(15) as pool: R = pool.map(one, [('independent', -1)] + [(kind, k) for kind in ('independent', 'lasting') for k in range(N)], chunksize=4)
    T = {(r['kind'], int(r['try'])): r for r in csv.DictReader(open(os.path.expanduser(f'~/series/out/first/tries{HYP}.tsv')), delimiter='\t')}
    f0 = R[0][2]; x0 = {1: -8.33, 2: -7.72}[HYP]; his = {1: (2.58, 1.72), 2: (6.67, 2.41)}[HYP]; ex_his = {1: -5.52, 2: -4.60}[HYP]
    out = [f"hypothesis {HYP} (a' = {Wk.ap:.2f}), the two tied terms in, the planet's eccentricity up to 0.20 for both: with no errors the formulas put the planet {f0:+.2f} degrees from Neptune (e {R[0][3]:.3f}) and exact gravity {x0:+.2f}"]
    with open(os.path.expanduser(f'~/series/out/tries2-{HYP}.tsv'), 'w') as f:
        f.write('kind\ttry\tformulas_place\tformulas_e\tformulas_mass\tformulas_chi2\texact_place\n')
        for r in R[1:]: f.write(f'{r[0]}\t{r[1]}\t{r[2]:.3f}\t{r[3]:.4f}\t{r[4]:.3f}\t{r[5]:.2f}\t{float(T[r[0], r[1]]["exact_place"]):.3f}\n')
    for kind in ('independent', 'lasting'):
        a = np.array([r[2] for r in R[1:] if r[0] == kind]); b = np.array([float(T[kind, r[1]]['exact_place']) for r in R[1:] if r[0] == kind]); eb = np.array([r[3] for r in R[1:] if r[0] == kind]); n = len(a)
        for name, v, ref, v0 in (('his formulas', a, his[0], f0), ('exact gravity', b, ex_his, x0)):
            p16, p50, p84 = np.percentile(v, [16, 50, 84])
            out.append(f'  {kind} errors, {name}, {n} tries: median {p50:+.2f}, 16th and 84th of 100 {p16:+.2f} and {p84:+.2f}, spread {(p84 - p16) / 2:.2f}; ahead of Neptune {int((v > 0).sum())} ({(v > 0).mean():.3f}); '
                       f'within {his[1]:.2f} degrees of Neptune (as near as his printed place) {int((np.abs(v) <= his[1]).sum())} ({(np.abs(v) <= his[1]).mean():.3f}); as far forward as on his figures ({ref:+.2f}) or further {int((v >= ref).sum())} ({(v >= ref).mean():.3f}); '
                       f'moved forward from the answer with no errors by as much as on his figures ({ref - v0:+.2f}) or more {int((v - v0 >= ref - v0).sum())}; more than 60 degrees off {int((np.abs(v) > 60).sum())}; furthest behind {v.min():+.1f}, furthest ahead {v.max():+.1f}'
                       + (f'; e on its bound in {int((eb > 0.1999).sum())}' if name == 'his formulas' else ''))
        out.append(f'  {kind} errors, set by set: the formulas less exact gravity: median {np.median(a - b):+.2f}, 16th and 84th {np.percentile(a - b, 16):+.2f} and {np.percentile(a - b, 84):+.2f}; the formulas the further ahead in {int((a > b).sum())} of {n}; ahead of exact gravity by {his[0] - ex_his:.2f} or more (as on his figures) in {int((a - b >= his[0] - ex_his).sum())}; '
                   f'the two answers go together: correlation {np.corrcoef(a, b)[0, 1]:.2f}')
    open(os.path.expanduser(f'~/series/out/tries2-{HYP}.out'), 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
