"""How wide and how curved a mouth can a quartic with two eyes have?  For each (half-width, curvature)
of the mouth, the smallest band (of a short list) at which the linear programme of fit.py is feasible
when the whole feature (to within INNER of its outline) must be negative.
Usage: scan.py [even|all]"""
import sys
import numpy as np
from scipy.optimize import linprog

EVEN = [(0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (2, 0), (2, 1), (2, 2), (4, 0)]
INNER = 0.012

def feats(x, y, P):
    ex, ey, rx, ry, mb, mc, mw, mt = P
    def eye(cx):
        r = np.sqrt(((x - cx) / rx) ** 2 + ((y - ey) / ry) ** 2)
        return (r - 1) * min(rx, ry)
    xx = np.clip(x, -mw, mw)
    half = mt * np.sqrt(np.maximum(1 - (xx / mw) ** 2, 0))
    m = np.abs(y - (mb + mc * xx * xx)) - half
    m = np.where(np.abs(x) > mw, np.hypot(np.abs(x) - mw, y - (mb + mc * mw * mw)), m)
    return np.minimum(np.minimum(eye(ex), eye(-ex)), m)

g = np.linspace(-1.6, 1.6, 129)
X, Y = np.meshgrid(g, g)
gf = np.linspace(-0.9, 0.9, 301)
Xf, Yf = np.meshgrid(gf, gf)
x = np.concatenate([X.ravel(), Xf.ravel()]); y = np.concatenate([Y.ravel(), Yf.ravel()])
A = np.stack([x ** i * y ** j for i, j in EVEN], axis=1)

def best_t(P, band):
    s = feats(x, y, P)
    neg = s < -INNER
    pos = s > band
    Aub = np.vstack([np.hstack([-A[pos], np.ones((pos.sum(), 1))]), np.hstack([A[neg], np.ones((neg.sum(), 1))])])
    c = np.zeros(10); c[-1] = -1
    res = linprog(c, A_ub=Aub, b_ub=np.zeros(len(Aub)), bounds=[(-1, 1)] * 9 + [(None, None)], method='highs')
    return res.x[-1], res.x[:9]

if __name__ == '__main__':
    print('eyes at (+-0.33, 0.28), half-axes 0.08 x 0.12; mouth bottom at y=-0.50, half-thickness 0.06')
    print('smallest band of (0.02, 0.03, 0.04, 0.06, 0.08) at which a quartic exists; - if none')
    print('half-width  ' + ''.join('curv %-5.2f ' % c for c in (0.0, 0.3, 0.6, 1.0)))
    for mw in (0.25, 0.35, 0.45, 0.55, 0.65):
        row = []
        for mc in (0.0, 0.3, 0.6, 1.0):
            P = [0.33, 0.28, 0.08, 0.12, -0.50, mc, mw, 0.06]
            got = '-'
            for band in (0.02, 0.03, 0.04, 0.06, 0.08):
                t, _ = best_t(P, band)
                if t > 1e-7:
                    got = '%.2f' % band
                    break
            row.append(got)
        print('  %.2f      ' % mw + ''.join('%-11s' % r for r in row), flush=True)
