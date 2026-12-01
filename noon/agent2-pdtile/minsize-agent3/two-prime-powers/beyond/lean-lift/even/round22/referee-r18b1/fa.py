# Referee: Lemma F22 against exact counts.  U = a multiset in one group of 5 (i = 1), at most eight elements in each of
# the five classes modulo 5, with further levels of 5 inside the classes, on a modulus 5^K * m0 (m0 prime to 15).
# usage: fa.py SEED SECONDS
import sys, time, random
import numpy as np
from rl import *
from consts import pure, Li, Lh

seed = int(sys.argv[1]); secs = float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
stat = {}
mx = {}
fails = 0
def cnt(k, v=1): stat[k] = stat.get(k, 0) + v
def big(k, v):
    if k not in mx or v > mx[k]: mx[k] = v
def chk(name, cond, info):
    global fails
    cnt("asserted " + name)
    if not cond:
        fails += 1
        print("FAIL", name, info, flush=True)


import itertools as _it
from rl import comb_sum as _C
def Lh2(u):
    sevens = [t for t in range(5) if u[t] == 7]
    best = 0
    for asg in _it.product("hs", repeat=len(sevens)):
        role = dict(zip(sevens, asg))
        opts = []
        for t, r in enumerate(u):
            o = []
            if r == 5: o = [("h", 5, 1), ("h", -5, 1)]
            elif r == 7 and role[t] == "h": o = [("h", 5, 3), ("h", -5, 3)]
            elif r == 7: o = [("s", 7, 1), ("s", -7, 1)]
            elif r % 2 == 0: o = [("e", 0, _C(r, 0))]
            opts.append(o)
        tot = 0
        for ch in _it.product(*opts):
            if not any(c[0] == "h" for c in ch): continue
            if sum(c[1] for c in ch) == 0: continue
            p = 1
            for c in ch: p *= c[2]
            tot += p
        best = max(best, tot)
    return best

six = [(6,4,4,4,4),(8,4,4,4,2),(6,6,4,4,2),(6,6,6,2,2),(8,6,4,2,2),(8,8,2,2,2)]
named_u = [(5,3,4,4,4),(6,3,3,4,4),(5,5,4,4,2),(6,5,5,2,2),(7,5,4,2,2),(7,7,2,2,2),(6,6,6,1,1)]

def gen_y(r, K, mode):
    """the residues y (class t + 5*y mod 5^K) of r elements; y in [0, 5^(K-1))"""
    Y = 5 ** (K - 1)
    if mode == "one":
        y0 = rng.randrange(Y); return [y0] * r
    if mode == "pairs":
        ys = []
        while len(ys) < r:
            y0 = rng.randrange(Y); ys += [y0, y0]
        return ys[:r]
    if mode == "rand":
        return [rng.randrange(Y) for _ in range(r)]
    if mode in ("full1", "full3") and r >= 5:
        lev = rng.randint(2, K)           # the level of the full group
        if lev == 2:
            hi = [rng.randrange(Y // 5) if K == 3 and rng.random() < 0.3 else 0 for _ in range(5)]
            base = [j + 5 * hi[j] for j in range(5)]       # five classes modulo 25
            def insub(j): return j + 5 * (hi[j] if rng.random() < 0.7 else rng.randrange(Y // 5))
        else:
            a = rng.randrange(5)
            base = [a + 5 * j for j in range(5)]           # one class modulo 25, five classes modulo 125
            def insub(j): return a + 5 * j
        ys = list(base)
        extra = r - 5
        if mode == "full3" and extra >= 2:
            j = rng.randrange(5); ys += [insub(j), insub(j)]; extra -= 2
        while extra > 0:
            ch = rng.random()
            if ch < 0.5 and extra >= 2:
                if lev == 3 and rng.random() < 0.7:
                    a2 = rng.choice([x for x in range(5) if x != base[0] % 5]); y2 = a2 + 5 * rng.randrange(5)
                else:
                    y2 = rng.randrange(Y)
                ys += [y2, y2]; extra -= 2
            elif ch < 0.8:
                ys.append(insub(rng.randrange(5))); extra -= 1
            else:
                ys.append(rng.randrange(Y)); extra -= 1
        return ys
    return [rng.randrange(Y) for _ in range(r)]

def gen_m(r, m0, mode, R5):
    if m0 == 1: return [0] * r
    if mode == "same":
        x = rng.randrange(m0); return [x] * r
    if mode == "rand":
        return [rng.randrange(m0) for _ in range(r)]
    if mode == "pairsame":
        xs = []
        while len(xs) < r:
            x = rng.randrange(m0); xs += [x, x]
        return xs[:r]
    # "craft": residues modulo 7 laid for the signings of (F.2): odd classes on the set R5 (five residues) or on all
    # seven, even classes on the two missing residues and twins; the other primes of m0: one residue
    other = m0 // 7 if m0 % 7 == 0 else None
    if other is None:
        return [rng.randrange(m0) for _ in range(r)]
    while other % 7 == 0: other //= 7
    p7 = m0 // other
    miss = [x for x in range(7) if x not in R5]
    if r == 5: r7 = list(R5)
    elif r == 7: r7 = list(range(7))
    elif r % 2 == 0:
        r7 = list(miss)
        while len(r7) < r:
            x = rng.randrange(7); r7 += [x, x]
        r7 = r7[:r]
    else:
        r7 = [rng.randrange(7) for _ in range(r)]
    rng.shuffle(r7)
    o = rng.randrange(other)
    return [crt([x + 7 * (rng.randrange(p7 // 7) if rng.random() < 0.2 else 0), o], [p7, other]) if other > 1 else x + 7 * (rng.randrange(p7 // 7) if rng.random() < 0.2 else 0) for x in r7]

def build():
    K = rng.choice([2, 2, 3])
    m0 = rng.choice([1, 7, 7, 7, 49, 11, 13, 77, 91])
    r = rng.random()
    if r < 0.30:
        u = list(rng.choice(named_u)); rng.shuffle(u)
    elif r < 0.45:
        s = list(rng.choice(six)); a, b = rng.sample(range(5), 2); s[a] -= 1; s[b] -= 1; u = s; rng.shuffle(u)
    elif r < 0.55:
        s = list(rng.choice(six + [(4,4,4,4,4),(6,4,4,4,2),(6,6,4,2,2),(8,4,4,2,2),(8,6,2,2,2)]))
        if rng.random() < 0.5: s[rng.randrange(5)] = 0
        u = s; rng.shuffle(u)
    else:
        while True:
            u = [rng.choice([0, 1, 2, 3, 4, 5, 5, 6, 7, 7, 8]) for _ in range(5)]
            if 5 <= sum(u) <= 17: break
    if sum(u) >= 18 and m0 in (77, 91, 49) and K == 3:
        m0 = 7
    R5 = rng.sample(range(7), 5)
    gm = rng.choice(["same", "rand", "pairsame", "craft", "craft", "mix"])
    allsame = rng.random() < 0.15
    x0 = rng.randrange(m0)
    U = []; cls = []
    for t in range(5):
        rr = u[t]
        if rr == 0: continue
        if rr >= 5: mode = rng.choice(["full1", "full1", "full3", "one", "pairs", "rand"])
        else: mode = rng.choice(["one", "one", "pairs", "rand"])
        ys = gen_y(rr, K, mode)
        mm = gm if gm != "mix" else rng.choice(["same", "rand", "pairsame", "craft"])
        ms = [x0] * rr if allsame else gen_m(rr, m0, mm, R5)
        for y, x in zip(ys, ms):
            U.append(crt([t + 5 * y, x], [5 ** K, m0]) if m0 > 1 else t + 5 * y)
            cls.append(t)
    return K, m0, tuple(u), U, cls


def build_host():
    """classes laid so that signings bad at 5^k * m (k > i live) exist, and perturbed ones that the lemma excludes"""
    K = rng.choice([2, 3, 3])
    k = rng.randint(2, K)
    m0 = rng.choice([1, 7, 7, 7, 49, 11, 13, 77, 91])
    r = rng.random()
    if r < 0.2:
        u = list(rng.choice(named_u + [(5,5,5,5,0),(7,7,6,0,0),(7,5,8,0,0),(5,5,5,5,2),(7,7,4,2,0),(5,7,8,0,0)])); rng.shuffle(u)
        if sum(u) >= 18:
            m0 = rng.choice([1, 7, 7, 11, 13])
    else:
        while True:
            u = [rng.choice([0, 0, 0, 2, 2, 4, 5, 5, 5, 6, 7, 7, 7, 8, 8, 1, 3]) for _ in range(5)]
            if 5 <= sum(u) <= 17 and max(u) >= 5: break
    Y = 5 ** (K - 1)
    gm = rng.choice(["allsame", "allsame", "allsame", "persub", "rand"])
    x0 = rng.randrange(m0)
    perturb = rng.random() < 0.3
    U = []; cls = []
    for t in range(5):
        rr = u[t]
        if rr == 0: continue
        a = rng.randrange(5)
        def sub(j):
            if k == 2: return j + 5 * (0 if K == 2 else 0)
            return a + 5 * j
        def otherpair():
            if k == 3:
                a2 = rng.choice([x for x in range(5) if x != a]); return a2 + 5 * rng.randrange(5)
            return None
        ys = None; seven = False
        typ = None
        if rr == 5:
            typ = "h5"
        elif rr == 7:
            typ = rng.choice(["h7a", "h7b", "s7"])
        elif rr % 2 == 0:
            typ = rng.choice(["one", "pairs"])
        else:
            typ = "rnd"
        if perturb and rng.random() < 0.5:
            typ = rng.choice(["p-h5+x", "p-41111", "p-22111", "p-rnd", "p-h5+pairin", "p-one"])
        if typ == "h5":
            ys = [sub(j) for j in range(5)]
        elif typ == "h7a":
            y2 = otherpair()
            if y2 is None:
                j0 = rng.randrange(5); ys = [sub(j) for j in range(5)] + [sub(j0), sub(j0)]
            else:
                ys = [sub(j) for j in range(5)] + [y2, y2]
        elif typ == "h7b":
            j0 = rng.randrange(5); ys = [sub(j) for j in range(5)] + [sub(j0), sub(j0)]
        elif typ == "s7":
            j0 = rng.randrange(5); ys = [sub(j0)] * 7; seven = True
        elif typ == "one":
            j0 = rng.randrange(5); ys = [sub(j0)] * rr
        elif typ == "pairs":
            ys = []
            while len(ys) < rr:
                y2 = rng.randrange(Y); ys += [y2, y2]
            ys = ys[:rr]
        elif typ == "p-h5+x" and rr >= 5:
            ys = [sub(j) for j in range(5)] + [rng.choice([sub(rng.randrange(5)), rng.randrange(Y)]) for _ in range(rr - 5)]
        elif typ == "p-41111" and rr >= 8:
            j0 = rng.randrange(5); ys = [sub(j) for j in range(5)] + [sub(j0)] * 3
        elif typ == "p-22111" and rr >= 7:
            j0, j1 = rng.sample(range(5), 2); ys = [sub(j) for j in range(5)] + [sub(j0), sub(j1)] + [rng.randrange(Y) for _ in range(rr - 7)]
        elif typ == "p-h5+pairin" and rr >= 7:
            j0 = rng.randrange(5); ys = [sub(j) for j in range(5)] + [sub(j0), sub(j0)] + [sub(j0)] * (rr - 7)
        elif typ == "p-one":
            j0 = rng.randrange(5); ys = [sub(j0)] * rr; seven = (rr == 7)
        else:
            ys = [rng.randrange(Y) for _ in range(rr)]
        # residues modulo m0
        if m0 == 1:
            ms = [0] * rr
        elif seven and m0 % 7 == 0 and rng.random() < 0.85:
            p7 = 49 if m0 % 49 == 0 else 7
            other = m0 // p7
            if p7 == 49 and rng.random() < 0.5:
                base7 = rng.randrange(7); r7 = [base7 + 7 * j for j in range(7)]
            else:
                hh = rng.randrange(p7 // 7); r7 = [j + 7 * hh for j in range(7)]
            rng.shuffle(r7)
            o = x0 % other if other > 1 else 0
            ms = [crt([x, o], [p7, other]) if other > 1 else x for x in r7]
        elif gm == "allsame":
            ms = [x0] * rr
        elif gm == "persub":
            mp = {}
            ms = [mp.setdefault(y, rng.randrange(m0)) for y in ys]
            if typ in ("h5", "h7a", "h7b") and rng.random() < 0.7:
                xx = rng.randrange(m0); ms = [xx] * 5 + ms[5:]
                if typ == "h7b": ms = [xx] * 7
        else:
            ms = [rng.randrange(m0) for _ in range(rr)]
        for y, x in zip(ys, ms):
            U.append(crt([t + 5 * y, x], [5 ** K, m0]) if m0 > 1 else t + 5 * y)
            cls.append(t)
    return K, m0, tuple(u), U, cls

def fullgroup_in_class(elts, k):
    """the full groups at level k among elts: list of sorted size lists"""
    q1 = 5 ** (k - 1)
    groups = {}
    for b in elts:
        groups.setdefault(b % q1, {}).setdefault(b % (q1 * 5), 0)
        groups[b % q1][b % (q1 * 5)] += 1
    return [tuple(sorted(g.values(), reverse=True)) for g in groups.values() if len(g) == 5]

nms = 0
while time.time() - t0 < secs:
    K, m0, u, U, cls = build_host() if rng.random() < 0.65 else build()
    n = 5 ** K * m0
    m = len(U)
    nms += 1
    cnt("multisets"); cnt("multisets of %d elements" % m)
    bad = bad_all(U, n)
    sig = sums(m)
    F0 = sig == 0
    pos = {t: [j for j in range(m) if cls[j] == t] for t in range(5)}
    cs = {t: subsum(m, pos[t]) for t in range(5)}
    Np = np.zeros(1 << m, dtype=bool); E = np.zeros(1 << m, dtype=bool)
    for d in bad:
        if d > 1:
            Np |= bad[d]
            if d % 5: E |= bad[d]
    Np &= ~F0; E &= ~F0
    Pure = bad[5]
    info = (n, U, u)
    alleven = all(x % 2 == 0 for x in u)
    # (F.1)
    chk("(F.1) level i live iff all five classes met", live(U, 5, 1) == all(x > 0 for x in u), info)
    # (F.1')
    levels_with = set()
    for k in range(2, K + 1):
        if not live(U, 5, k): continue
        cnt("multisets with a live level k > i")
        fg = {t: fullgroup_in_class([U[j] for j in pos[t]], k) for t in range(5)}
        for t in range(5):
            chk("(F.1) at most one full group in a class", len(fg[t]) <= 1, info)
        for mdiv in divisors(m0):
            d = 5 ** k * mdiv
            idx = np.nonzero(bad[d])[0]
            if len(idx) == 0: continue
            cnt("multisets with a signing bad at 5^k m, k > i live")
            levels_with.add(k)
            if mdiv > 1: cnt("  of them with m > 1")
            if alleven: chk("(F.1') (alpha): none if all sizes even", False, info + (d,))
            nlarge = sum(1 for x in u if x > 4)
            if nlarge <= 1 and m % 2 == 0: chk("(F.1') (beta): none if |U| even", False, info + (d,))
            for t in range(5):
                s = cs[t][idx]
                if fg[t]:
                    cnt("hosting classes seen, sizes %s in a class of %d" % (fg[t][0], u[t]))
                    chk("(F.1') hosting: |U_t| is 5 or 7", u[t] in (5, 7), info + (d, t))
                    chk("(F.1') hosting: sizes (1^5) or (3,1^4)", fg[t][0] in ((1,1,1,1,1), (3,1,1,1,1)), info + (d, t, fg[t]))
                    chk("(F.1') hosting: sum +-5", bool(np.all(np.abs(s) == 5)), info + (d, t))
                    key = np.zeros(len(idx), dtype=np.int64)
                    for a, j in enumerate(pos[t]): key |= ((idx >> j) & 1) << a
                    for sgn in (5, -5):
                        nk = len(np.unique(key[s == sgn]))
                        chk("(F.1') hosting: at most 3 signings for a sign (1 if five)", nk <= (1 if u[t] == 5 else 3), info + (d, t, nk))
                        big("(F.1') hosting signings for one sign, class of %d" % u[t], nk)
                else:
                    if u[t] % 2 == 0:
                        chk("(F.1') even: sum 0", bool(np.all(s == 0)), info + (d, t))
                    else:
                        chk("(F.1') odd without a full group: seven equal signs", u[t] == 7 and bool(np.all(np.abs(s) == 7)), info + (d, t))
                        if u[t] == 7: cnt("classes of type seven seen")
    if K == 3 and live(U, 5, 2) and live(U, 5, 3): cnt("multisets with two live levels above i")
    chk("the referee's own: at most one level k > i carries a signing", len(levels_with) <= 1, info)
    # (F.2)
    for mdiv in divisors(m0):
        d = 5 * mdiv
        idx = np.nonzero(bad[d])[0]
        if len(idx) == 0: continue
        cnt("multisets with a signing bad at 5^i m")
        for a in range(5):
            for b in range(a + 1, 5):
                r = u[a] + u[b]
                dl = np.abs(cs[a][idx].astype(np.int16) - cs[b][idx])
                if r % 2 == 0 and r <= 12:
                    chk("(F.2) even, at most 12: equal sums", bool(np.all(dl == 0)), info + (d, a, b))
                elif r % 2 == 1 and r <= 9:
                    chk("(F.2) odd, at most 9: +-7", bool(np.all(dl == 7)), info + (d, a, b))
                    if len(dl): cnt("(F.2) odd pairs with a signing")
                elif r == 11:
                    chk("(F.2) eleven: +-7 or +-11", bool(np.all((dl == 7) | (dl == 11))), info + (d, a, b))
                    if np.any(dl == 11): cnt("(F.2) a difference +-11 seen")
    # (F.3)
    if alleven and min(u) > 0 and min(u) <= 4:
        cnt("multisets for (F.3)")
        chk("(F.3) N' = (Pure minus F_0) u E", bool(np.all(Np == ((Pure & ~F0) | E))), info)
        chk("(F.3) the number of Pure minus F_0", int((Pure & ~F0).sum()) == pure(u), info)
    # (F.4) (i)
    nlarge = sum(1 for x in u if x > 4)
    if min(u) == 0 and (alleven or (nlarge <= 1 and m % 2 == 0)):
        cnt("multisets for (F.4) (i)")
        chk("(F.4) (i) N' = E", bool(np.all(Np == E)), info)
    # (F.4) (ii)
    if min(u) > 0 and not alleven and any(x % 2 == 0 for x in u):
        us = tuple(sorted(u, reverse=True))
        v = int((Np & ~E).sum())
        bnd = Li(us) + Lh(us)
        chk("(F.4) (ii) |N' minus E| <= Li + Lh", v <= bnd, info + (v, bnd))
        big("(F.4) (ii) |N' minus E| for %s (Li + Lh = %d)" % (us, bnd), v)
        if v == bnd and bnd > 0: cnt("(F.4) (ii) Li + Lh MET for %s" % (us,))
        b2 = Li(us) + Lh2(us)
        chk("the referee's own: |N' minus E| <= Li + Lh'", v <= b2, info + (v, b2))
        if b2 > 0: big("referee's own: |N' minus E| for %s (Li = %d, Lh' = %d)" % (us, Li(us), Lh2(us)), v)
        if b2 > 0 and v == Lh2(us): cnt("referee's own: Lh' MET for %s" % (us,))
    if min(u) > 0 and all(x % 2 == 1 for x in u):
        us = tuple(sorted(u, reverse=True))
        v = int((Np & ~E).sum()); bnd = Li(us) + Lh(us)
        chk("all sizes odd (beyond the statement): |N' minus E| <= Li + Lh", v <= bnd, info + (v, bnd))

print("SUMMARY seed", seed, "seconds", int(time.time() - t0), "multisets", nms, "failures", fails)
for k in sorted(stat): print("STAT", k, stat[k])
for k in sorted(mx): print("MAX", k, mx[k])
