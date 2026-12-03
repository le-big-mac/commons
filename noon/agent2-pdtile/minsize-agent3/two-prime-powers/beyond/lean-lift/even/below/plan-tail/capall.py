# capall.py : the falling form A of inequality I6 (the cap from (R6)) for EVERY family of one large even class and two odd
# classes y >= z >= 3 with y + z <= 200, at a given m:   nu + u*min(k_z R(m,z), k_y R(m,y)) + (pp(y,z) + U*b_y*b_z/2^(y+z)) R(m,y+z),
# u = 0.190110 + 0.85/(m - y) (Lemma Uo at the smallest odd size that enters).  Small classes: the table of mode a.
import sys, pickle
from math import lgamma, log, exp
import tailtab as tt
import __main__
__main__.Tab = tt.Tab
with open('state-a.pkl', 'rb') as fh:
    T, _ = pickle.load(fh)


def lc(r):
    return lgamma(r + 1) - lgamma(r // 2 + 1) - lgamma(r - r // 2 + 1) - r * log(2)


def R(m, t):
    return exp(lc(m - t) - lc(m))


for m, nu, U in ((602, 0.02, 0.25), (602, 0.025, 0.25), (1002, 0.025, 0.25), (3800, 0.03281, 0.2531), (3800, 0.031934, 0.2531), (12002, 0.031934, 0.2531)):
    best = []
    for z in range(3, 101, 2):
        for y in range(z, 201 - z, 2):
            t = y + z
            u = 0.190110 + 0.85 / (m - y)
            kz = min(1.0, (tt.M(z) + T.NP[t] // 2) / 2 ** z)
            ky = min(1.0, (tt.M(y) + T.NP[t] // 2) / 2 ** y)
            cap = nu + u * min(kz * R(m, z), ky * R(m, y)) + (T.PP(y, z) + U * T.b[y] * T.b[z]) / 2 ** t * R(m, t)
            best.append((cap, (y, z)))
    best.sort(reverse=True)
    print('m = %d, nu = %s, U = %s: %d families; largest caps: %s; all at most U: %s' % (
        m, nu, U, len(best), '; '.join('%s %.5f' % (f, c) for c, f in best[:5]), best[0][0] <= U))
