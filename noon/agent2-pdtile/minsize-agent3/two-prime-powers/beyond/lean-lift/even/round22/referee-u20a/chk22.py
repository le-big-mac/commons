# Referee (second look): twenty-two elements, exact counts at all divisors of moduli prime to 3; own code.
# Asserts Statement 8 (ii), (B7), Statement 13 and Statement 14 (Theorem E) of the revised text on every multiset made.
# usage: chk22.py MODE SEED SECONDS
import sys, time, random
from collections import Counter
import numpy as np
from rcount import divisors, factor, prime_and_root, all_sums, vanish, signs_of, sums_all
from chk20 import crt, comp, vp, live_levels, is_pow, resq

SIG = sums_all(22)
STAT = Counter(); FAIL = []; BEST = {}

def bad_nonzero(B, n):
    out = {}
    for d in divisors(n):
        if d == 1: continue
        P1, g1 = prime_and_root(d, 0)
        s1 = all_sums([pow(g1, b % d, P1) for b in B], P1)
        cand = np.nonzero((s1 == 0) & (SIG != 0))[0]
        if len(cand):
            P2, g2 = prime_and_root(d, 1)
            s2 = all_sums([pow(g2, b % d, P2) for b in B], P2)
            cand = cand[s2[cand] == 0]
        fac = factor(d); keep = []
        for idx in cand:
            sg = signs_of(int(idx), 22); f = {}
            for b, e in zip(B, sg): f[b % d] = f.get(b % d, 0) + e
            if vanish(f, d, fac): keep.append(int(idx))
        out[d] = set(keep)
    return out

def heavy(B, n):
    for i in range(1, vp(n, 5) + 1):
        if len({b % 5**(i - 1) for b in B}) != 1: return False
        c = Counter(b % 5**i for b in B)
        if len(c) == 5: return all(v % 2 == 0 for v in c.values())
        if len(c) > 1: return False
    return False

def struct5(B, n, i):
    """structure of level i of 5: (sorted sizes of the full groups, number of other elements)"""
    g = {}
    for b in B: g.setdefault(b % 5**(i - 1), Counter())[b % 5**i] += 1
    full = sorted([tuple(sorted(c.values(), reverse=True)) for c in g.values() if len(c) == 5], reverse=True)
    return tuple(full), 22 - sum(sum(x) for x in full)

def struct7(B, n, l):
    g = {}
    for b in B: g.setdefault(b % 7**(l - 1), Counter())[b % 7**l] += 1
    full = sorted([tuple(sorted(c.values(), reverse=True)) for c in g.values() if len(c) == 7], reverse=True)
    return tuple(full), 22 - sum(sum(x) for x in full)

def analyse(B, n, tag=""):
    fn = dict(factor(n)); bs = bad_nonzero(B, n)
    live = {p: live_levels(B, p, k) for p, k in fn.items()}
    def toplive(e): return all(j in live[p] for p, j in factor(e))
    allbad = set(); n7 = set(); p5 = set(); a = set()
    for d, s in bs.items():
        allbad |= s
        if d % 5: a |= s
        if is_pow(d, 5): p5 |= s
        if d % 7 == 0 and max(p for p, _ in factor(d)) == 7 and toplive(d): n7 |= s
    N = 2 * len(allbad); N7 = 2 * len(n7); P5 = 2 * len(p5); A = 2 * len(a)
    hv = heavy(B, n)
    def bad(*x): FAIL.append((tag,) + x + (n, list(B)))
    l7 = live.get(7, [])
    s7 = struct7(B, n, l7[0]) if l7 else None
    low5 = None
    for i in range(1, fn.get(5, 0) + 1):
        if bs.get(5**i): low5 = struct5(B, n, i); break
    if hv:
        if N > 8206: bad("N22: heavy above 8206", N)
    else:
        if N > 4614: bad("Statement 14: not heavy and N' > 4614", N)
        if N > 4484 and low5 != (((4,4,4,4,4),), 2): bad("Theorem E: above 4484 with another structure", N, low5)
    if N7 > 3432: bad("(B7): N_7 > 3432", N7)
    if N7 > 2540:
        if P5 > 0: bad("Statement 13: N_7 > 2540 and a signing at a power of 5", N7, P5)
        if N > 3864: bad("Statement 13: N_7 > 2540 and N' > 3864", N7, N)
    if N7 > 2772 and s7 not in ((((16,1,1,1,1,1,1),), 0), (((13,4,1,1,1,1,1),), 0)): bad("Statement 13: N_7 > 2772 with another structure of 7", N7, s7)
    if N7 > 2796:
        ok = False
        for i in range(1, fn.get(5, 0) + 1):
            if len({b % 5**(i - 1) for b in B}) == 1:
                c = tuple(sorted(Counter(b % 5**i for b in B).values(), reverse=True))
                if c in ((18,1,1,1,1), (13,6,1,1,1)): ok = True
        if not ok: bad("Statement 8 (ii): N_7 > 2796 with another structure of 5", N7)
    STAT["multisets"] += 1; STAT["heavy"] += hv
    STAT["not heavy with N' > 3864"] += (not hv and N > 3864)
    STAT["N_7 > 2540"] += (N7 > 2540)
    STAT["N_7 > 1864 with a signing at a power of 5"] += (N7 > 1864 and P5 > 0)
    for nm, val in (("largest N' (not heavy)", 0 if hv else N), ("largest N' (heavy)", N if hv else 0), ("largest N_7", N7),
                    ("largest N_7 with a signing at a power of 5", N7 if P5 else 0),
                    ("largest N' (not heavy) with P5 = 0", N if (not hv and P5 == 0) else 0),
                    ("largest N_7 + P5 (not heavy)", 0 if hv else (N7 + P5 if P5 and N7 else 0))):
        if val > STAT[nm]: STAT[nm] = val; BEST[nm] = (n, list(B), N, N7, P5, A, low5, s7)
    return N, N7, P5, A, hv

C12 = (1925, [0, 0, 461, 461, 845, 845, 1690, 1690, 1710, 1710, 1730, 1730, 1750, 1750, 1845, 1845, 1865, 1865, 1885, 1885, 1905, 1905])
TOP7 = [(13,4,1,1,1,1,1), (16,1,1,1,1,1,1), (11,6,1,1,1,1,1), (11,4,3,1,1,1,1), (14,3,1,1,1,1,1), (9,8,1,1,1,1,1), (9,5,4,1,1,1,1),
        (12,5,1,1,1,1,1), (10,7,1,1,1,1,1), (7,7,4,1,1,1,1), (9,6,3,1,1,1,1), (11,6,1,1,1,1,1), (11,4,3,1,1,1,1), (14,3,1,1,1,1,1)]

def gen_seven(rnd):
    """a full group with single elements at 7 from the top of Tool B's list; modulo 5^K (K = 2 or 3) placed so that every
    subclass with a single element has many signings bad at 5^k: the single elements and the subclasses of odd size in one
    class modulo 5^k, a subclass of even size with four elements in the four other classes; then digits above k at random or
    structured, and up to three residues moved"""
    K = rnd.choice([2, 2, 3]); n = 7 * 5**K; k = rnd.randint(1, K)
    sizes = list(rnd.choice(TOP7)); r7 = []; cls = list(range(7)); rnd.shuffle(cls)
    lowd = [rnd.randrange(5) for _ in range(k - 1)]          # digits below k: common
    c0 = rnd.randrange(5); oth = [x for x in range(5) if x != c0]
    dk = []                                                 # digit k of every element
    for t, s in enumerate(sizes):
        r7 += [cls[t]] * s
        if s == 1 or s % 2 == 1: dk += [c0] * s
        else:
            part = oth[:] + [rnd.choice([c0, rnd.randrange(5)])] * (s - 4) if rnd.random() < 0.85 else [c0] * s
            dk += part[:s]
    res5 = []
    mode = rnd.choice(["zero", "rand", "even", "cyc"])
    for i in range(22):
        x = sum(dg * 5**j for j, dg in enumerate(lowd)) + dk[i] * 5**(k - 1)
        for j in range(k, K):
            if mode == "zero": dg = 0
            elif mode == "rand": dg = rnd.randrange(5)
            elif mode == "even": dg = (i // 2) % 5
            else: dg = i % 5
            x += dg * 5**j
        res5.append(x)
    for _ in range(rnd.choice([0, 0, 0, 1, 1, 2, 3])):
        i = rnd.randrange(22)
        if rnd.random() < 0.7:
            j = rnd.randrange(K); d0 = (res5[i] // 5**j) % 5; res5[i] += (rnd.randrange(5) - d0) * 5**j
        else: r7[i] = rnd.randrange(7)
    return n, [crt([res5[i], r7[i]], [5**K, 7]) for i in range(22)]

L5 = [((4,4,4,4,4), 2), ((6,4,4,4,2), 2), ((6,6,4,2,2), 2), ((8,4,4,2,2), 2), ((8,6,2,2,2), 2), ((10,4,2,2,2), 2), ((12,2,2,2,2), 2),
      ((4,4,4,4,2), 4), ((6,4,4,2,2), 4), ((4,4,4,2,2), 6), ((4,4,2,2,2), 8), ((10,2,2,2,2), 4), ((4,2,2,2,2), 10), ((2,2,2,2,2), 12)]
def gen_five(rnd):
    """one full group of even sizes at level 2 of 5 with further elements (in pairs, in another class modulo 5 or in the
    group's classes modulo 25 at a third digit), eleven pairs of equal elements or not; at 7 and 11 class sizes in pairs or random"""
    n = rnd.choice([1925, 1925, 175, 875, 275, 9625])
    K = vp(n, 5); sizes, R = rnd.choice(L5 + L5[:4])
    a = rnd.randrange(5); r5 = []
    dig = list(range(5)); rnd.shuffle(dig)
    for t, s in enumerate(sizes): r5 += [a + 5 * dig[t]] * s
    o = rnd.choice([x for x in range(5) if x != a])
    rest = []
    for u in range(R // 2):
        v = o + 5 * rnd.randrange(5) if rnd.random() < 0.8 else rnd.randrange(25)
        rest += [v, v]
    r5 += rest
    if K == 3: r5 = [x + 25 * rnd.choice([0, 0, rnd.randrange(5)]) for x in r5]
    mods = [5**K]; res = [r5]
    pairs = rnd.random() < 0.7
    for q in (7, 11):
        if n % q == 0:
            if pairs:
                cl = []
                szs = rnd.choice([(4,4,4,4,2,2,2), (4,4,4,2,2,2,2,0), (6,4,4,2,2,2,2), (2,2,2,2,2,2,2,2,2,2,2), (8,2,2,2,2,2,2,2), (4,4,2,2,2,2,2,2,2)]) if q == 7 else rnd.choice([(2,) * 11, (4,2,2,2,2,2,2,2,2,2), (22,), (12, 10)])
                rs = rnd.sample(range(q), min(q, len(szs)))
                for t, s in enumerate(szs[:len(rs)]): cl += [rs[t]] * (s // 2)
                while len(cl) < 11: cl.append(rnd.randrange(q))
                rnd.shuffle(cl); r = [0] * 22
                order = list(range(0, 22, 2)); rnd.shuffle(order) if rnd.random() < 0.5 else None
                for t, i in enumerate(order): r[i] = r[i + 1] = cl[t]
                res.append(r)
            else: res.append(resq(rnd, q, [list(range(0, 11)), list(range(11, 22))], 22))
            mods.append(q)
    for _ in range(rnd.choice([0, 0, 1, 2])):
        t = rnd.randrange(len(mods)); i = rnd.randrange(22); res[t][i] = rnd.randrange(mods[t])
    return n, [crt([res[t][i] for t in range(len(mods))], mods) for i in range(22)]

def gen_mix(rnd):
    """a structure of 7 from the top of the list beside a structure of 5 with many signings, assigned at random or aligned"""
    n = rnd.choice([175, 875, 175]); K = vp(n, 5)
    sizes = list(rnd.choice(TOP7 + [(4,4,4,4,2,2,2), (8,4,2,2,2,2,2), (6,6,2,2,2,2,2), (10,2,2,2,2,2,2)])); r7 = []
    for t, s in enumerate(sizes): r7 += [t] * s
    s5 = rnd.choice([[(13,1,1,1,1), (1,1,1,1,1)], [(4,4,4,4,4)], [(6,4,4,4,2)], [(11,1,1,1,1), (1,1,1,1,1)], [(10,4,2,2,2)], [(9,1,1,1,1), (3,1,1,1,1)],
                     [(11,3,1,1,1), (1,1,1,1,1)], [(7,7,1,1,1), (1,1,1,1,1)], [(12,2,2,2,2)], [(6,2,2,2,2), (2,2,2,2,2)], [(8,2,2,2,2)], [(16,3,1,1,1)], [(14,2,2,2,2)]])
    r5 = []; lev = rnd.randint(1, K) if len(s5) == 1 else 2 if K >= 2 else None
    if lev is None: return gen_seven(rnd)
    firsts = rnd.sample(range(5), len(s5))
    for gi, g in enumerate(s5):
        for t, s in enumerate(g):
            r5 += [(firsts[gi] if lev == 2 else t) + (5 * t if lev == 2 else 0)] * s
    while len(r5) < 22: r5.append((rnd.choice([x for x in range(5) if x not in firsts]) if lev == 2 else rnd.randrange(5)) + 5 * rnd.randrange(5))
    r5 = [x % 5**K for x in r5[:22]]
    if rnd.random() < 0.6: rnd.shuffle(r5)
    return n, [crt([r5[i], r7[i]], [5**K, 7]) for i in range(22)]

def report(mode, seed):
    print("mode", mode, "seed", seed, ":", "NO FAILURE" if not FAIL else "FAILURES")
    for f in FAIL[:20]: print("  FAIL:", f)
    for k in sorted(STAT): print("  %s: %s" % (k, STAT[k]))
    for k in sorted(BEST): print("  at", k, ":", BEST[k])

if __name__ == "__main__":
    mode = sys.argv[1]; seed = int(sys.argv[2]); secs = float(sys.argv[3]); rnd = random.Random(seed); t0 = time.time()
    if mode == "named":
        print("N22 C12:", analyse(C12[1], C12[0], "C12"))
        for nm, n, B in [("(16,1^6) at 7, (13,6,1,1,1) at 5", 35, [0]*13 + [4, 7, 9, 19, 21, 24, 28, 29, 34]),
                         ("(13,4,1^5) at 7, (18,1,1,1,1) at 5", 35, [0]*13 + [1, 5, 8, 10, 20, 22, 25, 29, 30]),
                         ("author's 4064", 875, [0, 0, 10, 10, 50, 50, 100, 100, 145, 145, 251, 251, 255, 255, 380, 380, 515, 515, 525, 525, 575, 575])]:
            print(nm, analyse(B, n, nm))
    elif mode == "climb":
        while time.time() - t0 < secs:
            n, B = C12[0], list(C12[1])
            if rnd.random() < 0.5: n, B = gen_five(rnd)
            comps = [p**k for p, k in factor(n)]
            cur = analyse(B, n, mode); cur = -1 if cur[4] else cur[0]
            for step in range(40):
                if time.time() - t0 > secs: break
                Bn = list(B)
                for _ in range(rnd.choice([1, 1, 2])):
                    i = rnd.randrange(22); q = rnd.choice(comps)
                    r = Bn[rnd.randrange(22)] % q if rnd.random() < 0.6 else rnd.randrange(q)
                    Bn[i] = crt([r if c == q else Bn[i] % c for c in comps], comps)
                e = analyse(Bn, n, mode)
                if e[4]: continue
                if e[0] >= cur: B, cur = Bn, e[0]
    else:
        gen = {"seven": gen_seven, "five": gen_five, "mix": gen_mix}[mode]
        while time.time() - t0 < secs:
            n, B = gen(rnd); analyse(B, n, mode)
    report(mode, seed)
