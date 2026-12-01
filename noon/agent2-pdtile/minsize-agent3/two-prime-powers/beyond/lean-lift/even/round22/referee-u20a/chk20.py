# Referee's test of Statements 2, 3, 4 (twenty elements) by exact counts; own code.
# usage: chk20.py MODE SEED SECONDS
import sys, time, random, itertools
from collections import Counter
import numpy as np
from rcount import bad_sets, divisors, factor, sums_all, signs_of

H20 = [(4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2)]
N20H = {(4,4,4,4,4): 2178, (6,4,4,4,2): 2048, (6,6,4,2,2): 1928, (8,4,4,2,2): 1920, (8,6,2,2,2): 1808}
HEAVY7 = H20 + [(10,4,2,2,2), (12,2,2,2,2)]

def vp(n, p):
    i = 0
    while n % p == 0: n //= p; i += 1
    return i

def live_levels(A, p, kmax):
    out = []
    for j in range(1, kmax + 1):
        g = {}
        for a in A: g.setdefault(a % p**(j - 1), set()).add(a % p**j)
        if any(len(s) == p for s in g.values()): out.append(j)
    return out

def one_full_group_5(A, k5):
    for i in range(1, k5 + 1):
        if len({a % 5**(i - 1) for a in A}) != 1: return None
        c = Counter(a % 5**i for a in A)
        if len(c) == 5: return i, tuple(sorted(c.values(), reverse=True))
        if len(c) > 1: return None
    return None

def is_pow(d, p):
    while d % p == 0: d //= p
    return d == 1

STAT = Counter(); KINDS = Counter(); FAIL = []; BEST = {}

def analyse(A, n, tag=""):
    m = len(A); assert m == 20
    fn = dict(factor(n)); divs = divisors(n)
    bs = bad_sets(A, n, divs); sig = sums_all(m)
    live = {p: live_levels(A, p, k) for p, k in fn.items()}
    def toplive(e): return all(j in live[p] for p, j in factor(e))
    l1 = live.get(7, [None])[0] if live.get(7) else None
    a11 = live[11][0] if live.get(11) else None
    c13 = live[13][0] if live.get(13) else None
    for p in (11, 13, 17, 19):
        if p in live and len(live[p]) > 1: FAIL.append(("two live levels of", p, n, A))
    D = {}
    for d in divs:
        if d == 1: continue
        for idx in bs[d]:
            if sig[idx] != 0: D.setdefault(int(idx), []).append(d)
    hg = one_full_group_5(A, fn.get(5, 0))
    nprime = 2 * len(D); exc = 0; nq = Counter(); kinds = Counter(); pow7 = 0
    def bad(*x): FAIL.append((tag,) + x + (n, list(A)))
    for idx, Dl in D.items():
        s = abs(int(sig[idx])); Ds = set(Dl)
        M = [d for d in Dl if not any(e != d and d % e == 0 for e in Dl)]
        for d in M:
            if not toplive(d): bad("minimal divisor without live top levels", idx, d)
        D15 = [d for d in Dl if d % 5]
        g = None
        if any(is_pow(d, 7) for d in Dl): pow7 += 2
        # Statement 2
        if D15:
            g = min(D15)
            if any(d % g for d in D15): bad("S2(L): no least divisor prime to 15", idx, Dl)
            for e in D15:
                if not toplive(e): continue
                q = max(p for p, _ in factor(e))
                ok = False
                if q == 7: ok = (e == 7**l1 and s == 14)
                elif q == 11: ok = (l1 is not None and e == 11**a11 * 7**l1 and s in (4, 18))
                elif q == 13: ok = (l1 is not None and (e == 13**c13 * 7**l1 or (a11 is not None and e == 13**c13 * 7**l1 * 11**a11)) and s in (6, 20))
                if not ok: bad("S2(P): form or sum", idx, e, s, Dl)
                if e % 13 == 0 and e % 11 == 0: bad("E1 (referee): 13^c 7^l 11^a with its top levels live occurs", idx, e, Dl)
                if e == g: kinds[q] += 2
        # Statement 3 (I)
        p5 = [d for d in Dl if is_pow(d, 5)]
        if p5:
            k = min(p5)
            if s not in (10, 20): bad("S3(I): sum", idx, s, Dl)
            if s == 20 and D15:
                if not (sorted(M) == sorted([k, g]) and g % 13 == 0): bad("S3(I): exception form", idx, M, Dl)
            else:
                if M != [k]: bad("S3(I): M is not the least power of 5", idx, M, s, Dl)
        # Statement 3 (II)
        if len(M) >= 2:
            exc += 2
            if not any(max(p for p, _ in factor(d)) >= 11 for d in M): bad("S3(II): two minimal divisors, none with a prime >= 11", idx, M)
            KINDS[(tuple(sorted(M)), s, "pow5" if p5 else "")] += 1
            if len(M) >= 3: bad("NOTE three minimal divisors (no statement violated)", idx, M)
        for e in Dl:
            if toplive(e):
                q = max(p for p, _ in factor(e))
                nq[(q, idx)] = 1
        # Statement 3 (III)
        if hg and hg[1] in H20:
            i = hg[0]
            if not set(M) <= {5**i, g}: bad("S3(III): M not in {5^i, g}", idx, M, hg)
            if len(M) >= 2 and not (hg[1] == (4,4,4,4,4) and s == 20): bad("S3(III): Exc under H20", idx, M, hg)
        # referee's E3: the forms of the minimal divisors; E1: the least divisor of the kind 13 has no 11
        for d in M:
            ps = [p for p, _ in factor(d)]; k5 = vp(d, 5); rest = d // 5**k5
            okform = (rest == 1) or (l1 and rest == 7**l1) or (a11 and rest == 11**a11 and k5 >= 1) \
                or (a11 and l1 and d == 11**a11 * 7**l1) or (c13 and rest == 13**c13 and k5 >= 1) \
                or (c13 and l1 and d == 13**c13 * 7**l1) or (17 in ps and len(ps) == 2 and k5 >= 1)
            if not okform: bad("E3 (referee): a minimal divisor of another form", idx, d, M)
        if g is not None and g % 13 == 0 and g % 11 == 0: bad("E1 (referee): least divisor of kind 13 with 11", idx, g)
        if len(M) >= 2:
            okk = (g is not None and g in M and max(p for p, _ in factor(g)) in (11, 13) and len(M) == 2)
            if not okk:
                if len(live.get(5, [])) <= 1: bad("E4 (referee): Exc signing not of kind 11/13 with at most one live level of 5", idx, M)
                else: FAIL.append(("NOTE new kind of Exc (two live levels of 5)", idx, M, n, list(A)))
        # (N) of Statement 11 (d): at least four classes modulo 5^k, other than the class of the single elements of the
        # full group of q, have a sum of signs other than 0 (second look)
        for e in Dl:
            k5n = vp(e, 5)
            if k5n >= 1 and toplive(e):
                restn = e // 5**k5n
                for q, lv in ((11, a11), (13, c13), (17, live[17][0] if live.get(17) else None)):
                    if lv and restn == q**lv:
                        gq = {}
                        for b in A: gq.setdefault(b % q**(lv - 1), {}).setdefault(b % q**lv, []).append(b)
                        fulls = [c for c in gq.values() if len(c) == q]
                        singles = [v[0] for c in fulls for v in c.values() if len(v) == 1]
                        cls = {b % 5**k5n for b in singles}
                        sgn = signs_of(idx, 20); csum = Counter()
                        for b, sv in zip(A, sgn): csum[b % 5**k5n] += sv
                        nz = sum(1 for K, v in csum.items() if v != 0 and K not in cls)
                        if len(fulls) != 1 or len(cls) != 1 or nz < 4: bad("(N) (referee): fewer than four classes with a nonzero sum", idx, e, len(fulls), len(cls), nz)
                        STAT["(N) asserted, signings and divisors q^l 5^k (half count)"] += 1
                        STAT["(N): least number of classes with a nonzero sum met"] = min(STAT.get("(N): least number of classes with a nonzero sum met", 99), nz)
        # referee's E5: sums at 11^a 5^k and at 13^c 5^k (k >= 1, top levels live)
        for e in Dl:
            k5 = vp(e, 5)
            if k5 >= 1 and toplive(e):
                rest = e // 5**k5
                if a11 and rest == 11**a11 and s not in (4, 6, 16): bad("E5 (referee): sum at 11^a 5^k", idx, e, s)
                if c13 and rest == 13**c13 and s not in (8, 18): bad("E5 (referee): sum at 13^c 5^k", idx, e, s)
                if rest % 17 == 0 and s != 12: bad("E5 (referee): sum at 17^c 5^k", idx, e, s)
                STAT["signings bad at q^.*5^k with top levels live, q >= 11 (half count)"] += (rest > 1 and max(p for p, _ in factor(rest)) >= 11)
                STAT["signings bad at 7^l*5^k, k >= 1, with top levels live (half count)"] += (l1 is not None and rest == 7**l1)
        # referee's E6: never bad at 7^l 5^k and at q^. 5^k' (q = 11, 13) with k != k' (top levels live)
        K7 = {vp(e, 5) for e in Dl if vp(e, 5) >= 1 and toplive(e) and l1 and e // 5**vp(e, 5) == 7**l1}
        Kq = {vp(e, 5) for e in Dl if vp(e, 5) >= 1 and toplive(e) and ((a11 and e // 5**vp(e, 5) == 11**a11) or (c13 and e // 5**vp(e, 5) == 13**c13))}
        if any(k != k2 for k in K7 for k2 in Kq): bad("E6 (referee): bad at 7^l 5^k and q 5^k' with k != k'", idx, Dl)
        # referee's Lemma Y2: bad at 5^k t and 5^k' t (k < k') implies bad at t
        for e in Dl:
            k5 = vp(e, 5)
            if k5 >= 1:
                t = e // 5**k5
                if t > 1 and t not in Ds and any(vp(e2, 5) not in (0, k5) and e2 // 5**vp(e2, 5) == t for e2 in Dl): bad("Lemma Y2 fails", idx, e, Dl)
        # referee's Lemma Y: bad at p^i t and q^j t (p != q) implies bad at t
        byt = {}
        for e in Dl:
            for p, i in factor(e): byt.setdefault(e // p**i, set()).add(p)
        for t, ps in byt.items():
            if len(ps) >= 2 and t not in Ds: bad("Lemma Y fails", idx, t, ps, Dl)
    NQ = Counter(q for q, _ in nq)
    for q, lim in ((11, 92), (13, 26), (17, 2), (19, 0)):
        if 2 * NQ[q] > lim: bad("C20: N_q above its number", q, 2 * NQ[q])
        STAT["largest N_%d" % q] = max(STAT["largest N_%d" % q], 2 * NQ[q])
    if exc > 120: bad("S3(II): Exc > 120", exc)
    if len(live.get(5, [])) <= 1 and exc > 26: bad("E4 (referee): Exc > 26 with at most one live level of 5", exc)
    if kinds[11] > 20 or kinds[13] > 6: bad("E20(ii): kinds", dict(kinds))
    if (kinds[11] or kinds[13]) and pow7: bad("E20(ii): kind 11/13 beside a power of 7", dict(kinds), pow7)
    # Statement 4
    if nprime > 2178: bad("N20: N' > 2178", nprime)
    if hg and hg[1] == (4,4,4,4,4):
        if nprime + exc > 2178 or exc not in (0, 2) or (exc == 2 and nprime > 2074): bad("S4(1)", nprime, exc)
        allbad15 = any(d % 5 for d in D.get(0, []))
        if (exc == 2) != allbad15: bad("S3(III): 'exactly if'", exc, allbad15)
        key = "(4,4,4,4,4) Exc=%d" % exc
    elif hg and hg[1] in H20:
        if exc != 0 or nprime > N20H[hg[1]]: bad("S4(2)", hg, nprime, exc)
        key = str(hg[1])
    else:
        if nprime + exc > 2026: bad("S4(3)", nprime, exc)
        if hg and hg[1] == (10,4,2,2,2) and nprime > 1904: bad("N20(b) 1904", nprime)
        if hg and hg[1] == (12,2,2,2,2) and nprime > 1842: bad("N20(b) 1842", nprime)
        if not (hg and hg[1] in HEAVY7) and nprime > 1906: bad("R1 1906", nprime)
        key = str(hg[1]) if hg and hg[1] in HEAVY7 else "other"
    STAT["multisets"] += 1
    STAT["signings of N' (half count)"] += len(D)
    for q in (7, 11, 13): STAT["kind %d (half count)" % q] += kinds[q] // 2
    STAT["bad at a power of 5 (half count)"] += sum(1 for Dl in D.values() if any(is_pow(d, 5) for d in Dl))
    STAT["multisets with Exc not empty"] += (exc > 0)
    STAT["multisets with two live levels of 5"] += (len(live.get(5, [])) >= 2)
    STAT["two live levels of 5 and a kind 11 or 13"] += (len(live.get(5, [])) >= 2 and (kinds[11] + kinds[13] > 0))
    two = sum(1 for Dl in D.values() if any(d % 5 == 0 and not is_pow(d, 5) and vp(d, 5) in live.get(5, []) and toplive(d) and vp(d, 5) < fn.get(5, 0) and len(live.get(5, [])) >= 2 for d in Dl))
    STAT["signings bad at some 5^k*m, m>1, top levels live, in a multiset with two live levels of 5 (half count)"] += two
    for nm, val in (("largest N' + Exc, " + key, nprime + exc), ("largest N', " + key, nprime), ("largest Exc", exc)):
        if val > STAT[nm]: STAT[nm] = val; BEST[nm] = (n, list(A))
    return nprime, exc, dict(kinds)

def crt(res, mods):
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(res, mods):
        N = n // q
        x += r * N * pow(N, -1, q)
    return x % n

# ---------- families
def comp(rnd, s, k, lo=1):
    while True:
        cuts = sorted(rnd.sample(range(1, s), k - 1)) if s > k - 1 else None
        if cuts is None: return None
        parts = [b - a for a, b in zip([0] + cuts, cuts + [s])]
        if min(parts) >= lo: return parts

L1 = [(12,2,2,2,2), (10,4,2,2,2), (8,6,2,2,2), (8,4,4,2,2), (6,6,4,2,2), (6,4,4,4,2), (4,4,4,4,4), (10,3,3,2,2), (7,7,2,2,2),
      (9,4,3,2,2), (11,3,2,2,2), (6,5,4,3,2), (7,6,3,2,2), (5,5,4,4,2), (10,6,2,2), (14,2,2,2), (10,10), (12,8), (20,), (7,7,3,3), (5,5,5,5), (9,5,2,2,2), (7,4,3,3,3), (7,7,6), (13,7)]

def res5(rnd, k5):
    """residues modulo 5^k5 for twenty elements, with live levels 1 and 2 where possible"""
    sizes = list(rnd.choice(L1)) if rnd.random() < 0.8 else comp(rnd, 20, 5, 2)
    r1s = rnd.sample(range(5), len(sizes)); out = []
    for s, r1 in zip(sizes, r1s):
        if s >= 5 and rnd.random() < 0.85:
            parts = comp(rnd, s, 5, 1)
            if rnd.random() < 0.6 and s % 2 == 0 and s >= 10:
                parts = [2 * x for x in comp(rnd, s // 2, 5, 1)]
        else:
            t = rnd.randint(1, min(4, s))
            parts = comp(rnd, s, t, 1) if t > 1 else [s]
        r2s = rnd.sample(range(5), len(parts))
        for ps, r2 in zip(parts, r2s):
            if k5 == 3:
                if ps >= 5 and rnd.random() < 0.6: sub = comp(rnd, ps, 5, 1)
                else: sub = [ps]
                r3s = rnd.sample(range(5), len(sub))
                for ss, r3 in zip(sub, r3s): out += [r1 + 5 * r2 + 25 * r3] * ss
            else:
                out += [r1 + 5 * r2] * ps
    return out, sizes

def resq(rnd, q, blocks, m=20):
    """residues modulo a prime q >= 7; blocks: a partition of range(m) (lists) that the pattern may follow"""
    mode = rnd.choice(["cyc", "cyc2", "few", "bigsingle", "random", "blockconst", "cycall"])
    r = [0] * m
    if mode == "cyc":
        for b in blocks:
            o = rnd.randrange(q); st = rnd.randrange(1, q)
            for j, i in enumerate(b): r[i] = (o + st * j) % q
    elif mode == "cyc2":
        bl = blocks[:]; rnd.shuffle(bl)
        for u in range(0, len(bl), 2):
            b = sum(bl[u:u + 2], [])
            o = rnd.randrange(q)
            for j, i in enumerate(b): r[i] = (o + j) % q
    elif mode == "cycall":
        idx = list(range(m)); rnd.shuffle(idx); o = rnd.randrange(q)
        for j, i in enumerate(idx): r[i] = (o + j) % q
    elif mode == "few":
        vals = rnd.sample(range(q), rnd.randint(1, 3))
        r = [rnd.choice(vals) for _ in range(m)]
    elif mode == "bigsingle":
        idx = list(range(m)); rnd.shuffle(idx)
        s0 = rnd.choice([m - q + 1, m - q + 1, 6, 7, 8, 3, m - q - 1 if m - q - 1 > 0 else 6])
        s0 = max(1, min(m, s0)); o = rnd.randrange(q)
        for i in idx[:s0]: r[i] = o
        for j, i in enumerate(idx[s0:]): r[i] = (o + 1 + j) % q if j < q - 1 else rnd.randrange(q)
    elif mode == "blockconst":
        for b in blocks:
            o = rnd.randrange(q)
            for i in b: r[i] = o
    else:
        r = [rnd.randrange(q) for _ in range(m)]
    return r

def gen_two5(rnd):
    n = rnd.choice([2275, 2275, 1925, 25025, 25025, 11375])
    k5 = vp(n, 5)
    r5, sizes = res5(rnd, k5)
    # blocks: classes modulo 5, or modulo 25
    byc = {}
    key = 5 if rnd.random() < 0.6 else 25
    for i, x in enumerate(r5): byc.setdefault(x % key, []).append(i)
    blocks = list(byc.values())
    mods = [5**k5]; res = [r5]
    for q in (7, 11, 13):
        if n % q == 0:
            mods.append(q); res.append(resq(rnd, q, blocks))
    A = [crt([res[t][i] for t in range(len(mods))], mods) for i in range(20)]
    return n, A

def gen_two5p(rnd):
    """planned: a signing bad at 5^L*q and not at 5^L or q ("column minus row": q-1 elements + in one class of 5 at
    level L, on the q-1 residues other than z0; four elements - in the four other classes, on z0), the other elements
    in cancelling pairs; two live levels of 5 where the plan allows; the other primes structured or random"""
    n = rnd.choice([1925, 2275, 25025, 25025, 175, 275, 325, 1925, 2275])
    Q = [q for q in (7, 11, 13) if n % q == 0]
    q = rnd.choice(Q); L = rnd.choice([1, 1, 2])
    d1 = [0] * 20; d2 = [0] * 20; rq = {p: [0] * 20 for p in Q}
    x0 = rnd.randrange(5); z0 = rnd.randrange(q); xs = [x for x in range(5) if x != x0]; zs = [z for z in range(q) if z != z0]
    col = list(range(q - 1)); row = list(range(q - 1, q + 3)); rest = list(range(q + 3, 20))
    if L == 1:
        for j, i in enumerate(col): d1[i] = x0; rq[q][i] = zs[j]; d2[i] = j % 5 if rnd.random() < 0.9 else rnd.randrange(5)
        for j, i in enumerate(row): d1[i] = xs[j]; rq[q][i] = z0; d2[i] = rnd.randrange(5)
        for u in range(0, len(rest) - 1, 2):
            a, b = rest[u], rest[u + 1]
            d1[a] = d1[b] = rnd.randrange(5); rq[q][a] = rq[q][b] = rnd.randrange(q)
            d2[a] = rnd.randrange(5); d2[b] = d2[a] if rnd.random() < 0.6 else rnd.randrange(5)
    else:
        c = rnd.randrange(5); oth = [x for x in range(5) if x != c]
        for j, i in enumerate(col): d1[i] = c; d2[i] = x0; rq[q][i] = zs[j]
        for j, i in enumerate(row): d1[i] = c; d2[i] = xs[j]; rq[q][i] = z0
        for u in range(0, len(rest) - 1, 2):
            a, b = rest[u], rest[u + 1]
            d1[a] = d1[b] = oth[(u // 2) % 4] if rnd.random() < 0.85 else rnd.randrange(5)
            d2[a] = d2[b] = rnd.randrange(5); rq[q][a] = rq[q][b] = rnd.randrange(q)
    blocks = [col, row, rest] if rnd.random() < 0.5 else [col + row, rest]
    for p in Q:
        if p != q:
            rq[p] = resq(rnd, p, blocks)
            if rnd.random() < 0.3: rq[p] = [rq[p][0]] * 20
    for _ in range(rnd.choice([0, 0, 0, 1, 2])):
        i = rnd.randrange(20); t = rnd.randrange(3)
        if t == 0: d1[i] = rnd.randrange(5)
        elif t == 1: d2[i] = rnd.randrange(5)
        else: rq[q][i] = rnd.randrange(q)
    mods = [25] + Q; res = [[a + 5 * b for a, b in zip(d1, d2)]] + [rq[p] for p in Q]
    A = [crt([res[t][i] for t in range(len(mods))], mods) for i in range(20)]
    return n, A

BASE1001 = [
    [0, 0, 924, 847, 133, 420, 707, 994, 280, 567, 854, 140, 427, 714, 715, 429, 143, 858, 572, 286],
    [x % 1001 for x in [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289, 3430, 3430]],
    [x % 1001 for x in [1189, 143, 2694, 2204, 2939, 715, 3861, 1679, 3432, 4794, 4689, 4584, 3674, 2904, 3184, 4004, 2574, 4444, 3674, 4164]],
    [x % 1001 for x in [3500, 1330, 2573, 2205, 3145, 3860, 2485, 3145, 4165, 2310, 3920, 2065, 285, 2001, 3325, 142, 2275, 1429, 4725, 3290]],
]
AX5 = [x % 5 for x in [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289, 3430, 3430]]
def gen_lift(rnd):
    """a multiset on Z_1001 with many signings of the kinds 11 and 13 (R16a's of Remark E20', A_X with two more elements,
    the author's two with |Exc| = 8), a few residues changed, with residues modulo 5 or 25 beside it: a list of H20 or another
    list, two live levels of 5, or A_X's own residues modulo 5 moved to level 2 with a first digit"""
    b = list(rnd.choice(BASE1001)); wb = BASE1001.index(b) if b in BASE1001 else 0
    for _ in range(rnd.choice([0, 0, 0, 1, 2])):
        i = rnd.randrange(20); q = rnd.choice([7, 11, 13])
        b[i] = crt([rnd.randrange(q) if c == q else b[i] % c for c in (7, 11, 13)], [7, 11, 13])
    u = rnd.random()
    if u < 0.35:
        sizes = list(rnd.choice(H20 + [(10,4,2,2,2), (12,2,2,2,2), (16,1,1,1,1), (14,3,1,1,1), (14,2,2,1,1)])); r5 = []
        for c, sz in enumerate(sizes): r5 += [c] * sz
        rnd.shuffle(r5); n = 5005; mods = [5, 1001]
    elif u < 0.7:
        r5, _ = res5(rnd, 2); rnd.shuffle(r5); n = 25025; mods = [25, 1001]
    else:
        d1 = rnd.choice([[0] * 20, [rnd.randrange(2) for _ in range(20)], [x % 5 for x in range(20)], [rnd.randrange(5) for _ in range(20)]])
        r5 = [a + 5 * c for a, c in zip(d1, AX5)]; n = 25025; mods = [25, 1001]
        if rnd.random() < 0.5: r5 = [c + 5 * a for a, c in zip(d1, AX5)]
    return n, [crt([r5[i], b[i]], mods) for i in range(20)]

def gen_17(rnd):
    """the one structure of 17: (4,1^16), the class of four with one single element a full group (1^5) at 5, the sixteen
    single elements congruent modulo 5 (a signing of sum 12 bad at 85); the other primes structured or constant; a few residues changed"""
    n = rnd.choice([595, 1105, 935, 7735, 12155, 85])
    idx = list(range(20)); rnd.shuffle(idx); T = idx[:4]; S = idx[4:]
    r17 = [0] * 20; r5 = [0] * 20
    for j, i in enumerate(S): r17[i] = 1 + j
    c = rnd.randrange(5); oth = [x for x in range(5) if x != c]
    for i in S: r5[i] = c
    for j, i in enumerate(T): r5[i] = oth[j]
    mods = [5, 17]; res = [r5, r17]
    for q in (7, 11, 13):
        if n % q == 0:
            mods.append(q); res.append(resq(rnd, q, [T, S]) if rnd.random() < 0.7 else [rnd.randrange(q)] * 20)
    for _ in range(rnd.choice([0, 0, 1, 2])):
        t = rnd.randrange(len(mods)); i = rnd.randrange(20); res[t][i] = rnd.randrange(mods[t])
    return n, [crt([res[t][i] for t in range(len(mods))], mods) for i in range(20)]

def gen_blocks(rnd):
    n = rnd.choice([5005, 5005, 455, 385, 1001, 715, 85085 // 11, 35035, 7007])
    mods = [p**k for p, k in factor(n)]
    blocks = [list(range(i, min(20, i + s))) for i, s in zip(range(0, 20, 4), [4] * 5)]
    if rnd.random() < 0.5:
        idx = list(range(20)); rnd.shuffle(idx); c = comp(rnd, 20, rnd.randint(2, 6), 1); blocks = []; u = 0
        for s in c: blocks.append(idx[u:u + s]); u += s
    res = []
    for q in mods:
        p = factor(q)[0][0]
        if p == 5:
            sizes = list(rnd.choice(L1)); r1s = rnd.sample(range(5), len(sizes)); r = []
            for s, r1 in zip(sizes, r1s): r += [r1] * s
            rnd.shuffle(r) if rnd.random() < 0.5 else None
            res.append(r)
        elif q == p: res.append(resq(rnd, p, blocks))
        else:
            r1 = resq(rnd, p, blocks); r2 = resq(rnd, p, blocks)
            res.append([x + p * y for x, y in zip(r1, r2)])
    A = [crt([res[t][i] for t in range(len(mods))], mods) for i in range(20)]
    return n, A

def gen_h20(rnd):
    """a list of H20 (or another heavy list) at level 1 or 2 of 5; at 13 a group (8,1^12), (6,1^12)+2 or (1^13)+7 whose
    single elements are congruent modulo 7; at 11 the same kind or a random pattern"""
    n = rnd.choice([455, 455, 5005, 5005, 2275, 25025])
    k5 = vp(n, 5)
    sizes = list(rnd.choice(H20 + H20 + [(10,4,2,2,2), (12,2,2,2,2)]))
    lev = rnd.randint(1, k5)
    r5 = []
    for s, r1 in zip(sizes, rnd.sample(range(5), 5)): r5 += [r1 * 5**(lev - 1)] * s
    if k5 == 2 and lev == 1 and rnd.random() < 0.5:
        r5 = [x + 5 * rnd.randrange(5) for x in r5]
    rnd.shuffle(r5)
    idx = list(range(20)); rnd.shuffle(idx)
    kind = rnd.choice(["8", "6+2", "13+7", "8"])
    r13 = [0] * 20; r7 = [0] * 20; o = rnd.randrange(13); o7 = rnd.randrange(7)
    oth = [x for x in range(7) if x != o7]
    if kind == "8":
        T = idx[:8]; S = idx[8:]
        for i in T: r13[i] = o
        for j, i in enumerate(S): r13[i] = (o + 1 + j) % 13; r7[i] = o7
        for j, i in enumerate(T[:6]): r7[i] = oth[j]
        t = rnd.choice([o7, o7, rnd.randrange(7)])
        r7[T[6]] = t; r7[T[7]] = t if rnd.random() < 0.8 else o7
    elif kind == "6+2":
        T = idx[:6]; S = idx[6:18]; U = idx[18:]
        for i in T: r13[i] = o
        for j, i in enumerate(S): r13[i] = (o + 1 + j) % 13; r7[i] = o7
        for j, i in enumerate(T): r7[i] = oth[j]
        for i in U: r13[i] = (o + 1) % 13 if False else o;
        # the two others in another group cannot be (one level of 13): put them into the big class instead
        u7 = rnd.randrange(7)
        for i in U: r7[i] = u7
    else:
        S = idx[:13]; U = idx[13:]
        for j, i in enumerate(S): r13[i] = j; r7[i] = o7
        for j, i in enumerate(U): r13[i] = o; r7[i] = j
    mods = [5**k5, 7, 13]; res = [r5, r7, r13]
    if n % 11 == 0:
        blocks = [idx[:8], idx[8:14], idx[14:]]
        mods.append(11); res.append(resq(rnd, 11, blocks))
    A = [crt([res[t][i] for t in range(len(mods))], mods) for i in range(20)]
    return n, A

def gen_ax(rnd):
    """R16a's construction of Lemma U18 (IV) (twelve V, six M on Z_5005) with two more elements, then random moves"""
    V = list(range(12)); Mm = list(range(12, 18)); X = [18, 19]
    r13 = [0] * 20; r7 = [0] * 20; r11 = [0] * 20; r5 = [0] * 20
    for j, i in enumerate(V): r13[i] = 1 + j; r7[i] = 0
    for j, i in enumerate(Mm): r13[i] = 0; r7[i] = 1 + j
    T = [0, 1] + Mm
    for i in T: r11[i] = 0
    for j, i in enumerate(V[2:]): r11[i] = 1 + j
    for i in V + Mm[:2]: r5[i] = 0
    for j, i in enumerate(Mm[2:]): r5[i] = 1 + j
    # the two further elements: a pair that cancels at 55 and at 91 for the signing (+ on V, - on M, +- on X)
    c = rnd.randrange(5005) if rnd.random() < 0.7 else 0
    for i in X: r13[i] = c % 13; r7[i] = c % 7; r11[i] = c % 11; r5[i] = c % 5
    res = [r5, r7, r11, r13]
    for _ in range(rnd.choice([0, 0, 1, 1, 2, 3])):
        t = rnd.randrange(4); i = rnd.choice(X + X + list(range(20))); res[t][i] = rnd.randrange([5, 7, 11, 13][t])
    A = [crt([res[t][i] for t in range(4)], [5, 7, 11, 13]) for i in range(20)]
    return 5005, A

NAMED = [
 ("R16a Remark U20", 455, [0, 196, 392, 133, 329, 70, 266, 7, 203, 399, 140, 336, 77, 273, 169, 65, 416, 312, 208, 104]),
 ("R16a Remark E20'", 1001, [0, 0, 924, 847, 133, 420, 707, 994, 280, 567, 854, 140, 427, 714, 715, 429, 143, 858, 572, 286]),
 ("record C+P (a)", 385, [54, 54, 91, 91, 92, 92, 95, 95, 233, 233, 262, 262, 265, 265, 270, 270, 341, 341, 349, 349]),
 ("record C+P (b)", 385, [54, 54, 91, 91, 92, 92, 93, 93, 95, 95, 262, 262, 265, 265, 270, 270, 341, 341, 349, 349]),
 ("author's Exc=8 (1)", 5005, [1189, 143, 2694, 2204, 2939, 715, 3861, 1679, 3432, 4794, 4689, 4584, 3674, 2904, 3184, 4004, 2574, 4444, 3674, 4164]),
 ("author's Exc=8 (2)", 5005, [3500, 1330, 2573, 2205, 3145, 3860, 2485, 3145, 4165, 2310, 3920, 2065, 285, 2001, 3325, 142, 2275, 1429, 4725, 3290]),
]

def report(mode, seed):
    print("mode", mode, "seed", seed, ":", "NO FAILURE" if not [f for f in FAIL if not (str(f[1]).startswith("NOTE") or str(f[0]).startswith("NOTE"))] else "FAILURES")
    for f in FAIL[:40]: print("  FAIL/NOTE:", f)
    for k in sorted(STAT): print("  %s: %s" % (k, STAT[k]))
    print("  signings with at least two minimal divisors, by (minimal divisors, |sum|, bad at a power of 5) (half counts):")
    for k, v in sorted(KINDS.items(), key=lambda kv: -kv[1]): print("    ", k, v)
    for k in ("largest Exc", "largest N' + Exc, other"):
        if k in BEST: print("  at", k, ":", BEST[k])

if __name__ == "__main__":
    mode = sys.argv[1]; seed = int(sys.argv[2]); secs = float(sys.argv[3])
    rnd = random.Random(seed); t0 = time.time()
    if mode == "named":
        for nm, n, A in NAMED:
            print(nm, n, A, "->", analyse(A, n, nm))
    else:
        if mode == "climb":
            START = [(5005, [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289, 3430, 3430]),
                     (5005, NAMED[4][2]), (5005, NAMED[5][2])]
            best = (0, None)
            while time.time() - t0 < secs:
                n, A = rnd.choice(START); A = list(A)
                if rnd.random() < 0.3:
                    n2 = 25025; A = [crt([5 * (b % 5) if rnd.random() < 0.9 else rnd.randrange(25), b % 1001], [25, 1001]) for b in A]; n = n2
                comps = [p**k for p, k in factor(n)]
                cur = analyse(A, n, mode)[1]
                for step in range(60):
                    if time.time() - t0 > secs: break
                    B = list(A)
                    for _ in range(rnd.choice([1, 1, 2])):
                        i = rnd.randrange(20); q = rnd.choice(comps)
                        r = B[rnd.randrange(20)] % q if rnd.random() < 0.6 else rnd.randrange(q)
                        B[i] = crt([r if c == q else B[i] % c for c in comps], comps)
                    e = analyse(B, n, mode)[1]
                    if e >= cur: A, cur = B, e
                    if cur > best[0]: best = (cur, (n, list(A)))
            print("climb: best Exc", best)
        else:
            gen = {"two5": gen_two5, "p17": gen_17, "lift": gen_lift, "two5p": gen_two5p, "blocks": gen_blocks, "h20": gen_h20, "ax": gen_ax}[mode]
            while time.time() - t0 < secs:
                n, A = gen(rnd)
                analyse(A, n, mode)
    report(mode, seed)
