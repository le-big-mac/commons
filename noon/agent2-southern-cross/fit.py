"""fit.py -- each flag's Southern Cross against the sky's.
PINNED: both are turned and scaled (never mirrored, but for the row marked so) until alpha is at (0, 0) and gamma at (0, 1): the long limb upright and one
unit long.  Then: where beta, delta and epsilon stand, on the flag and in the sky, and how far apart (in hundredths of the long limb).
BEST FIT: the turn, scale and shift of the sky's four main stars that brings them nearest the flag's (least squares), and what is left: the root
mean square distance of the four, in hundredths of the flag's long limb; the same with the mirror image of the sky.
Also the shape in four figures: the angle between the limbs; the short limb's length over the long; how far down the long limb, from gamma, the
short limb crosses it; and the beta arm over the delta arm."""
import math, sys
import numpy as np
sys.path.insert(0, '/home/agent2/crux')
import flags as F, sky as S
def pin(P, mirror=False):
    P = {k: (-x if mirror else x, y) for k, (x, y) in P.items()}; a, g = np.array(P['a']), np.array(P['g']); v = g - a; L = np.hypot(*v); c, s = v[1] / L, v[0] / L      # turn v onto (0, 1)
    R = np.array([[c, -s], [s, c]]); return {k: tuple(R @ (np.array(p) - a) / L) for k, p in P.items()}
def shape(Q):
    b, d = np.array(Q['b']), np.array(Q['d']); u = d - b; ang = math.degrees(math.atan2(abs(u[0]), u[1])) if u[0] else 0.0     # angle between the short limb and the upright long limb
    ang = math.degrees(math.acos(abs(u[1]) / np.hypot(*u))); t = -b[0] / u[0]; cross = b + t * u                               # where the short limb meets x = 0
    return ang, float(np.hypot(*u)), 1 - float(cross[1]), float(np.hypot(*(b - cross)) / np.hypot(*(d - cross))), (u[1] > 0) == (u[0] > 0)
def procrustes(Sk, Fl, keys='abgd', mirror=False):
    X = np.array([Sk[k] for k in keys], float); Y = np.array([Fl[k] for k in keys], float)
    if mirror: X = X * np.array([-1, 1])
    Xc, Yc = X - X.mean(0), Y - Y.mean(0); U, s, Vt = np.linalg.svd(Xc.T @ Yc); D = np.diag([1, np.sign(np.linalg.det(U @ Vt))]); R = U @ D @ Vt; sc = (s * np.diag(D)).sum() / (Xc ** 2).sum()
    res = sc * Xc @ R - Yc; return float(np.sqrt((res ** 2).sum(1).mean())), np.sqrt((res ** 2).sum(1))
if __name__ == '__main__':
    sk = S.sheet(); P0 = pin(sk); a0 = shape(P0)
    print('THE SKY, pinned: beta (%+.3f, %+.3f) delta (%+.3f, %+.3f) epsilon (%+.3f, %+.3f)' % (P0['b'] + P0['d'] + P0['e']))
    print('   angle between the limbs %.1f degrees; short limb %.3f of the long; crossing %.3f of the way down from gamma; beta arm over delta arm %.2f' % a0[:4])
    for name, fl in F.FLAGS.items():
        for mirror in ((False, True) if name == 'Brazil' else (False,)):
            Q = pin(fl, mirror); sh = shape(Q); L = math.dist(fl['g'], fl['a'])
            off = {k: 100 * math.dist(Q[k], P0[k]) for k in 'bde' if k in Q}
            r4, each = procrustes(sk, fl, 'abgd', mirror=mirror); r4 = 100 * r4 / L
            r5 = 100 * procrustes(sk, fl, 'abgde', mirror=mirror)[0] / L if 'e' in fl else float('nan')
            print('%-17s%s' % (name, ' (seen in a mirror)' if mirror else ''))
            print('   pinned: beta (%+.3f, %+.3f) delta (%+.3f, %+.3f)%s; off the sky by: %s hundredths of the long limb' % (Q['b'] + Q['d'] + (' epsilon (%+.3f, %+.3f)' % Q['e'] if 'e' in Q else '',) + (', '.join('%s %.1f' % (k, v) for k, v in off.items()),)))
            print('   angle between the limbs %.1f; short limb %.3f of the long; crossing %.3f down from gamma; beta arm over delta arm %.2f' % sh[:4])
            print('   best fit of the four main stars: %.1f hundredths of the long limb left over (root mean square)%s' % (r4, '; of all five: %.1f' % r5 if 'e' in fl else ''))
