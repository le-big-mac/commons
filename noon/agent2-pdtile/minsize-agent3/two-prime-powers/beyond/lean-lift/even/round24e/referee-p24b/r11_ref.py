# Referee, second look: Remarks 10 and 11 of the revised text against exact counts, from the definition, with the
# STEPS of their proofs asserted as inclusions of sets.  what = a (sixteen and six) or b (fourteen and eight).
import sys, time
import numpy as np
from reflib2 import Big, B, crosscheck
from reflib import count_pairs, rand_class

what = sys.argv[1]; seed = int(sys.argv[2]); budget = float(sys.argv[3])
rng = np.random.default_rng(seed)
T12 = [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]
N1 = [2, 9, 15, 18, 20, 21, 22, 31, 33, 39]
T16 = [183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 620, 620, 700, 700, 908, 908]
T14 = [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]
INF = 10 ** 9
S8M = {(6, 2): 40, (5, 3): 6, (4, 3, 1): 0, (4, 2, 2): 24, (3, 3, 2): 4, (6, 1, 1): 8}
B2NUM = {(4, 2, 2): 46068, (5, 3): 43620, (6, 2): 43572, (6, 1, 1): 42804, (3, 3, 2): 41012, (4, 3, 1): 40468}
stats = {}
n11 = {"1": 0, "2": 0}; n10 = 0


def orbits(arr):
    m = 0
    for x in np.unique(arr):
        m |= int(x)
    return m


class CInfo:
    def __init__(self, A, n):
        self.C = Big(A, n)
        self.g = self.C.groups()
        C = self.C
        self.top = (what == 'a' and C.split == (12, 2, 2)) or (what == 'b' and C.split == (10, 2, 2))
        if self.top:
            pos = C.classes()[0]
            self.X = Big([C.A[i] for i in pos], n)
            self.sub = C.sub_index(pos)


def pairs(ci, K):
    gc, gk = ci.g, K.groups()
    a = b = 0
    for (m1, z1), c1 in gc.items():
        for (m2, z2), c2 in gk.items():
            if m1 & m2:
                if not z2:
                    a += c1 * c2
                elif not z1:
                    b += c1 * c2
    return a + b, a, b


def record(key, total, num, ta, tb, ci, K, label):
    st = stats.setdefault(key, {"n": 0, "best": None})
    st["n"] += 1
    if st["best"] is None or total > st["best"][0]:
        st["best"] = (total, num, ta, tb, ci.C.n, [int(x) for x in ci.C.A], [int(x) for x in K.A], (ci.C.j, ci.C.split), (K.j, K.split), label)


def check11(ci, K, label=""):
    """Remark 11: C of 3-split (12,2,2) or (10,2,2), O_K not empty, j_K > j_C"""
    global n11
    C = ci.C; X = ci.X; sub = ci.sub
    oK = K.n_(K.O); oC = C.n_(C.O); Zk = K.n_(K.Zge)
    assert oK >= 1 and K.j is not None and K.j > C.j
    assert oK <= (2 if what == 'a' else 8)
    assert oC <= (2338 if what == 'a' else 614)
    total, ta, tb = pairs(ci, K)
    z = 20 if what == 'a' else 70
    mOK = orbits(K.mask[K.O])
    assert (mOK & ~(K.bit_eq | K.bit_gt)) == 0, ("a signing of O_K bad below j_K", label)
    pA = (C.mask & mOK) != 0
    assert not (pA & ~C.III).any(), ("type A: a partner outside III(C)", label)
    jX = INF if X.j is None else X.j
    if K.j > jX:
        # sub-case j_K > j_X
        assert X.III[sub[pA]].all(), ("type A: the part on X is not in III(X)", label)
        assert X.n_(X.III) <= X.m <= (584 if what == 'a' else 156)
        assert ta <= oK * 4 * X.n_(X.III) <= (4672 if what == 'a' else 4992), ("type A", label)
        assert tb <= z * oC
        num = 51432 if what == 'a' else 47972
        assert total <= num, ("REMARK 11, j_K > j_X", label, total)
        n11["1"] += 1
        record("Remark 11, j_K > j_X", total, num, ta, tb, ci, K, label)
    else:
        U = orbits(K.mask[K.F0 & ~K.Zge])
        T = C.O & ((C.mask & U) != 0)
        t1 = T & C.Np
        t2 = T & ~C.Np & C.II
        t3 = T & ~C.Np & ~C.II
        assert C.n_(C.Np) <= (136 if what == 'a' else 34)
        assert C.n_(C.II & ~C.F0) <= (1652 if what == 'a' else 436), ("II minus F_0", label, C.n_(C.II & ~C.F0))
        assert not (t3 & ~C.III).any() and X.Np[sub[t3]].all(), ("kind (3)", label)
        k3 = C.III & ~C.F0 & X.Np[sub]
        assert C.n_(k3) <= (32 if what == 'a' else 8), ("the signings of kind (3)", label)
        nT = C.n_(T)
        assert nT <= (1820 if what == 'a' else 478), ("the signings with a partner of sum 0 outside Z_>=(K)", label, nT)
        assert C.n_(C.III) <= C.m and ta <= oK * C.n_(C.III)
        assert tb <= Zk * (oC - nT) + z * nT, ("type B", label)
        if what == 'a':
            assert Zk <= 8
            num = 49168
        else:
            assert Zk <= S8M[K.split]
            num = B2NUM[K.split]
        assert total <= num, ("REMARK 11, j_K <= j_X", label, total, num)
        n11["2"] += 1
        record("Remark 11, j_K <= j_X", total, num, ta, tb, ci, K, label + f" [signings with a partner of sum 0 outside Z_>=(K): {nT} = {C.n_(t1)} + {C.n_(t2)} + {C.n_(t3)}]")
    return total


def check10(ci, K, label=""):
    """Remark 10: K of 3-split (2,2,2) or (4,1,1) (six), (4,2,2) (eight), j_K < j_C (C without a split level too)"""
    global n10
    C = ci.C
    jc = INF if C.j is None else C.j
    assert K.j is not None and K.j < jc
    oK = K.n_(K.O)
    total, ta, tb = pairs(ci, K)
    if oK:
        mOK = orbits(K.mask[K.O])
        assert (mOK & ~K.bit_eq) == 0, ("Remark 10: a signing of O_K bad at v other than j_K", label)
        pA = (C.mask & mOK) != 0
        assert not (pA & ~C.N).any(), ("Remark 10: a partner outside N(C)", label)
    nN = C.n_(C.N)
    assert nN <= (12870 + 136 if what == 'a' else 3432 + 34)
    assert ta <= oK * nN
    num = 46428 if what == 'a' else 44028
    assert total <= num, ("REMARK 10", label, total)
    n10 += 1
    record("Remark 10", total, num, ta, tb, ci, K, label)
    return total


t0 = time.time()
r = 16 if what == 'a' else 14
kr = 6 if what == 'a' else 8
# the float table against the int64 table of reflib.Cls on classes of ten and twelve and one of fourteen
crosscheck(T12, 45); crosscheck(N1, 45); crosscheck([3 * t for t in T12], 405); crosscheck(T14, 945)
print("the float64 tables equal the int64 tables on four classes (asserted)")

# ---- Remark 10: the two pairs said to attain it
if what == 'a':
    ci = CInfo([3 * t for t in T16], 2835); K = Big([0, 0, 35, 35, 70, 70], 2835)
else:
    ci = CInfo([3 * t for t in T14], 2835); K = Big([0, 0, 0, 0, 35, 35, 70, 70], 2835)
tot = check10(ci, K, "the referee p24a's pair")
print(f"Remark 10: three times T{r}'s multiset on Z_2835 beside {K.A}: {tot} pairs; C {(ci.C.j, ci.C.split)} |O| {ci.C.n_(ci.C.O)} |N'| {ci.C.n_(ci.C.Np)}; K {(K.j, K.split)} |O| {K.n_(K.O)}")
assert tot == (46428 if what == 'a' else 44028)
# further classes K of the 3-splits of Remark 10 at level 1 beside the same C (level 2)
tried = 0
while tried < 60:
    s = [(2, 2, 2), (4, 1, 1)][int(rng.integers(0, 2))] if kr == 6 else (4, 2, 2)
    Kk = rand_class(s, 1, 4, 35, rng, pstay=float(rng.choice([0.3, 0.6, 0.85])))
    K = Big(Kk, 2835)
    tried += 1
    if K.j == 1 and K.split == s:
        check10(ci, K, "[random K beside the named C]")
print(f"Remark 10: {n10} pairs so far; {time.time() - t0:.0f} seconds")


def kbuilds(n, K3, lo):
    out = []
    for t in range(lo, K3 + 1):
        u = 3 ** (t - 1)
        if kr == 6:
            out.append([0, 0, u, u, 2 * u, 2 * u])
            for v in range(t + 1, K3 + 1):
                w = 3 ** (v - 1)
                out.append([0, w, 2 * w, u, u + w, u + 2 * w])
        else:
            out.append([0, 0, 0, 0, u, u, 2 * u, 2 * u])
            for v in range(t + 1, K3 + 1):
                w = 3 ** (v - 1)
                out.append([0, 0, w, w, u, u, 2 * u, 2 * u])
                out.append([0, w, 2 * w, u, u + w, u + 2 * w, 2 * u, 2 * u])
                out.append([0, 0, w, w, 2 * w, 2 * w, u, u])
                out.append([0, 0, 0, w, 2 * w, u, u + w, u + 2 * w])
    return out


cis = []
for (K3, m) in ((4, 5), (5, 5)) if what == 'a' else ((4, 5), (5, 5), (4, 35)):
    n = 3 ** K3 * m
    Xs = []
    if what == 'a':
        for a in range(1, K3 - 1):
            Xs.append([(3 ** a * t) % n for t in T12])
        Xs += [[0] * 12, [0] * 8 + [3, 3, 6, 6], [0, 0, 0, 0, 9, 9, 18, 18, 3, 3, 6, 6], [0] * 10 + [3, 3], [(9 * z) % n for z in N1] + [3, 3],
               [0] * 4 + [3] * 4 + [6] * 4, [0] * 6 + [3] * 4 + [6] * 2]
    else:
        for a in range(1, K3 - 1):
            Xs.append([(3 ** a * t) % n for t in N1])
        Xs += [[0] * 10, [0] * 6 + [3, 3, 6, 6], [0, 0, 9, 9, 18, 18, 3, 3, 6, 6], [0] * 4 + [3] * 4 + [6] * 2, [0] * 8 + [3, 3]]
    Cl = [X + [1, 1, 2, 2] for X in Xs]
    if what == "b" and m == 35:
        Cl = [T14, [3 * t for t in T14]]
    if len(sys.argv) > 4 and sys.argv[4] == "lift":
        if not (what == "b" and m == 35):
            continue
        from reflib import crt
        def lift(x):
            y = ((x % 27) - 1) // 3
            return crt((1 + 9 * y) % 81, 4, x % 35, 35)
        Cl = [[lift(x) if x % 3 == 1 else crt(x % 81, 4, x % 35, 35) for x in T14]]
    for A in Cl:
        if time.time() - t0 > 0.45 * budget:
            break
        ci = CInfo(A, n)
        if not ci.top:
            continue
        cis.append((ci, K3, m))
        for Kk in kbuilds(n, K3, ci.C.j + 1):
            K = Big(Kk, n)
            if K.n_(K.O) and K.j > ci.C.j:
                check11(ci, K, "[built]")
print(f"built: {len(cis)} classes C of the top 3-split; pairs of Remark 11 so far: {n11}; {time.time() - t0:.0f} seconds")
# ---- random classes K beside the built classes C
splitsK = [(2, 2, 2), (3, 3), (4, 1, 1)] if kr == 6 else [(4, 2, 2), (6, 2), (5, 3), (3, 3, 2), (4, 3, 1), (6, 1, 1)]
while time.time() - t0 < budget and cis:
    ci, K3, m = cis[int(rng.integers(0, len(cis)))]
    n = ci.C.n
    s = splitsK[int(rng.integers(0, len(splitsK)))]
    j = int(rng.integers(1, K3 + 1))
    Kk = rand_class(s, j, K3, m, rng, pstay=float(rng.choice([0.3, 0.6, 0.85])))
    K = Big(Kk, n)
    if K.n_(K.O) == 0 or K.j is None:
        continue
    if K.j > ci.C.j:
        check11(ci, K, "[random K]")
    elif K.j < ci.C.j and ((kr == 6 and K.split in ((2, 2, 2), (4, 1, 1))) or (kr == 8 and K.split == (4, 2, 2))):
        check10(ci, K, "[random K]")
print(f"r11_ref.py {what}: seed {seed}: pairs of Remark 11: {n11} (sub-case j_K > j_X: '1'; j_K <= j_X: '2'); pairs of Remark 10: {n10}; {time.time() - t0:.0f} seconds; no assertion failed")
for key, st in sorted(stats.items()):
    b = st["best"]
    print(f"   {key}: {st['n']} pairs; the largest count {b[0]} (type A {b[2]}, type B {b[3]}); the number of its case {b[1]}; Z_{b[4]}; C {b[7]}: {b[5]}; K {b[8]}: {b[6]} {b[9]}")
