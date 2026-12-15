# mends.py: his 33 leftover formulas (pages 231 to 233) and his formulas for h', l' with any of three slips put right, made the
# way chain8.py part (6) made them: his six sets of six equations are solved again with the change, the change in what is left
# at the 33 dates and in m'h', m'l' at each of the six pairs is laid through the six pairs, and added to his printed formulas.
#   k5:  the constant of the fifth equation of the second pair, 7235.9 for the printed 7281.3
#   tab: the table of the pull at the third pair, condition 4 (the entry of 1756) and condition 7, as his own figures give them
#   y71: the constant of condition 7 (the sighting of 1771), -12.6 for the printed +11.9
import os, sys, json
import numpy as np
H = os.path.expanduser
sys.path.insert(0, H('~/lvmethod/src'))
from chain1 import load, EX, GB, PRINTED
from chain2 import residuals, FINAL, poly
from chain3 import quad6, HIS_H, HIS_L, place, val

SYS = sorted(GB)
J5 = json.load(open(H('~/lvmethod/out/numbers5.json'))); J8 = json.load(open(H('~/lvmethod/out/numbers8.json')))
KR = J8['K5']['right']; M4 = {3: np.array(J8['m4_pair3'])}; M7 = {int(k): np.array(v) for k, v in J8['m7'].items()}; NEPTUNE = J8['neptune']

def f33():
    F = dict(FINAL)
    for l in open(H('~/lvmethod/data/final22.tsv')):
        if l.startswith('#') or not l.strip(): continue
        a, b, c = l.split('|'); F[int(a)] = (tuple(float(x) for x in b.split()), tuple(float(x) for x in c.split()))
    assert sorted(F) == list(range(1, 34))
    return F

_n, _X, _K, _P = load()

def _parts(K5=None, P_=None, KK=None, dconst=None, dm_=None):
    P_ = _P if P_ is None else P_; KK = _K if KK is None else KK; p, q, hl = {}, {}, {j: {} for j in range(4)}
    for k in SYS:
        Nk = np.array(PRINTED[k], float)
        if K5 is not None and k == 2: Nk[4, 6] = K5
        if dconst is not None: Nk[:, 6] += dconst[k]
        if dm_ is not None and k in dm_: Nk[:, 7] += dm_[k]
        p[k], q[k], a_, b_ = residuals(_n, _X, KK, P_[k], Nk); hl[0][k], hl[1][k], hl[2][k], hl[3][k] = b_[4], a_[4], b_[5], a_[5]
    return p, q, np.array([quad6(hl[0]), quad6(hl[1])]), np.array([quad6(hl[2]), quad6(hl[3])])

_p0, _q0, _H0, _L0 = _parts()

def formulas(k5=False, tab=False, y71=False):
    """Returns (F, Hm, Lm): F[i] = (six coefficients free of the mass, six in the mass) for i = 1..33, in the order constant, gamma, beta, gamma^2, beta^2, gamma*beta."""
    F0 = f33()
    if not (k5 or tab or y71): return F0, np.array(HIS_H), np.array(HIS_L)
    new4, new7 = J5['new4'], J5['new7']; d4, d7 = new4 - _P[3][3, 0], new7 - _P[3][6, 0]; dK = np.zeros(33); dK[6] = -12.6 - 11.9
    P2 = {k: _P[k].copy() for k in SYS}; P2[3][3, 0] = new4; P2[3][6, 0] = new7
    p2, q2, H2, L2 = _parts(K5=KR if k5 else None, P_=P2 if tab else _P, KK=_K + dK if y71 else _K, dconst={k: M7[k] * dK[6] for k in SYS} if y71 else None, dm_={3: M4[3] * d4 + M7[3] * d7} if tab else None)
    F = {}
    for i in range(1, 34):
        dp = np.array(quad6({k: float(p2[k][i - 1] - _p0[k][i - 1]) for k in SYS})); dq = np.array(quad6({k: float(q2[k][i - 1] - _q0[k][i - 1]) for k in SYS}))
        F[i] = (tuple(np.array(F0[i][0]) + dp), tuple(np.array(F0[i][1]) + dq))
    return F, np.array(HIS_H) + (H2 - _H0), np.array(HIS_L) + (L2 - _L0)

def left(F, g, b, m):
    """What is left at the 33 conditions for his two unknowns g, b and the mass m: a vector of 33."""
    return np.array([poly(F[i][0], g, b) + m * poly(F[i][1], g, b) for i in range(1, 34)])

# his tolerances, no. 143 (page 240): (1) 25; (2), (3), (5), (7) 15; (4), (6) 10; the rest 5, with (25) excepted ("5 to 6 seconds whatever the hypotheses")
TOL = np.full(33, 5.0); TOL[0] = 25.0; TOL[[1, 2, 4, 6]] = 15.0; TOL[[3, 5]] = 10.0
EIGHT = np.array([0, 1, 2, 3, 4, 5, 6, 32])          # the conditions he writes out: (1) to (7) and (33)

if __name__ == '__main__':
    F, Hm, Lm = formulas(); ANN = (1.072714, 1.02925, -0.65030)
    print('his announced solution: what is left at the 33 conditions by his printed formulas, with his tolerance beside each')
    r = left(F, ANN[1], ANN[2], ANN[0])
    for i in range(33): print(f'   ({i + 1:2d}) {r[i]:+7.2f}   tolerance {TOL[i]:4.0f}' + ('   BEYOND' if abs(r[i]) > TOL[i] else ''))
    print('   the place by his formulas:', round(float(place(ANN[0], ANN[1], ANN[2], Hm, Lm)['v']), 3))
