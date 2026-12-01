# Referee's analysis of one multiset of twenty-two elements with first split (8,8,6): every set of the text counted
# from its definition, every clause of Statement C, Statements U14/U16 (as far as they touch the three unions),
# Lemma S886 and Theorem R886 asserted.  Written from the text's definitions; uses only rlib.py (mine).
import sys
import numpy as np
from math import comb
from itertools import product
import rlib

def p(k, s):
    if abs(s) > k or (k + s) % 2:
        return 0
    return comb(k, (k + s) // 2)

LARGE = [(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)]

def a_of(kA, kB):
    best = 0
    for sig in product(*[range(-k, k + 1, 2) for k in kA]):
        v = 0
        for u in (1, -1):
            t = 1
            for c in range(5):
                t *= p(kB[c], 2 * u - sig[c])
                if t == 0:
                    break
            v += t
        best = max(best, v)
    return best

def maxmult(idx, mask):
    if len(idx) == 0:
        return 0
    _, c = np.unique(idx & mask, return_counts=True)
    return int(c.max())

class Fail(Exception):
    pass

def need(cond, what, B, n):
    if not cond:
        raise Fail("CLAUSE FAILS: %s  multiset %s on Z_%d" % (what, sorted(B), n))

def analyse(B, n, least=False):
    assert len(B) == 22 and n % 2 == 1 and n % 3 == 0
    a3 = rlib.v_p(n, 3)
    j0 = None
    for j in range(1, a3 + 1):
        if len(set(b % 3 ** j for b in B)) > 1:
            j0 = j
            break
    assert j0 is not None
    cl = {}
    for b in B:
        cl.setdefault(b % 3 ** j0, []).append(b)
    sizes = sorted(len(v) for v in cl.values())
    assert sizes == [6, 8, 8], sizes
    eights = [v for v in cl.values() if len(v) == 8]
    six = [v for v in cl.values() if len(v) == 6][0]
    X, Xp, Y = eights[0], eights[1], six
    Bo = X + Xp + Y
    divs = rlib.divisors(n)
    masks = rlib.bad_masks(Bo, n, divs)
    s = rlib.sum_of(22)
    sX = rlib.sum_of(22, range(0, 8))
    sXp = rlib.sum_of(22, range(8, 16))
    sY = rlib.sum_of(22, range(16, 22))
    F0 = s == 0
    assert np.array_equal(masks[1], F0)
    Z = np.zeros(1 << 22, dtype=bool)
    N, low, II, III, bad = Z.copy(), Z.copy(), Z.copy(), Z.copy(), Z.copy()
    for d in divs:
        v = rlib.v_p(d, 3)
        bad |= masks[d]
        if v == 0:
            N |= masks[d]
        elif v < j0:
            low |= masks[d]
        elif v == j0:
            II |= masks[d]
        else:
            III |= masks[d]
    R = {"n": n, "j0": j0}
    need(not (low & ~N).any(), "(R0): bad at d with 0 < v_3(d) < j_0 lies in N", B, n)
    eq = (sX == sXp) & (sX == sY)
    need(np.array_equal(masks[3 ** j0], eq), "(F1): bad at 3^j0 exactly if three equal sums", B, n)
    E = eq & ~F0
    R["E"] = int(E.sum())
    need(R["E"] == 103616, "|E| = 103616", B, n)
    need(not (E & ~II).any(), "E in II", B, n)
    Sp = II & ~F0 & ~eq
    TX = Sp & (sX != sXp) & (sX != sY)
    TXp = Sp & (sXp != sX) & (sXp != sY)
    TY = Sp & (sY != sX) & (sY != sXp)
    need(np.array_equal(Sp, TX | TXp | TY), "S' = T_X u T_X' u T_Y", B, n)
    Np = N & ~F0
    III0 = III & ~F0
    out0 = bad & ~F0
    need(np.array_equal(out0, E | Sp | III0 | Np), "the cover of Statement C as an equality", B, n)
    R.update(S=int(Sp.sum()), TX=int(TX.sum()), TXp=int(TXp.sum()), TY=int(TY.sum()), III=int(III0.sum()),
             Np=int(Np.sum()), out0=int(out0.sum()), bad=int(bad.sum()))
    R["disjoint"] = (R["E"] + R["S"] + R["III"] + R["Np"] == R["out0"])
    R["S_and_Np"] = int((Sp & Np).sum())
    R["S_and_III"] = int((Sp & III0).sum())
    # pattern of the sums inside S'
    D = Sp & (sX != sXp) & (sX != sY) & (sXp != sY)
    R["Dall"] = int(D.sum())
    # the three unions
    A1, A2, A3 = X + Xp, X + Y, Xp + Y
    N1, _ = rlib.nprime(A1, n)
    N2, _ = rlib.nprime(A2, n)
    N3, _ = rlib.nprime(A3, n)
    i1, i2, i3 = np.flatnonzero(N1), np.flatnonzero(N2), np.flatnonzero(N3)
    n1, n2, n3 = len(i1), len(i2), len(i3)
    R.update(n1=n1, n2=n2, n3=n3)
    # memberships of Statement C
    sidx = np.flatnonzero(Sp)
    xb = sidx & 0xFF
    xpb = (sidx >> 8) & 0xFF
    yb = (sidx >> 16) & 0x3F
    m1 = sX[sidx] != sXp[sidx]
    m2 = sX[sidx] != sY[sidx]
    m3 = sXp[sidx] != sY[sidx]
    need(N1[(xb | ((xpb ^ 0xFF) << 8))[m1]].all(), "Statement C: (eps|X, -eps|X') in N'(A_1)", B, n)
    need(N2[(xb | ((yb ^ 0x3F) << 8))[m2]].all(), "Statement C: (eps|X, -eps|Y) in N'(A_2)", B, n)
    need(N3[(xpb | ((yb ^ 0x3F) << 8))[m3]].all(), "Statement C: (eps|X', -eps|Y) in N'(A_3)", B, n)
    R["memberships"] = int(m1.sum() + m2.sum() + m3.sum())
    need(n1 <= 136 and n2 <= 34 and n3 <= 34, "n_1 <= 136, n_2, n_3 <= 34", B, n)
    rho2 = maxmult(i2, 0xFF)
    rho3 = maxmult(i3, 0xFF)
    rho2Y = maxmult(i2, 0x3F << 8)
    rho3Y = maxmult(i3, 0x3F << 8)
    rho1X = maxmult(i1, 0xFF)
    rho1Xp = maxmult(i1, 0xFF << 8)
    R.update(rho2=rho2, rho3=rho3, rho2Y=rho2Y, rho3Y=rho3Y, rho1X=rho1X, rho1Xp=rho1Xp)
    # structures of 5
    def special(A):
        g = rlib.one_full_group(A, n, 5)
        if g is None:
            return False
        i, c = g
        if sorted(len(v) for v in c.values()) != [2, 2, 2, 2, 6]:
            return False
        big = [v for v in c.values() if len(v) == 6][0]
        return sorted(big) == list(range(8, 14))
    sp2, sp3 = special(A2), special(A3)
    g1 = rlib.one_full_group(A1, n, 5)
    large = g1 is not None and tuple(sorted((len(v) for v in g1[1].values()), reverse=True)) in LARGE
    gB = rlib.one_full_group(Bo, n, 5)
    listB = tuple(sorted((len(v) for v in gB[1].values()), reverse=True)) if gB is not None else None
    live1 = rlib.live_levels(A1, n, 5)
    R.update(sp2=sp2, sp3=sp3, large=large, listB=listB, live1=len(live1),
             list1=(tuple(sorted((len(v) for v in g1[1].values()), reverse=True)) if g1 is not None else None))
    # N_5 of the unions (bad at 5^(i_1), not of sum 0), from the definition
    def n5(A):
        lv = rlib.live_levels(A, n, 5)
        if not lv:
            return np.zeros(0, dtype=np.int64)
        idx = rlib.bad_at(A, 5 ** lv[0])
        sm = rlib.sum_of(len(A))
        return idx[sm[idx] != 0]
    n5_2, n5_3, n5_1 = n5(A2), n5(A3), n5(A1)
    R.update(n5_1=len(n5_1), n5_2=len(n5_2), n5_3=len(n5_3))
    # ---- Statement U14 for A_2 (parts X, Y) and A_3 (parts X', Y)
    need(rho2 <= (16 if sp2 else 11), "U14 (i) for A_2: rho_2 = %d, special %s" % (rho2, sp2), B, n)
    need(rho3 <= (16 if sp3 else 11), "U14 (i) for A_3: rho_3 = %d, special %s" % (rho3, sp3), B, n)
    if sp2:
        need(rho2Y <= 1, "U14 (ii) for A_2", B, n)
    if sp3:
        need(rho3Y <= 1, "U14 (ii) for A_3", B, n)
    if len(n5_2) == 0:
        need(n2 <= 22, "Remark N14' for A_2: N_5 empty and n_2 = %d" % n2, B, n)
    if len(n5_3) == 0:
        need(n3 <= 22, "Remark N14' for A_3: N_5 empty and n_3 = %d" % n3, B, n)
    # ---- Statement U16 for A_1
    if not large:
        need(n1 <= 96, "U16 (i): A_1 not large and n_1 = %d" % n1, B, n)
    if len(n5_1) == 0:
        need(n1 <= 96, "Remark N16' for A_1: N_5 empty and n_1 = %d" % n1, B, n)
    if not live1:
        need(n1 <= 80, "U16 (iii): no live level of 5 and n_1 = %d" % n1, B, n)
    a = b = None
    if large:
        i, c = g1
        res = sorted(c.keys())
        L = tuple(len(c[r]) for r in res)
        kX = tuple(sum(1 for t in c[r] if t < 8) for r in res)
        kXp = tuple(l - k for l, k in zip(L, kX))
        want = 2
        for l in L:
            want *= p(l, 2)
        need(len(n5_1) == want, "U16 (ii): |N_5(A_1)| = %d, wanted %d" % (len(n5_1), want), B, n)
        need(N1[n5_1].all(), "U16 (ii): N_5 in N'", B, n)
        need(n1 - len(n5_1) <= 8, "U16 (ii): at most 8 outside N_5 (%d)" % (n1 - len(n5_1)), B, n)
        a = a_of(kX, kXp)
        b = a_of(kXp, kX)
        need(maxmult(n5_1, 0xFF) == a, "U16 (ii): a is the largest number with one part on X", B, n)
        need(maxmult(n5_1, 0xFF << 8) == b, "U16 (ii): b is the largest number with one part on X'", B, n)
        R.update(a=a, b=b, out5=n1 - len(n5_1))
    # ---- Lemma S886
    need(2 * R["TY"] <= n2 * n3, "(a): |T_Y| <= n_2 n_3 / 2", B, n)
    need(R["TY"] <= 578, "(a): |T_Y| <= 578", B, n)
    need(R["TX"] <= rho2 * n1, "(a): |T_X| <= rho_2 n_1", B, n)
    need(R["TXp"] <= rho3 * n1, "(a): |T_X'| <= rho_3 n_1", B, n)
    if sp2:
        need(R["TY"] <= n3, "(b): A_2 special", B, n)
    if sp3:
        need(R["TY"] <= n2, "(b): A_3 special", B, n)
    if sp2 and sp3:
        c1 = (listB == (14, 2, 2, 2, 2) and large and R["list1"] == (8, 2, 2, 2, 2))
        c2 = (listB == (6, 4, 4, 4, 4) and not live1 and n1 <= 80)
        need(c1 or c2, "(c): both special", B, n)
        if c2:
            gb = gB[1]
            bigc = [v for v in gb.values() if len(v) == 6][0]
            need(sorted(bigc) == list(range(16, 22)), "(c): Y is the class of six", B, n)
    if listB == (6, 4, 4, 4, 4) and (sp2 or sp3):
        need(sp2 and sp3, "(c), last sentence", B, n)
    if not large:
        if not sp2 and not sp3:
            need(R["S"] <= 2690, "(d): neither special", B, n)
            R["case"] = "d-none"
        elif sp2 != sp3:
            need(R["S"] <= 2626, "(d): one special", B, n)
            R["case"] = "d-one"
        else:
            need(R["S"] <= 2594, "(d): both special", B, n)
            R["case"] = "d-both"
    else:
        need(R["TX"] <= min(16 * n1, 34 * a + 128), "(e): T_X", B, n)
        need(R["TXp"] <= min(16 * n1, 34 * b + 128), "(e): T_X'", B, n)
        need(R["TX"] + R["TXp"] <= 2082, "(e): 2082", B, n)
        need(R["S"] <= 2660, "(e): 2660", B, n)
        R["case"] = "e"
    need(R["S"] <= 2690, "(f)", B, n)
    need(R["III"] <= 16192, "Lemma III886 (the other referee's part)", B, n)
    need(R["Np"] <= 8206, "N22: 8206", B, n)
    need(R["out0"] <= 130704, "Theorem R886", B, n)
    need(R["bad"] == 705432 + R["out0"], "F_0 is bad", B, n)
    if least:
        first = {}
        seen = np.zeros(1 << 22, dtype=bool)
        for d in divs:
            new = masks[d] & ~seen
            c = int(new.sum())
            if c:
                first[d] = c
            seen |= masks[d]
        R["least"] = first
    return R

if __name__ == "__main__":
    import time
    cases = [
        ("the plan's best of the row, Z_8505", 8505, [316, 743, 2889, 3156, 4042, 5385, 5464, 7588, 7655, 7763, 8382]),
        ("the text's, Z_14175", 14175, [3, 1325, 1701, 5645, 6729, 10630, 11502, 12880, 13285, 13375, 14015]),
        ("Remark X, Z_155925", 155925, [13285, 15500, 20904, 54027, 55900, 58401, 99065, 119045, 124030, 127578, 140455]),
    ]
    for name, n, pairs in cases:
        t0 = time.time()
        B = [x for x in pairs for _ in range(2)]
        R = analyse(B, n, least=True)
        print(name)
        for k in sorted(R):
            print("   ", k, R[k])
        print("    seconds %.0f" % (time.time() - t0), flush=True)
    # the residues of the Z_155925 multiset modulo 14175
    print(sorted(x % 14175 for x in cases[2][2]), sorted(cases[1][2]))
