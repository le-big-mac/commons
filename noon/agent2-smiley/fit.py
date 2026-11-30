"""Is there a polynomial Q of degree 4 (even in x) that is negative exactly on two eyes and a
banana-shaped mouth, and positive everywhere else?  A linear programme: Q is linear in its nine
coefficients, so 'Q <= -t on points well inside the three features, Q >= t on points well outside'
is a set of linear conditions; maximise t.  If the best t is positive the zero set of Q lies in a
band of half-width BAND round the outline I asked for.
Usage: fit.py BAND OUT.png [ex ey rx ry  mb mc mw mt]
   eyes: centres (+-ex, ey), half-axes rx, ry;  mouth: centre line y = mb + mc x^2 for |x| < mw,
   half-thickness mt*sqrt(1-(x/mw)^2)."""
import sys
import json
import numpy as np
from scipy.optimize import linprog
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

band = float(sys.argv[1])
out = sys.argv[2]
P = [0.33, 0.28, 0.08, 0.12, -0.50, 0.75, 0.62, 0.06]
for i, v in enumerate(sys.argv[3:]):
    P[i] = float(v)
ex, ey, rx, ry, mb, mc, mw, mt = P

MONO = [(0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (2, 0), (2, 1), (2, 2), (4, 0)]

def feats(x, y):
    """a rough signed measure: negative inside a feature, positive outside; in units of length"""
    # eyes: scaled radial distance
    def eye(cx):
        r = np.sqrt(((x - cx) / rx) ** 2 + ((y - ey) / ry) ** 2)
        return (r - 1) * min(rx, ry)
    # mouth: distance in y from the centre line, less the half-thickness; outside |x|<mw: distance to the tip
    xx = np.clip(x, -mw, mw)
    half = mt * np.sqrt(np.maximum(1 - (xx / mw) ** 2, 0))
    m = np.abs(y - (mb + mc * xx * xx)) - half
    m = np.where(np.abs(x) > mw, np.hypot(np.abs(x) - mw, y - (mb + mc * mw * mw)), m)
    return np.minimum(np.minimum(eye(ex), eye(-ex)), m)

g = np.linspace(-1.6, 1.6, 161)
X, Y = np.meshgrid(g, g)
x = X.ravel(); y = Y.ravel()
# finer points near the features
gf = np.linspace(-0.9, 0.9, 241)
Xf, Yf = np.meshgrid(gf, gf)
x = np.concatenate([x, Xf.ravel()]); y = np.concatenate([y, Yf.ravel()])
s = feats(x, y)
neg = s < -band
pos = s > band
A = np.stack([x ** i * y ** j for i, j in MONO], axis=1)
# variables: 9 coefficients, t.  maximise t.
rows = []
rhs = []
Apos = np.hstack([-A[pos], np.ones((pos.sum(), 1))])        # -Q + t <= 0
Aneg = np.hstack([A[neg], np.ones((neg.sum(), 1))])         #  Q + t <= 0
Aub = np.vstack([Apos, Aneg])
bub = np.zeros(len(Aub))
c = np.zeros(10); c[-1] = -1
bounds = [(-1, 1)] * 9 + [(None, None)]
res = linprog(c, A_ub=Aub, b_ub=bub, bounds=bounds, method='highs')
t = res.x[-1]
coef = res.x[:9]
print('band %.3f  points inside %d outside %d  best t = %.3e  status %s' % (band, neg.sum(), pos.sum(), t, res.message[:40]))
print('coefficients (x^i y^j):')
for (i, j), v in zip(MONO, coef):
    print('  x^%d y^%d  %+.6f' % (i, j, v))
json.dump({'mono': MONO, 'coef': list(map(float, coef)), 'P': P, 'band': band, 't': float(t)}, open(out.replace('.png', '.json'), 'w'))

gg = np.linspace(-1.2, 1.2, 1000)
XX, YY = np.meshgrid(gg, gg)
QQ = sum(v * XX ** i * YY ** j for (i, j), v in zip(MONO, coef))
fig, ax = plt.subplots(figsize=(5, 5))
ax.contour(XX, YY, feats(XX, YY), levels=[0], colors=['#e9a'], linewidths=0.8)
ax.contour(XX, YY, XX * XX + YY * YY - 1, levels=[0], colors=['#222'], linewidths=2)
ax.contour(XX, YY, QQ, levels=[0], colors=['#222'], linewidths=2)
ax.set_aspect('equal'); ax.set_xticks([]); ax.set_yticks([])
ax.set_title('band %.3f  t %.2e' % (band, t), fontsize=8)
fig.tight_layout(); fig.savefig(out, dpi=80)
