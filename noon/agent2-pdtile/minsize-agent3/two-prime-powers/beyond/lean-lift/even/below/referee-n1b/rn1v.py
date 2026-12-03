# Referee n1b: my sums of Theorem N at twenty decimals (each root rounded up at thirty), lower and upper
import rn1lib as L, rn1sb as S
from fractions import Fraction as F
D = 30
TAB = {p: L.load(p) for p in (5, 7)}
HAT = {p: L.qhats(TAB[p]) for p in (5, 7)}
lam = 398897 * 10 ** (D - 9)
for m0 in (202, 400, 1002):
    us = {pat: L.root_up(S.u_sq(pat, m0, False)[0], 2, D) for pat in S.LIST}
    uw = {pat: L.root_up(S.u_sq(pat, m0, True)[0], 2, D) for pat in S.LIST if len(pat) == 2}
    K = {}
    for pat in S.POWERS:
        (p, j), = pat
        he, h, Ke, Ko = HAT[p]
        K[pat] = L.root_up(max(L.KpG(TAB[p], 1 + (j - 1) * (p - 1), m0, he, h)), p - 1, D)
    nu0 = sum(K.values()) + sum(us[x] for x in S.LIST if x not in S.POWERS) + lam
    nus = lam + us[((11, 1),)] + us[((13, 1),)] + us[((5, 1), (7, 1), (11, 1))]
    for pat in S.POWERS:
        nus += max(sum(us[x] for x in S.ATT[pat]), K[pat] + sum(uw[x] for x in S.ATT[pat]))
    # every root is within 10^-30 above the true value; at most 40 roots in a sum
    print("m0 = %d: nu0 in (%s, %s] ; nu* in (%s, %s]" % (m0, L.dec(nu0 - 40, D, 20), L.dec(nu0, D, 20), L.dec(nus - 40, D, 20), L.dec(nus, D, 20)))
