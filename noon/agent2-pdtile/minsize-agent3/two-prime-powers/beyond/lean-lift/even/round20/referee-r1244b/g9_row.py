# Referee (main copy): twenty elements with first split (12,4,4).  Lemma W16 (1), Theorem R, Lemma S44 against exact
# counts from the definition (all 1048576 signings, every divisor; the exact zero test of f8_t.bad_at).
# usage: m_row2.py seed seconds mode     mode: named | built | b44 | climbS | climbT   (second version: see m_edit.py)
import sys, time, random, itertools
import numpy as np
from f8_t import bad_at, divisors, v_p, signs, one_group5, split3, live5

seed = int(sys.argv[1]); secs = float(sys.argv[2]); mode = sys.argv[3]
rng = random.Random(seed); t0 = time.time()

S10 = signs(10); S8 = signs(8)
# order of the elements: C (12), Y (4), Z (4); i = signs of elements 0..9, j = of elements 10..19
SC = S10.sum(1)[:, None] + S10[:, :2].sum(1)[None, :]
SY = 0 * S10.sum(1)[:, None] + S10[:, 2:6].sum(1)[None, :]
SZ = 0 * S10.sum(1)[:, None] + S10[:, 6:10].sum(1)[None, :]
TOT = SC + SY + SZ
F0 = TOT == 0
EQ3 = (SC == SY) & (SY == SZ)
EALL = EQ3 & ~F0
assert int(EALL.sum()) == 26334
G = np.arange(1024)[:, None] + (np.arange(1024)[None, :] << 10)      # global index, bit t = element t has sign -1
TOT8 = S8.sum(1)[:, None] + S8.sum(1)[None, :]
WT = {0: 6, 2: 4, -2: 4, 4: 1, -4: 1}

def nprime16(A, n):
    acc = np.zeros((256, 256), dtype=bool)
    for e in divisors(n):
        if e > 1 and e % 3:
            acc |= bad_at(A, e, 8)
    return acc & (TOT8 != 0)

def ostar(C, n):
    """O*(C): signings of the twelve elements C (in this order) outside F_0(C), bad at some d with 3^(j_C) | d;
       and the index of c_0 (+ on the class of eight, - on the two pairs) if the 3-split of C is (8,2,2)"""
    jC, cl = split3(C, n)
    S6 = signs(6)
    tot = (S6.sum(1)[:, None] + S6.sum(1)[None, :])
    acc = np.zeros((64, 64), dtype=bool)
    if jC is not None:
        for d in divisors(n):
            if d % 3 ** jC == 0: acc |= bad_at(C, d, 6)
    acc &= tot != 0
    flat = acc.T.reshape(-1)             # index i + 64 j, bit t = element t has sign -1
    c0 = None
    if jC is not None and [len(c) for c in cl] == [8, 2, 2]:
        small = cl[1] + cl[2]
        # positions of the four elements of the pairs in C (as multiset: the residues modulo 3^jC decide)
        r8 = cl[0][0] % 3 ** jC
        c0 = sum(1 << t for t, x in enumerate(C) if x % 3 ** jC != r8)
    return int(flat.sum()), flat, c0

def W_of(NA):
    ii, jj = np.nonzero(NA)
    tau = -S8[jj][:, 4:8].sum(1)             # the marked four are the last four of the sixteen
    return int(sum(WT[int(t)] for t in tau)), len(ii)

viol = []; best = {}; stats = {}
def rec(key, val, B, n, extra=""):
    if key not in best or val > best[key][0]:
        best[key] = (val, n, list(B), extra)

def analyse(B, n):
    j0, cls = split3(B, n)
    if j0 is None or [len(c) for c in cls] != [12, 4, 4]:
        return None
    C, Y, Z = cls
    el = C + Y + Z
    N = F0.copy(); II = np.zeros_like(F0); III = np.zeros_like(F0); LOW = np.zeros_like(F0)
    for d in divisors(n):
        if d == 1: continue
        b = bad_at(el, d, 10)
        v = v_p(d, 3)
        if v == 0: N |= b
        elif v < j0: LOW |= b
        elif v == j0: II |= b
        else: III |= b
    bad = N | II | III | LOW
    NP = N & ~F0
    S = II & ~F0 & ~EQ3
    IIIo = III & ~F0 & ~NP
    out = int((bad & ~F0).sum())
    nS = int(S.sum()); nN = int(NP.sum()); nIII = int(IIIo.sum())
    def chk(c, name, *a):
        if not c: viol.append((name, n, list(B)) + a)
    chk(not (LOW & ~N).any(), "R0")
    chk(not (EALL & ~II).any(), "E not inside II")
    chk(not (bad & ~F0 & ~(EALL | S | IIIo | NP)).any(), "cover")
    chk(not (S & ((SY != SZ) | (SC == SY))).any(), "W16 (1): sums of a signing of S'")
    # eta = (eps|C, -eps|Y) in N'(C u Y);  eta' = (eps|C, -eps|Z) in N'(C u Z)
    NA = nprime16(C + Y, n); NAp = nprime16(C + Z, n)
    g = G[S]
    ia = g & 0xFF
    ja = ((g >> 8) & 0xF) | ((((~g) >> 12) & 0xF) << 4)
    jap = ((g >> 8) & 0xF) | ((((~g) >> 16) & 0xF) << 4)
    chk(bool(NA[ia, ja].all()), "W16 (1): eta not in N'(A)")
    chk(bool(NAp[ia, jap].all()), "W16 (1): eta' not in N'(A')")
    WY, nA = W_of(NA); WZ, nAp = W_of(NAp)
    def n5of(A):
        i1, fulls, rest = live5(A, n)
        return 0 if i1 is None else int((bad_at(A, 5 ** i1, 8) & (TOT8 != 0)).sum())
    n5A = n5of(C + Y); n5Ap = n5of(C + Z)
    if n5A == 0 and n5Ap == 0:
        rec("|S'| when N_5(A) and N_5(A') are empty", nS, B, n, (nA, nAp, WY, WZ))
        chk(nA <= 96 and nAp <= 96, "N_5 empty and more than 96", nA, nAp)
        chk(WY <= 576 and WZ <= 576, "N_5 empty and W > 576", WY, WZ)
    chk(nS <= WY and nS <= WZ, "|S'| > W", nS, WY, WZ)
    chk(WY <= 600 and WZ <= 600 and nS <= 600, "600", nS, WY, WZ)
    chk(nIII <= 5256, "III outside N' > 5256", nIII)
    chk(nN <= 2178, "N' > 2178", nN)
    chk(out <= 34368, "MORE THAN 34368", out)
    chk(out <= 34266, "more than 34266 (Theorem R+)", out)
    chk(out + 184756 <= 219190, "MORE THAN 219190 BAD SIGNINGS", out)
    g5 = one_group5(B, n)
    is44 = g5 is not None and sorted(g5[1].values()) == [4, 4, 4, 4, 4]
    kind = ""
    if is44:
        i5 = g5[0]
        kY = tuple(sorted((sum(1 for y in Y if y % 5 ** i5 == r) for r in g5[1]), reverse=True))
        kZ = tuple(sorted((sum(1 for z in Z if z % 5 ** i5 == r) for r in g5[1]), reverse=True))
        two = kY[:2] == (2, 2) and kZ[:2] == (2, 2)
        kind = "44 " + ("two-two" if two else "other")
        stats[kind] = stats.get(kind, 0) + 1
        chk(nS <= 224, "S44: > 224", nS)
        chk(nS <= 160, "referee E1: > 160 under (4,4,4,4,4)", nS)
        if not two: chk(nS <= 44, "referee E1: > 44 for the other positions", nS, kY, kZ)
        chk(nS + nN <= 2338, "referee E1: > 2338", nS + nN)
        if not two: chk(nS <= 60, "S44: > 60", nS, kY, kZ)
        chk(nS + nN <= 2402, "S44: > 2402", nS + nN)
        rec("|S'| under (4,4,4,4,4) " + ("two-two" if two else "other"), nS, B, n, (nN, kY, kZ))
        rec("|S'| + |N'| under (4,4,4,4,4)", nS + nN, B, n)
    else:
        if nN > 2076: viol.append(("N' > 2076 outside (4,4,4,4,4)", n, list(B), nN))
        rec("|N'| outside (4,4,4,4,4)", nN, B, n)
    nO, omask, c0 = ostar(C, n)
    if is44:
        chk(nIII <= 5216, "III44: > 5216", nIII, nO)
        if nO <= 144: chk(nIII <= 5184, "III44: > 5184 with |O*| <= 144", nIII, nO)
        chk(nO in (146,) or nO <= 144, "|O*| is 145", nO)
        chk(out <= 33888, "R44: MORE THAN 33888 under (4,4,4,4,4)", out)
        if nO <= 144: chk(out <= 33856, "R44: more than 33856 with |O*| <= 144", out)
        rec("out under (4,4,4,4,4)", out, B, n, (nO, nS, nN, nIII))
        rec("III outside F_0 and N' under (4,4,4,4,4)", nIII, B, n, (nO,))
        if nO == 146:
            stats["44 with |O*(C)| = 146"] = stats.get("44 with |O*(C)| = 146", 0) + 1
            rec("out under (4,4,4,4,4) with |O*(C)| = 146", out, B, n, (nS, nN, nIII))
            i5 = g5[0]
            vC = tuple(sorted((sum(1 for x in C if x % 5 ** i5 == r) for r in g5[1]), reverse=True))
            chk(vC in ((4, 2, 2, 2, 2), (3, 3, 2, 2, 2)), "III44: vector of C", vC)
            chk(c0 is not None and bool(omask[c0]) and bool(omask[c0 ^ 0xFFF]), "III44: +-c_0 not in O*(C)")
            gC = G[IIIo] & 0xFFF
            n0 = int(((gC == c0) | (gC == (c0 ^ 0xFFF))).sum()) if c0 is not None else -1
            chk(0 <= n0 <= 32, "III44: more than 32 signings of III outside N' with part +-c_0 on C", n0)
            chk(nIII - n0 <= 5184, "III44: the other parts", nIII - n0)
            rec("signings of III outside N' with part +-c_0 on C", n0, B, n)
            for M, nm in ((Y, "Y"), (Z, "Z")):
                chk(len({x % 5 ** i5 for x in M}) >= 2, "III44: " + nm + " in one class of 5")
    stats["all"] = stats.get("all", 0) + 1
    stats["last III outside F_0"] = int((III & ~F0).sum())
    info = {"Ostar": nO, "III_F0": int((III & ~F0).sum()), "S0": (nS if (n5A == 0 and n5Ap == 0) else -1), "out": out, "E": 26334, "S": nS, "N": nN, "IIIo": nIII, "SuN": int((S | NP).sum()), "WY": WY, "WZ": WZ, "nA": nA, "nAp": nAp, "j0": j0}
    rec("out", out, B, n, info); rec("|S'|", nS, B, n, info); rec("|N'|", nN, B, n, info)
    rec("III outside F_0 and N'", nIII, B, n, info); rec("|S'| + |N'|", nS + nN, B, n, info)
    if nS == WY or nS == WZ: stats["|S'| = W met"] = stats.get("|S'| = W met", 0) + 1
    return info

NAMED = [
 ("the brief's best of the row", 2835, [591, 591, 643, 643, 684, 684, 1176, 1176, 1227, 1227, 1275, 1275, 1467, 1467, 1973, 1973, 1973, 1973, 2533, 2533]),
 ("the text's |S'| = 584", 2835, [591, 591, 643, 643, 684, 684, 1068, 1068, 1176, 1176, 1227, 1227, 1275, 1275, 1973, 1973, 1973, 1973, 2533, 2533]),
 ("the text's |N'| = 2178", 945, [93, 93, 135, 135, 199, 199, 222, 222, 315, 315, 329, 329, 543, 543, 631, 631, 846, 846, 932, 932]),
 ("the text's 5256 in III", 945, [55, 55, 55, 55, 420, 420, 486, 486, 618, 618, 627, 627, 650, 650, 650, 650, 789, 789, 876, 876]),
 ("the text's |S'| = 160 under (4,4,4,4,4)", 105, [24, 24, 27, 27, 33, 33, 35, 35, 39, 39, 56, 56, 70, 70, 72, 72, 78, 78, 91, 91]),
 ("referee: N_5(A) empty, (10,1^6) at 7 and (12,1,1,1,1) at 5 in A", 105, [0, 0, 15, 30, 45, 60, 75, 90, 21, 42, 63, 84, 70, 70, 70, 70, 35, 35, 35, 35]),
 ("first report E4 (33736 = 26334 + 5216 + 2186)", 945, [81, 81, 150, 150, 348, 348, 380, 380, 384, 384, 471, 471, 568, 568, 784, 784, 812, 812, 897, 897]),
 ("the author's 33824 under (4,4,4,4,4)", 2835, [164, 366, 417, 684, 730, 973, 1176, 1401, 1632, 1680, 1703, 1899, 2085, 2211, 2350, 2513, 2593, 2594, 2682, 2682]),
 ("the author's 33744 with a class of 146", 945, [28, 28, 213, 213, 285, 285, 434, 434, 519, 519, 595, 595, 627, 627, 741, 741, 812, 812, 891, 891]),
 ("Remark E: 9 x T12 on Z_405, Y = 1 four times, Z = 2 four times", 405, [9 * x for x in [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]] + [1] * 4 + [2] * 4),
 ("Remark E: 3 x T12 on Z_135, Y = 1 four times, Z = 2 four times", 135, [3 * x for x in [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]] + [1] * 4 + [2] * 4),
]

def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        M = n // m
        x += r * M * pow(M, -1, m)
    return x % n

def built():
    a3 = rng.choice([1, 1, 2, 3]); p3 = 3 ** a3
    five = rng.choice([5, 5, 5, 25]); seven = rng.choice([7, 7, 7, 1, 49]) if a3 < 3 else rng.choice([7, 1])
    mods = [p3, five] + ([seven] if seven > 1 else [])
    n = 1
    for m in mods: n *= m
    pairs = rng.random() < 0.7
    # residues modulo 3^a3: C = class 0, Y = class 1, Z = class 2 modulo 3; deeper digits by blocks
    def deep(size, c):
        out = []
        while len(out) < size:
            v = c + 3 * rng.randrange(p3 // 3) if p3 > 3 else c
            k = rng.choice([1, 2, 2, 4, 6]) if size == 12 else rng.choice([2, 4, 4])
            out += [v] * k
        return out[:size]
    r3 = deep(12, 0) + deep(4, 1) + deep(4, 2)
    # residues of 5: mostly (4,4,4,4,4), with Y and Z in every kind of position; else heavy lists
    u = rng.random()
    if u < 0.6 or mode == "b44":
        slots = [c for c in range(5) for _ in range(4)]
        def take(vec):
            cs = rng.sample(range(5), len(vec)); got = []
            for c, k in zip(cs, vec):
                for _ in range(k):
                    if c in slots: slots.remove(c); got.append(c)
                    else: return None
            return got
        while True:
            slots = [c for c in range(5) for _ in range(4)]
            kY = rng.choice([(2, 2), (2, 2), (2, 2), (4,), (3, 1), (2, 1, 1), (1, 1, 1, 1)]); kZ = rng.choice([(2, 2), (2, 2), (2, 2), (4,), (3, 1), (2, 1, 1), (1, 1, 1, 1)])
            y = take(kY); z = take(kZ) if y is not None else None
            if y is not None and z is not None: break
        cpart = list(slots); rng.shuffle(cpart) if rng.random() < 0.5 else None
        r5 = cpart + y + z
    else:
        L = rng.choice([(6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2), (10,4,2,2,2), (12,2,2,2,2), (4,4,4,4,4), (5,5,4,4,2), (7,5,4,2,2)])
        r5 = [c for c, s in enumerate(L) for _ in range(s)]
        v = rng.random()
        if v < 0.4: rng.shuffle(r5)
        elif v < 0.7:
            # A = C u Y one full group (4,4,4,2,2) or (6,4,2,2,2) or (8,2,2,2,2) with Y inside one class; Z anywhere
            La = rng.choice([(4,4,4,2,2), (6,4,2,2,2), (8,2,2,2,2)])
            ra = [c for c, s in enumerate(La) for _ in range(s)]
            yy = [0, 0, 0, 0]; ra = ra[4:]; rng.shuffle(ra) if rng.random() < 0.5 else None
            zc = rng.choice([[c, c, c, c] for c in range(5)] + [[c, c, d, d] for c in range(5) for d in range(5) if c != d])
            r5 = ra + yy + zc
    if five == 25:
        lift = {c: 5 * rng.randrange(5) for c in range(5)}
        r5 = [c + (lift[c] if rng.random() < 0.8 else 5 * rng.randrange(5)) for c in r5] if rng.random() < 0.5 else [5 * c + rng.randrange(1) for c in r5]
    cols = [r3, r5]
    if seven > 1:
        L7 = rng.choice([(4,4,4,2,2,2,2), (8,2,2,2,2,2,2), (6,4,2,2,2,2,2), (4,2,2,2,2,2,2), (10,2,2,2,2,1,1), (14,1,1,1,1,1,1), (6,6,2,2,2,1,1)])
        r7 = [c for c, s in enumerate(L7) for _ in range(s)]
        r7 = (r7 + [rng.randrange(7) for _ in range(20)])[:20]
        v = rng.random()
        if v < 0.5: rng.shuffle(r7)
        if seven == 49: r7 = [7 * c for c in r7] if rng.random() < 0.5 else [c + 7 * rng.randrange(7) for c in r7]
        cols.append(r7)
    B = [crt([c[t] for c in cols], mods) for t in range(20)]
    if pairs:
        # make ten pairs: copy each even position to the next (keeps the classes modulo 3 only if the pair is in one class)
        for t in range(0, 20, 2):
            if rng.random() < 0.8 and (mode != 'b44' or (B[t + 1] - B[t]) % five == 0): B[t + 1] = B[t]
    return sorted(B), n

def mutate(B, n):
    B = list(B)
    t = rng.randrange(20)
    u = rng.random()
    cand = [x for x in range(n) if x % 3 == B[t] % 3] if n <= 945 else None
    if u < 0.5:
        s = rng.randrange(20)
        m = rng.choice([q for q in (5, 25, 7, 49, 9, 27, 81) if n % q == 0] or [n])
        other = n // m
        # give element t the residue of element s modulo m, keeping its residue modulo 3 when m is a power of 3
        newr = B[s] % m
        if m % 3 == 0: newr = (newr - newr % 3 + B[t] % 3) % m
        B[t] = crt([newr, B[t] % other], [m, other]) if (other > 1 and np.gcd(m, other) == 1) else B[t]
    else:
        x = rng.randrange(n // 3) * 3 + B[t] % 3
        B[t] = x
        if rng.random() < 0.5:
            same = [k for k in range(20) if k != t and B[k] % 3 == x % 3]
            if same: B[rng.choice(same)] = x
    return B

count = 0
if mode == "named":
    for name, n, B in NAMED:
        info = analyse(B, n); print(name, "Z_%d" % n, B, info, flush=True)
elif mode == "c146":
    T12A = [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]; T12B = [2, 5, 5, 13, 18, 22, 26, 26, 27, 29, 29, 38]
    while time.time() - t0 < secs:
        T = rng.choice([T12A, T12A, T12B]); a = rng.choice([3, 3, 4]); seven = rng.choice([1, 7, 7]); P3 = 3 ** a
        u = rng.choice([1, 2, 4, 5, 7, 8]); w = rng.choice([1, 2, 3, 4]); sh = rng.randrange(5)
        hi = {x: (rng.randrange(P3 // 27) if (a == 4 and rng.random() < 0.3) else 0) for x in set(T)}
        units = []                                    # (residue mod 3^a, residue mod 5, key of the unit)
        for x in T: units.append(((3 * ((u * x) % 9) + 27 * hi[x]) % P3, (w * x + sh) % 5, ("C", x)))
        free = []
        for r in range(5): free += [r] * (4 - sum(1 for q in units if q[1] == r))
        if rng.random() < 0.6 and sorted(free.count(r) for r in range(5)) == [0, 2, 2, 2, 2]:
            cs = [r for r in range(5) if free.count(r) == 2]; rng.shuffle(cs); free = [cs[0], cs[0], cs[1], cs[1], cs[2], cs[2], cs[3], cs[3]]
        else: rng.shuffle(free)
        for k, (c3, nm) in enumerate(((1, "Y"), (2, "Z"))):
            mode3 = rng.random()
            base = rng.randrange(P3 // 3)
            for t in range(4):
                r5 = free[4 * k + t]
                dig = base if mode3 < 0.6 else (base + (0 if r5 == free[4 * k] else 1 + rng.randrange(2))) % (P3 // 3) if mode3 < 0.85 else rng.randrange(P3 // 3)
                units.append((c3 + 3 * dig, r5, (nm, r5, dig)))
        mods = [P3, 5]; n = P3 * 5
        if seven == 7:
            keys = sorted(set(q[2] for q in units), key=str); rng.shuffle(keys)
            if rng.random() < 0.7 and len(keys) == 10:
                pat = [0, 0, 1, 1, 2, 2, 3, 4, 5, 6]; rng.shuffle(pat); r7 = dict(zip(keys, pat))
            else: r7 = {k: rng.randrange(7) for k in keys}
            mods.append(7); n *= 7
        B = sorted(crt([q[0], q[1]] + ([r7[q[2]]] if seven == 7 else []), mods) for q in units)
        if analyse(B, n) is not None: count += 1
elif mode in ("built", "b44"):
    while time.time() - t0 < secs:
        B, n = built()
        if analyse(B, n) is not None: count += 1
else:
    key = {"climbS": "S", "climbS0": "S0"}.get(mode, "out")
    if mode == "climbS0": NAMED[:] = NAMED[-1:]
    starts = [(n, B) for _, n, B in NAMED]
    while time.time() - t0 < secs:
        if rng.random() < 0.5: n, B = rng.choice(starts)
        else: B, n = built()
        info = analyse(B, n)
        if info is None: continue
        cur = info[key]; stall = 0
        while stall < 25 and time.time() - t0 < secs:
            Bm = mutate(B, n); inf2 = analyse(Bm, n)
            if inf2 is None: stall += 1; continue
            if inf2[key] >= cur:
                stall = 0 if inf2[key] > cur else stall + 1
                B, cur = Bm, inf2[key]
            else: stall += 1

print("seed", seed, "mode", mode, "seconds", int(time.time() - t0), "; multisets with first split (12,4,4) analysed:", stats)
print("violations:", len(viol))
for v in viol[:20]: print("   VIOLATION", v)
for k in sorted(best):
    print("   largest", k, ":", best[k][0], "on Z_%d" % best[k][1], best[k][2], best[k][3])
