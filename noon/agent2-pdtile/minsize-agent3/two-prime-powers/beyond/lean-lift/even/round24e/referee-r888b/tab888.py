# Referee's own tables for Lemma S888 (c), (d), (f) and Remark X (X2).
# Written from the statements of the text, not from the author's programs.
import sys, itertools
from math import comb
from functools import lru_cache

NO = int(sys.argv[1]) if len(sys.argv) > 1 else 96   # the bound for a union that is not large
HALF = NO // 2

def p(k, s):
    if (k + s) % 2 or abs(s) > k:
        return 0
    return comb(k, (k + s) // 2)

LARGE = {(4, 4, 4, 2, 2): 128, (6, 4, 2, 2, 2): 120, (8, 2, 2, 2, 2): 112}
for L, v in LARGE.items():           # five equal sums 2u, u = +-1
    assert v == 2 * 1 * eval("*".join(str(p(x, 2)) for x in L))

def comps(total, parts):
    if parts == 1:
        yield (total,)
        return
    for x in range(total + 1):
        for rest in comps(total - x, parts - 1):
            yield (x,) + rest

ROWS = list(comps(8, 5))
assert len(ROWS) == 495

def add(*ks):
    return tuple(sum(t) for t in zip(*ks))

def lst(k):
    return tuple(sorted(k, reverse=True))

@lru_cache(maxsize=None)
def a_num(kX, kXp):
    # largest number of signings of N_5 with one given part on X: over the vectors of class sums
    # that a part on X can have, sum over u of prod_c p(kXp(c), 2u - sigma_c)
    best = 0
    ranges = [range(-k, k + 1, 2) for k in kX]
    for sig in itertools.product(*ranges):
        tot = 0
        for u in (1, -1):
            pr = 1
            for c in range(5):
                pr *= p(kXp[c], 2 * u - sig[c])
                if pr == 0:
                    break
            tot += pr
        if tot > best:
            best = tot
    return best

@lru_cache(maxsize=None)
def Qclass(a, b, c, u, up):
    return sum(p(a, s) * p(b, s - 2 * u) * p(c, s - 2 * up) for s in range(-a, a + 1, 2))

def Q(kj, kl, km):
    tot = 0
    for u in (1, -1):
        for up in (1, -1):
            pr = 1
            for c in range(5):
                pr *= Qclass(kj[c], kl[c], km[c], u, up)
                if pr == 0:
                    break
            tot += pr
    return tot

def Q_direct(kj, kl, km):
    # the pairs of N_5(A_jl) x N_5(A_jm) with one common part on X_j, counted part by part:
    # sum over the vectors of class sums of a part on X_j of (number of parts) * (partners in N_5(A_jl)) * (partners in N_5(A_jm))
    tot = 0
    ranges = [range(-k, k + 1, 2) for k in kj]
    for sig in itertools.product(*ranges):
        mult = 1
        for c in range(5):
            mult *= p(kj[c], sig[c])
        nl = 0
        nm = 0
        for u in (1, -1):
            pl = 1
            pm = 1
            for c in range(5):
                pl *= p(kl[c], sig[c] - 2 * u)     # sigma_c(X_l) of eps = sigma_c(X_j) - 2u
                pm *= p(km[c], sig[c] - 2 * u)
            nl += pl
            nm += pm
        tot += mult * nl * nm
    return tot

# ---------- (G1): exactly one union large
pairs = [(k1, k2) for k1 in ROWS for k2 in ROWS if lst(add(k1, k2)) in LARGE]
print("pairs (k_1, k_2) with a large sum:", len(pairs))
best = (-1, None)
bylist = {}
avals = {}
for k1, k2 in pairs:
    L = lst(add(k1, k2))
    n5 = LARGE[L]
    a = a_num(k1, k2)
    b = a_num(k2, k1)
    v = min(NO * (a + 8), HALF * (n5 + 8)) + min(NO * (b + 8), HALF * (n5 + 8))
    if v > best[0]:
        best = (v, (k1, k2, a, b))
    if v > bylist.get(L, (-1,))[0]:
        bylist[L] = (v, a, b)
    avals.setdefault(L, set()).add(a)
print("(G1) largest bound for |T_1| + |T_2|:", best, "; with", NO, "*", HALF, "for T_3:", best[0] + NO * HALF)
for L in LARGE:
    print("    list", L, "largest", bylist[L], "values of a:", sorted(avals[L]))
# where a > 30
ex = set()
for k1, k2 in pairs:
    a = a_num(k1, k2)
    if a > 30:
        L = lst(add(k1, k2))
        c8 = [c for c in range(5) if k1[c] + k2[c] == 8]
        ex.add((L, a, tuple((k1[c], k2[c]) for c in c8), a_num(k2, k1)))
print("    a > 30 (list, a, (k_X, k_X') in the class of eight, a the other way):", sorted(ex))
# R886's 365 vectors: one order for each list
n365 = sum(1 for L in LARGE for k1 in ROWS if all(k1[c] <= L[c] for c in range(5)))
print("    vectors k_X with one order for each list:", n365)

# ---------- (G2): two unions large at one level
def kind23(k2, k3):
    s = add(k2, k3)
    if lst(s) in LARGE:
        return "L"
    if 16 in s:
        return "I"
    return "O"

def W_of(k1, k2, k3):
    # A_12, A_13 large at the level; A_23 of kind L, I or O
    L12 = lst(add(k1, k2)); L13 = lst(add(k1, k3))
    assert L12 in LARGE and L13 in LARGE
    kd = kind23(k2, k3)
    P1 = Q(k1, k2, k3) + 8 * min(a_num(k1, k3) + 8, 68) + 8 * a_num(k1, k2)
    if kd == "L":
        P2 = Q(k2, k1, k3) + 8 * min(a_num(k2, k3) + 8, 68) + 8 * a_num(k2, k1)
        P3 = Q(k3, k1, k2) + 8 * min(a_num(k3, k2) + 8, 68) + 8 * a_num(k3, k1)
    elif kd == "O":
        P2 = min(NO * (a_num(k2, k1) + 8), HALF * (LARGE[L12] + 8))
        P3 = min(NO * (a_num(k3, k1) + 8), HALF * (LARGE[L13] + 8))
    else:
        P2 = min(136 * (a_num(k2, k1) + 8), 68 * (LARGE[L12] + 8))
        P3 = min(136 * (a_num(k3, k1) + 8), 68 * (LARGE[L13] + 8))
    return P1 + P2 + P3, kd, (P1, P2, P3)

partners = {}
for k1, k2 in pairs:
    partners.setdefault(k1, []).append(k2)
nways = 0; nheavy = 0; nthree = 0
bestW = (-1, None); bestNH = (-1, None); bestI = (-1, None)
kinds = {"L": 0, "I": 0, "O": 0}
Wtop = {}
qchecked = 0
for k1, lst2 in partners.items():
    for k2 in lst2:
        for k3 in lst2:
            nways += 1
            tot = add(k1, k2, k3)
            heavy = all(x % 2 == 0 for x in tot)
            w, kd, Ps = W_of(k1, k2, k3)
            kinds[kd] += 1
            if heavy:
                nheavy += 1
            if kd == "L":
                nthree += 1
            if w > bestW[0]:
                bestW = (w, (k1, k2, k3, tot, kd, Ps))
            if not heavy and w > bestNH[0]:
                bestNH = (w, (k1, k2, k3, tot, kd, Ps))
            if kd == "I" and w > bestI[0]:
                bestI = (w, (k1, k2, k3, tot, kd, Ps))
            if kd == "I":
                # then B is (16,2,2,2,2) and X_1 its four classes of two
                assert lst(tot) == (16, 2, 2, 2, 2) and sorted(k1) == [0, 2, 2, 2, 2]
            Wtop[w] = Wtop.get(w, 0) + 1
            if nways % 97 == 0:      # the formula Q against the count part by part
                assert Q(k1, k2, k3) == Q_direct(k1, k2, k3)
                qchecked += 1
print("(G2) ways k with A_12 and A_13 large at one level:", nways, "; heavy:", nheavy, "; all three large:", nthree, "; kinds of A_23:", kinds)
print("     largest W:", bestW)
print("     largest W where B is not heavy:", bestNH)
print("     largest W with A_23 of kind I:", bestI)
print("     the largest values of W (value, ways):", sorted(Wtop.items(), reverse=True)[:8])
print("     Q against the count part by part on", qchecked, "ways: equal")
# the way of (f)
kf = ((8, 0, 0, 0, 0), (8, 0, 0, 0, 0), (0, 2, 2, 2, 2))
# named so that the common class of the two large unions is first: X_3 of the text's way
w, kd, Ps = W_of(kf[2], kf[0], kf[1])
print("(f) way", kf, ": bounds", Ps, "kind of the third union", kd, "W", w, "; Q of the class that is the four classes of two:", Q(kf[2], kf[0], kf[1]))
# the way of the largest W as the text names it
kt = ((0, 0, 0, 0, 8), (2, 2, 2, 2, 0), (2, 2, 2, 2, 0))
print("    the text's way", kt, ":", W_of(*kt))
print("maximum of the three cases:", max(3 * NO * HALF, best[0] + NO * HALF, bestW[0]), "=", (3 * NO * HALF, best[0] + NO * HALF, bestW[0]))
