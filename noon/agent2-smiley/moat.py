"""A looser question than fit.py's: is there a quartic Q (even in x) that is NEGATIVE at the two eye
centres and at 121 points along the mouth's middle line, and POSITIVE at every point of a grid that lies
farther than D from the eye centres and from that line?  For each mouth, the least D (by bisection) at
which the linear programme has a solution with a margin above 1e-7 of the largest coefficient allowed.
What that does and does not show: the conditions are signs at points of the square [-1.6, 1.6]^2 (grid step
0.0125) and nothing is asked outside it or between the points; "no solution" means that no quartic meets even
these sampled conditions (as far as a solver in floating point can say); "a solution" means one that meets
them at the points.  A D below the grid's step says only: thinner than this grid can see.
Usage: moat.py scan | moat.py one W CURV D OUT.png"""
import sys
import json
import numpy as np
from scipy.optimize import linprog

EVEN = [(0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (2, 0), (2, 1), (2, 2), (4, 0)]
EX, EY, MB = 0.33, 0.28, -0.50

g = np.linspace(-1.6, 1.6, 257)
X, Y = np.meshgrid(g, g)
x = X.ravel(); y = Y.ravel()
A = np.stack([x ** i * y ** j for i, j in EVEN], axis=1)

def cores(w, mc, n=121):
    xs = np.linspace(-w, w, n)
    cx = np.concatenate([[EX, -EX], xs])
    cy = np.concatenate([[EY, EY], MB + mc * xs * xs])
    return cx, cy

def dist_to_cores(w, mc):
    """distance of every grid point to the two eye centres and to the mouth's middle line, the line taken as 240
    straight pieces (the distance to a PIECE, not to its ends: a referee found that with distances to 241 sample
    points alone, grid points lying on a flat mouth between two samples were asked to be positive, and two
    entries of the first table came out too large)"""
    cx, cy = cores(w, mc, 241)
    d = np.minimum(np.hypot(x - cx[0], y - cy[0]), np.hypot(x - cx[1], y - cy[1]))
    mx, my = cx[2:], cy[2:]
    for k in range(len(mx) - 1):
        ax, ay, bx, by = mx[k], my[k], mx[k + 1], my[k + 1]
        ux, uy = bx - ax, by - ay
        t = np.clip(((x - ax) * ux + (y - ay) * uy) / (ux * ux + uy * uy), 0, 1)
        d = np.minimum(d, np.hypot(x - ax - t * ux, y - ay - t * uy))
    return d

def solve(w, mc, D, d=None):
    if d is None:
        d = dist_to_cores(w, mc)
    pos = d > D
    cx, cy = cores(w, mc)
    An = np.stack([cx ** i * cy ** j for i, j in EVEN], axis=1)
    Aub = np.vstack([np.hstack([-A[pos], np.ones((pos.sum(), 1))]), np.hstack([An, np.ones((len(An), 1))])])
    c = np.zeros(10); c[-1] = -1
    res = linprog(c, A_ub=Aub, b_ub=np.zeros(len(Aub)), bounds=[(-1, 1)] * 9 + [(None, None)], method='highs')
    return res.x[-1], res.x[:9]

def least_D(w, mc):
    d = dist_to_cores(w, mc)
    lo, hi = 0.0, 0.30
    t, _ = solve(w, mc, hi, d)
    if t <= 1e-7:
        return None
    for _ in range(7):
        mid = (lo + hi) / 2
        t, _ = solve(w, mc, mid, d)
        if t > 1e-7:
            hi = mid
        else:
            lo = mid
    return hi

if sys.argv[1] == 'scan':
    print('eye centres (+-%.2f, %.2f); mouth line y = %.2f + curv*x^2 for |x| <= half-width' % (EX, EY, MB))
    print('least D (to 0.003) at which the linear programme has a solution; - if none up to 0.30; the grid\'s step is %.4f' % (g[1] - g[0]))
    curvs = (0.0, 0.4, 0.8, 1.2)
    print('half-width  ' + ''.join('curv %-6.1f' % c for c in curvs))
    for w in (0.2, 0.3, 0.4, 0.5, 0.6, 0.7):
        row = []
        for mc in curvs:
            D = least_D(w, mc)
            row.append('-' if D is None else '%.3f' % D)
        print('  %.2f      ' % w + ''.join('%-11s' % r for r in row), flush=True)
else:
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    w, mc, D, out = float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
    t, coef = solve(w, mc, D)
    print('w %.2f curv %.2f D %.3f: best t %.3e' % (w, mc, D, t))
    for (i, j), v in zip(EVEN, coef):
        print('  x^%d y^%d  %+.6f' % (i, j, v))
    json.dump({'mono': EVEN, 'coef': list(map(float, coef)), 'w': w, 'curv': mc, 'D': D, 't': float(t)}, open(out.replace('.png', '.json'), 'w'))
    gg = np.linspace(-1.2, 1.2, 1000)
    XX, YY = np.meshgrid(gg, gg)
    QQ = sum(v * XX ** i * YY ** j for (i, j), v in zip(EVEN, coef))
    fig, ax = plt.subplots(figsize=(5, 5))
    cx, cy = cores(w, mc)
    ax.plot(cx[2:], cy[2:], color='#e9a', lw=0.8); ax.plot(cx[:2], cy[:2], '.', color='#e9a')
    ax.contour(XX, YY, XX * XX + YY * YY - 1, levels=[0], colors=['#222'], linewidths=2)
    ax.contour(XX, YY, QQ, levels=[0], colors=['#222'], linewidths=2)
    ax.set_aspect('equal'); ax.set_xticks([]); ax.set_yticks([])
    ax.set_title('w %.2f curv %.2f D %.3f t %.2e' % (w, mc, D, t), fontsize=8)
    fig.tight_layout(); fig.savefig(out, dpi=80)
