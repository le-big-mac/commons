# hand_lib.py -- the constants of part (P3): the hand estimates for the rows above 600 that are not heavy, and for the
# rows (m), (m-1,1), (a,c,1).  Every constant is formed in exact fractions; square roots and 2/pi are rounded UP.
# (Second form: the case H6 is split in four, and J4a takes ubar(401); the first form had three cases of H6.)
import os as _os
from fractions import Fraction
from math import isqrt

F = Fraction
NU = F(16281, 1000000)
NU1 = F(1, 40)            # NP(r) <= Z(r)/40 for every even r (table: checked by p3_consts.py; above 200: nu)
if _os.environ.get('NU1M'):   # for part 7 only: another constant of (U4), in thousandths
    NU1 = F(int(_os.environ['NU1M']), 1000)
U1 = F(6, 25)             # NU(r) <= (6/25) M(r) for every odd r
UB = F(1, 4)              # O(r) <= Z(r)/4 for every even r
W1, V1 = F(4, 5), F(3, 5)  # b(r) <= (4/5) M(r), os(r) <= (3/5) M(r) for every odd r
WB, VB = F(3, 4), F(11, 20)  # the constants of the hypothesis; on the table they hold for every odd r >= 101 (checked)
THETA = F(636619773, 10 ** 9)      # 2/pi = 0.63661977236... < 0.636619773
DIG = 10 ** 9
UC = F(int(_os.environ['UBARC']), 100) if _os.environ.get('UBARC') else F(85, 100)   # 0.85; another value for part 7 only


def sq(fr):
    """An upper bound of the square root of the fraction fr, with nine decimals."""
    n = fr.numerator * DIG * DIG // fr.denominator + 1
    return F(isqrt(n) + 1, DIG)


def ubar(r):
    return F(190110, 1000000) + UC / r


def constants(nu=NU):
    c = {}
    K1 = W1 * W1 - (W1 - V1) ** 2 / 2 + UB * W1 * W1          # 0.78: III of a mixed row, any classes
    K2 = WB * WB - (WB - VB) ** 2 / 2 + UB * WB * WB          # 0.683125: III of a mixed row, both odd classes >= 101
    KB = WB * WB - (WB - VB) ** 2 / 2                        # 0.5425: PP of two odd classes above 200
    c['K1'], c['K2'], c['KB'] = K1, K2, KB
    # ---- even m >= 602 ----
    c['H1'] = nu
    c['H2'] = nu + ((1 + UB) ** 2 - 1) * sq(THETA * F(603, 202 * 400))
    c['H3'] = nu + KB * sq(THETA * F(603, 201 * 401))
    rho = sq(F(3, 2))
    e4 = sq(THETA * max(F(603, 202 * 400), F(9 * 603, 2 * 602 * 602)))
    c['H4'] = nu + e4 + nu * (2 * F(1, 2) * rho + rho + sq(THETA * F(603, 102 * 500)))
    c['H5'] = nu + (1 + NU1) * U1 * F(1, 2) * sq(F(2 * 603, 602))
    r20 = sq(F(20, 19)); r40 = sq(F(40, 39))
    # z <= 99, 20 z < m
    c['H6a1'] = nu + ubar(573) * r20 + K1 * r20 * THETA * sq(F(600, 401 * 792))
    # z <= 99, 20 z >= m  (then x >= 102, y >= z >= 31)
    g20 = sq(THETA * F(603 * 10000, 475 * 602 * 602))
    phi1 = sq(THETA * (F(1, 102) + F(1, 31) + F(1, 102 * 31)))
    c['H6b1'] = nu * (1 + sq(F(10))) + (ubar(201) + K1 * phi1) * g20
    # z >= 101, 40 z < m  (then m >= 4042, m - z >= 3941)
    c['H6a2'] = nu + ubar(3941) * r40 + K2 * F(52, 103) * sq(THETA / 102) * r40
    # z >= 101, 40 z >= m
    c['H6b2'] = nu * (1 + sq(F(20))) + (ubar(201) + K1) * sq(THETA * F(603, 101 * 501))
    # ---- odd m >= 601 ----
    u601 = ubar(601)
    c['J1'] = u601
    c['J2'] = u601 + (1 + UB) * WB * sq(THETA * F(602, 201 * 400))
    rho1 = sq(F(3 * 602, 2 * 601))
    e3 = sq(THETA * max(F(602, 202 * 399), F(9 * 602, 2 * 601 * 601)))
    c['J3'] = u601 + (1 + W1 ** 3) * e3 + nu * ((1 + 2 * F(3, 8)) * rho1 + sq(THETA * F(602, 101 * 500)))
    e4o = sq(THETA * max(F(602, 201 * 400), F(9 * 602, 2 * 601 * 601)))
    iii4 = W1 * (1 + UB) ** 2 * e4o
    c['J4a'] = u601 + ubar(401) * rho1 + iii4
    c['J4b'] = u601 + ubar(201) * sq(THETA * F(9 * 602, 2 * 601 * 601)) + nu * rho1 + iii4
    c['J5ee'] = u601 + U1 * U1
    c['J5o1'] = u601 + (1 + nu) * F(602, 1202)
    c['J5o3'] = u601 + (1 + nu) * (1 + NU1) * sq(THETA * F(603, 4 * 598))
    c['J5os'] = u601 + ((1 + nu) * (1 + NU1) - 1)
    return c


def case_of(sp):
    """The inequality of part (P3) under which a row of m > 600 falls, or None if the row is heavy and has no class of
    one element (then it belongs to a family of part (P2)).  Returns (name for the row's number, name for its (O6)
    number or None)."""
    m = sum(sp)
    assert m > 600 and list(sp) == sorted(sp, reverse=True)
    k = len(sp)
    if m % 2 == 0:
        if k == 1 or (k == 2 and sp[1] == 1):
            return 'H1', None
        if k == 3 and sp[2] == 1:
            return 'H5', None
        if sum(sp[1:]) <= 200:
            return None
        if k == 2:
            return ('H2' if sp[0] % 2 == 0 else 'H3'), None
        if all(t % 2 == 0 for t in sp):
            return 'H4', None
        z = min(t for t in sp if t % 2 == 1)
        if z <= 99:
            return ('H6a1' if 20 * z < m else 'H6b1'), None
        return ('H6a2' if 40 * z < m else 'H6b2'), None
    if k == 1 or (k == 2 and sp[1] == 1):
        return 'J1', 'J1'
    if k == 3 and sp[2] == 1:
        a, c = sp[0], sp[1]
        if a % 2 == 0:
            return 'J5ee', 'J5ee'
        return ('J5o1' if c == 1 else 'J5o3'), 'J5os'
    if sum(sp[1:]) <= 200:
        return None
    if k == 2:
        return 'J2', 'J2'
    if all(t % 2 == 1 for t in sp):
        return 'J3', 'J3'
    z = min(t for t in sp if t % 2 == 0)
    return ('J4a', 'J4a') if 3 * z <= m else ('J4b', 'J4b')
