# lim1.py: line 1 of the sheet. Le Verrier's eight expressions for the ratio 0.5076 (his no. 145, page 242), as typed from the
# scan, held to his 33 printed leftover formulas (pages 231 to 233) at gamma = (0.5076 - 0.51) / 0.02 = -0.12.
# Run: ~/ipd/.venv/bin/python -I -B lim1.py > ../out/lim1.out
import os, sys, json
import numpy as np
H = os.path.expanduser
sys.path.insert(0, H('~/lvmethod/src'))
from chain2 import FINAL

# no. 145, page 242: (k) = c0 + c1 b + c2 b^2 + m'(d0 + d1 b + d2 b^2); b is his second unknown (the Greek letter printed like a 6)
P242 = {1: ((36.14, 2.21, 5.1), (-49.92, 28.88, 9.6)), 2: ((27.96, 21.06, -7.1), (-8.37, 0.08, 3.0)), 3: ((1.25, 4.15, -19.5), (-7.46, 2.49, 4.9)), 4: ((-4.80, 0.91, -17.2), (1.01, 0.60, -2.3)),
        5: ((-7.45, -2.64, -10.2), (2.58, -2.43, 1.6)), 6: ((-8.58, -3.55, -6.4), (4.78, -1.24, 1.0)), 7: ((3.57, -3.85, -3.9), (3.76, -0.64, 1.6)), 33: ((14.00, 2.02, -3.1), (-7.97, 0.82, 2.5))}

def f33():
    F = dict(FINAL)
    for l in open(H('~/lvmethod/data/final22.tsv')):
        if l.startswith('#') or not l.strip(): continue
        a, b, c = l.split('|'); F[int(a)] = (tuple(float(x) for x in b.split()), tuple(float(x) for x in c.split()))
    assert sorted(F) == list(range(1, 34))
    return F

def at_gamma(c, g):
    """A formula c0 + c1 g + c2 b + c3 g^2 + c4 b^2 + c5 g b, at a fixed gamma, as (constant, coefficient of b, coefficient of b^2)."""
    return (c[0] + c[1] * g + c[3] * g * g, c[2] + c[5] * g, c[4])

if __name__ == '__main__':
    F = f33(); g = (0.5076 - 0.51) / 0.02; J = {}
    print(f"His eight expressions for the ratio 0.5076 (no. 145, page 242) against his 33 leftover formulas (pages 231 to 233) at gamma = {g:+.2f}")
    print("each row: the three coefficients free of the mass, then the three in the mass: he prints | from his formulas | the difference")
    worst = 0.0; n_out = 0; rows = {}
    for k in sorted(P242):
        mine = at_gamma(F[k][0], g) + at_gamma(F[k][1], g); his = P242[k][0] + P242[k][1]; d = [h - m for h, m in zip(his, mine)]
        worst = max(worst, max(abs(x) for x in d)); n_out += sum(abs(x) > 0.3 for x in d); rows[k] = dict(his=his, mine=mine, diff=d)
        print(f"  ({k:2d}) " + ' '.join(f'{x:+7.2f}' for x in his) + ' | ' + ' '.join(f'{x:+7.2f}' for x in mine) + ' | ' + ' '.join(f'{x:+6.2f}' for x in d))
    print(f"the largest difference among the 48 coefficients: {worst:.2f}; beyond 0.3: {n_out} of 48")
    # which gamma would give his constants best, formula by formula and all together (a check on the reading 0.5076 and on alpha = 0.51 + 0.02 gamma)
    gs = np.linspace(-0.5, 0.5, 2001); tot = np.zeros_like(gs)
    for k in sorted(P242):
        e = np.array([sum((h - m) ** 2 for h, m in zip(P242[k][0] + P242[k][1], at_gamma(F[k][0], x) + at_gamma(F[k][1], x))) for x in gs]); tot += e
        print(f"  ({k:2d}) the gamma at which its six coefficients come back best: {gs[e.argmin()]:+.3f} (root mean square there {np.sqrt(e.min() / 6):.3f})")
    print(f"all eight together: gamma {gs[tot.argmin()]:+.3f}, which is the ratio {0.51 + 0.02 * gs[tot.argmin()]:.5f}; root mean square over the 48 there {np.sqrt(tot.min() / 48):.3f}, at -0.12 {np.sqrt(tot[np.abs(gs + 0.12).argmin()] / 48):.3f}")
    J = dict(gamma=g, worst=worst, beyond=int(n_out), rows={str(k): v for k, v in rows.items()}, best_gamma=float(gs[tot.argmin()]))
    json.dump(J, open(H('~/limits/out/lim1.json'), 'w'), indent=1)
