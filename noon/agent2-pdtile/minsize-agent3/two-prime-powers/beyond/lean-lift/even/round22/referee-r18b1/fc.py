# Referee: Proposition 1, Lemma I22, Lemma S22 (and (F.3) for B) against exact counts on multisets of twenty-two
# elements with first split (18,2,2) at level 1, one full group at level 1 of 5 with one of the six lists.
# Order of the elements: C (18), P (2), P' (2).  usage: fc.py SEED SECONDS
import sys, time, random
import numpy as np
from rl import *
from consts import pure, Q, Li, Lh

seed = int(sys.argv[1]); secs = float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
stat = {}; mx = {}; fails = 0
def cnt(k, v=1): stat[k] = stat.get(k, 0) + v
def big(k, v):
    if k not in mx or v > mx[k]: mx[k] = v
def chk(name, cond, info):
    global fails
    cnt("asserted " + name)
    if not cond:
        fails += 1
        print("FAIL", name, info, flush=True)

six = [(6,4,4,4,4),(8,4,4,4,2),(6,6,4,4,2),(6,6,6,2,2),(8,6,4,2,2),(8,8,2,2,2)]

def build():
    s = list(rng.choice(six + [(6,4,4,4,4)] * 2))
    order = list(range(5)); rng.shuffle(order)
    s = [s[o] for o in order]
    case = rng.choice(["I", "I", "I", "II", "II2", "III", "III"])
    # classes modulo 5 of the four elements p1, p2, q, q'
    big4 = [t for t in range(5) if s[t] >= 4]
    if case == "I":
        a = rng.choice(big4); cl = [a, a, a, a]
    elif case == "II":
        ok = [(a, b) for a in range(5) for b in range(5) if a != b and s[a] >= 4 and s[b] >= 4]
        a, b = rng.choice(ok); cl = [a, a, b, b]
    elif case == "II2":
        twos = [t for t in range(5) if s[t] == 2]
        if not twos: return None
        b = rng.choice(twos); a = rng.choice([t for t in range(5) if t != b])
        cl = [a, a, b, b] if rng.random() < 0.5 else [b, b, a, a]
    else:
        while True:
            a, b = rng.sample(range(5), 2)
            if rng.random() < 0.5:
                c = rng.choice(range(5)); cl = [c, c, a, b]          # P inside a class, P' over two
            else:
                c, d = rng.sample(range(5), 2); cl = [c, d, a, b]    # both over two classes
            left = list(s)
            for t in cl: left[t] -= 1
            if min(left) >= 0: break
    left = list(s)
    for t in cl: left[t] -= 1
    if min(left) < 0: return None
    r5 = []
    for t in range(5): r5 += [t] * left[t]
    rng.shuffle(r5)
    r5 += cl
    # modulo 7
    mode7 = rng.choice(["rec", "rec", "recA", "rand", "list"])
    if mode7 in ("rec", "recA"):
        ls7 = [4, 4, 4, 2, 2, 2]                       # the classes of 7 inside C (18 elements)
        r7c = []
        for t, sz in enumerate(ls7): r7c += [t] * sz
        rng.shuffle(r7c)
        if mode7 == "rec": r7 = r7c + [6, 6, 6, 6]
        else:
            # P inside the class 3 (two there in C become ...): lay C as (4,4,2,2,2,2,2), P and P' into two classes of two
            ls7 = [4, 4, 2, 2, 2, 2, 2]; r7c = []
            for t, sz in enumerate(ls7): r7c += [t] * sz
            rng.shuffle(r7c)
            r7 = r7c + [2, 2, 3, 3]
        if rng.random() < 0.3:
            # pairs of C equal modulo 35 as far as the sizes allow: leave as dealt
            pass
    elif mode7 == "list":
        ls7 = list(rng.choice([(4,4,4,4,2,2,2), (6,4,4,2,2,2,2), (4,4,4,4,4,2,0), (8,4,2,2,2,2,2)]))
        r7 = []
        for t, sz in enumerate(ls7): r7 += [t] * sz
        rng.shuffle(r7)
    else:
        r7 = [rng.randrange(7) for _ in range(22)]
    extra = rng.choice([1, 1, 1, 11, 13])
    r3 = [0] * 18 + [1, 1, 2, 2]
    mods = [3, 5, 7] + ([extra] if extra > 1 else [])
    if extra > 1:
        if rng.random() < 0.5: rx = [rng.randrange(extra) for _ in range(22)]
        else:
            x = rng.randrange(extra); rx = [x] * 22
            for _ in range(rng.randint(0, 3)): rx[rng.randrange(22)] = rng.randrange(extra)
    res = [r3, r5, r7] + ([rx] if extra > 1 else [])
    n = 105 * extra
    B = [crt([rs[j] for rs in res], mods) for j in range(22)]
    return n, B, tuple(s), case, cl, mode7


def build25():
    """a second level of 5 inside the classes: P and P' each over the same two classes of at least six elements,
    elementwise congruent modulo 25 (and modulo 7), so that A and A' have two hosting classes ((1^5) or (3,1^4))"""
    s = list(rng.choice([(6,6,4,4,2), (6,6,6,2,2), (8,6,4,2,2), (8,8,2,2,2)]))
    order = list(range(5)); rng.shuffle(order)
    s = [s[o] for o in order]
    bigs = [t for t in range(5) if s[t] >= 6]
    a, b = rng.sample(bigs, 2)
    cl = [a, b, a, b]
    r25 = []; who = []
    for t in range(5):
        if t in (a, b):
            if s[t] == 6: ys = [0, 1, 2, 3]
            else: ys = rng.choice([[0, 0, 0, 1, 2, 3], [0, 1, 2, 3, 3, 3], [0, 0, 1, 1, 2, 3]])
        else:
            y0 = rng.randrange(5); ys = [y0] * s[t]
            if rng.random() < 0.2: ys = [rng.randrange(5) for _ in range(s[t])]
        r25 += [t + 5 * y for y in ys]
    r25 += [a + 20, b + 20, a + 20, b + 20]
    mode7 = rng.choice(["same", "list", "rand"])
    if mode7 == "same":
        x = rng.randrange(7); r7 = [x] * 22
    elif mode7 == "list":
        ls7 = [4, 4, 4, 2, 2, 2]; r7c = []
        for t, sz in enumerate(ls7): r7c += [t] * sz
        rng.shuffle(r7c)
        r7 = r7c + [6, 6, 6, 6]
    else:
        r7 = [rng.randrange(7) for _ in range(18)]
        x1, x2 = rng.randrange(7), rng.randrange(7)
        r7 += [x1, x2, x1, x2]
    r3 = [0] * 18 + [1, 1, 2, 2]
    n = 525
    B = [crt([r3[j], r25[j], r7[j]], [3, 25, 7]) for j in range(22)]
    return n, B, tuple(s), "III", cl, "h25-" + mode7

def count20(A, n):
    """N', E, Pure_1, Exc of twenty elements (divisors prime to 3)"""
    m = 20
    n3 = n // 3
    bad = bad_all(A, n3)
    sig = sums(m); F0 = sig == 0
    ds = [d for d in bad if d > 1]
    Np = np.zeros(1 << m, dtype=bool); E = np.zeros(1 << m, dtype=bool)
    for d in ds:
        Np |= bad[d]
        if d % 5: E |= bad[d]
    Np &= ~F0; E &= ~F0
    nmin = np.zeros(1 << m, dtype=np.int8)
    for d in ds:
        mn = bad[d].copy()
        for d2 in ds:
            if d2 != d and d % d2 == 0: mn &= ~bad[d2]
        nmin += mn & Np
    Exc = Np & (nmin >= 2)
    return bad, Np, E, bad[5], Exc, F0

nms = 0
M22 = 22
sig22 = sums(M22)
F0B = sig22 == 0
sC = subsum(M22, range(18)); sP = subsum(M22, [18, 19]); sQ = subsum(M22, [20, 21])
allidx = np.arange(1 << M22, dtype=np.int64)
while time.time() - t0 < secs:
    bb = build25() if rng.random() < 0.22 else build()
    if bb is None: continue
    n, B, s, case, cl, mode7 = bb
    nms += 1
    cnt("multisets"); cnt("multisets, case " + case); cnt("multisets on Z_%d" % n)
    if mode7.startswith("h25"): cnt("multisets with a second level of 5 (P, P' over the same two classes)")
    cnt("multisets, list %s" % (tuple(sorted(s, reverse=True)),))
    info = (n, B, s, case)
    bad = bad_all(B, n)
    tot = np.zeros(1 << M22, dtype=bool)
    Np = np.zeros(1 << M22, dtype=bool); EB = np.zeros(1 << M22, dtype=bool); II = np.zeros(1 << M22, dtype=bool)
    for d in bad:
        tot |= bad[d]
        if d == 1: continue
        if d % 3 == 0: II |= bad[d]
        else:
            Np |= bad[d]
            if d % 5: EB |= bad[d]
    Np &= ~F0B; EB &= ~F0B
    nbad = int(tot.sum())
    big("bad signings in all", nbad)
    if nbad > 836930: print("RECORD", nbad, info, flush=True)
    eq = (sC == sP) & (sP == sQ)
    T = II & ~F0B & eq
    Sp = II & ~F0B & ~eq
    S = Sp & ~Np
    chk("P1 |T| = 87516", int(T.sum()) == 87516, info)
    chk("P1 cover", bool(np.all((tot & ~F0B) <= (T | S | Np))), info)     # W is empty: the modulus has 3^1 only
    ip = np.nonzero(Sp)[0]
    chk("P1 on S': sigma(P) = sigma(P') != sigma(C)", bool(np.all((sP[ip] == sQ[ip]) & (sP[ip] != sC[ip]))), info)
    A = B[:20]; A2 = B[:18] + B[20:]
    badA, NpA, EA, PureA, ExcA, F0A = count20(A, n)
    badA2, NpA2, EA2, PureA2, ExcA2, _ = count20(A2, n)
    eta = (ip & ((1 << 20) - 1)) ^ (3 << 18)
    eta2 = ((ip & ((1 << 18) - 1)) | ((ip >> 20) << 18)) ^ (3 << 18)
    chk("P1 eta into N'(A), eta' into N'(A')", bool(np.all(NpA[eta]) and np.all(NpA2[eta2])), info)
    for e in badA:
        w = bad[3 * e][ip]
        chk("P1 eta, eta' bad at every e with eps bad at 3e", bool(np.all(badA[e][eta[w]]) and np.all(badA2[e][eta2[w]])), info + (e,))
    isx = np.nonzero(S)[0]
    nS = len(isx)
    etaS = (isx & ((1 << 20) - 1)) ^ (3 << 18)
    etaS2 = ((isx & ((1 << 18) - 1)) | ((isx >> 20) << 18)) ^ (3 << 18)
    tau = sP[isx]
    for nm, eS, Ex, NA in (("eta", etaS, ExcA, NpA), ("eta'", etaS2, ExcA2, NpA2)):
        u_, inv_, c_ = np.unique(eS, return_inverse=True, return_counts=True)
        mult = c_[inv_.reshape(-1)] if nS else np.zeros(0, dtype=np.int64)
        chk("P1 %s at most two-to-one, one-to-one where tau != 0" % nm, (nS == 0) or (int(mult.max()) <= 2 and bool(np.all(mult[tau != 0] == 1))), info)
        chk("I22 an %s with two preimages lies in Exc" % nm, (nS == 0) or bool(np.all(Ex[eS[mult == 2]])), info)
        chk("I22 |S| <= |N'| + |Exc| (%s)" % nm, nS <= int(NA.sum()) + int(Ex.sum()), info)
        if nS and int(mult.max()) == 2: cnt("multisets with an %s of two preimages in S" % nm)
    big("|Exc(A)| or |Exc(A')| in the row", max(int(ExcA.sum()), int(ExcA2.sum())))
    chk("R16b E20 on A, A'", int(EA.sum()) <= 128 and int(EA2.sum()) <= 128, info)
    # (F.3) for B
    cs = [subsum(M22, [j for j in range(22) if B[j] % 5 == t]) for t in range(5)]
    PureB = bad[5]
    chk("(F.3) for B: N' = (Pure minus F_0) u E", bool(np.all(Np == ((PureB & ~F0B) | EB))), info)
    chk("(F.3) for B: the number", int((PureB & ~F0B).sum()) == pure(s), info)
    chk("N22 (a): |E(B)| <= 514", int(EB.sum()) <= 514, info)
    big("|E(B)|", int(EB.sum())); big("|N'(B)| under %s" % (tuple(sorted(s, reverse=True)),), int(Np.sum()))
    ss = tuple(sorted(s, reverse=True))
    S1 = PureA[etaS]
    S1b = PureA2[etaS2]
    def inj(e): return len(np.unique(e)) == len(e)
    # (0)
    if cl[2] == cl[3] and s[cl[2]] >= 4:
        chk("S22 (0) eta injective outside S_1", inj(etaS[~S1]), info)
        chk("S22 (0) |S minus S_1| <= |E(A) minus Pure(A)| <= 128", int((~S1).sum()) <= int((EA & ~PureA).sum()) <= 128, info)
    if cl[0] == cl[1] and s[cl[0]] >= 4:
        chk("S22 (0) eta' injective outside S_1'", inj(etaS2[~S1b]), info)
        chk("S22 (0) |S minus S_1'| <= |E(A') minus Pure(A')| <= 128", int((~S1b).sum()) <= int((EA2 & ~PureA2).sum()) <= 128, info)
    if case == "I":
        a = cl[0]
        q = Q(s, a)
        chk("S22 (I) no signing of S_1 has tau = 0", not bool(np.any(tau[S1] == 0)), info)
        chk("S22 (I) |S_1| <= Q", int(S1.sum()) <= q, info)
        chk("S22 (I) eta injective on S", inj(etaS), info)
        chk("S22 (I) |S| <= Q + 128", nS <= q + 128, info)
        big("S22 (I) |S| under %s, P u P' in a class of %d (Q + 128 = %d)" % (ss, s[a], q + 128), nS)
        big("S22 (I) |S_1| under %s, class of %d (Q = %d)" % (ss, s[a], q), int(S1.sum()))
        if s[a] == 4:
            i1 = isx[S1]
            ok = True
            for t in range(5):
                if t == a: continue
                ok = ok and bool(np.all(np.abs(cs[t][i1]) == 2)) and bool(np.all(cs[t][i1] * 2 == -sP[i1] * 2))
            chk("S22 (I) the pattern Q5", ok, info)
            chk("S22 (I) |S| <= |N'(A)| = |Pure(A) minus F_0| + |E(A)|", nS <= int(NpA.sum()) and int(NpA.sum()) == int((PureA & ~F0A).sum()) + int(EA.sum()), info)
    elif case in ("II", "II2"):
        chk("S22 (II) |S| <= 256", nS <= 256, info)
        chk("the referee's own, sharper (II): |S| <= 128", nS <= 128, info)
        if case == "II":
            chk("the referee's own (II): |S_1| <= 2 and |S_1'| <= 2", int(S1.sum()) <= 2 and int(S1b.sum()) <= 2, info)
            big("(II) |S_1| or |S_1'|", max(int(S1.sum()), int(S1b.sum())))
        big("S22 (II) |S| (256; 128 with a class of two)", nS)
        if case == "II2":
            chk("S22 (II) |S| <= 128 if a pair is a class of two", nS <= 128, info)
            big("S22 (II) |S| with a pair a class of two (128)", nS)
            if s[cl[2]] == 2:
                chk("(F.4) (i) for A = B minus a class of two: N' = E, Exc empty", bool(np.all(NpA == EA)) and not ExcA.any(), info)
            if s[cl[0]] == 2:
                chk("(F.4) (i) for A' = B minus a class of two: N' = E, Exc empty", bool(np.all(NpA2 == EA2)) and not ExcA2.any(), info)
    else:
        # P' over two classes: A = B minus P'
        u = list(s); u[cl[2]] -= 1; u[cl[3]] -= 1
        us = tuple(sorted(u, reverse=True))
        bnd = 128 + Li(us) + Lh(us)
        chk("S22 (III) |S| <= 2 |N'(A)|", nS <= 2 * int(NpA.sum()), info)
        chk("S22 (III) |N'(A)| <= 128 + Li + Lh", int(NpA.sum()) <= bnd, info + (us,))
        chk("(F.4) (ii) for A: |N' minus E| <= Li + Lh", int((NpA & ~EA).sum()) <= Li(us) + Lh(us), info + (us,))
        big("S22 (III) |S| under %s" % (ss,), nS)
        big("S22 (III) |N'(A)| for the sizes %s (128 + Li + Lh = %d)" % (us, bnd), int(NpA.sum()))
        if cl[0] != cl[1]:
            u = list(s); u[cl[0]] -= 1; u[cl[1]] -= 1
            us = tuple(sorted(u, reverse=True))
            chk("S22 (III) by A': |S| <= 2 |N'(A')| <= 2 (128 + Li + Lh)", nS <= 2 * int(NpA2.sum()) <= 2 * (128 + Li(us) + Lh(us)), info + (us,))
    big("|S|", nS)
    big("Bad minus F_0", nbad - int(F0B.sum()))

print("SUMMARY seed", seed, "seconds", int(time.time() - t0), "multisets", nms, "failures", fails)
for k in sorted(stat): print("STAT", k, stat[k])
for k in sorted(mx): print("MAX", k, mx[k])
