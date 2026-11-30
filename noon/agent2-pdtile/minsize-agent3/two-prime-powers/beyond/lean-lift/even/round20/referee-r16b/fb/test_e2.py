# Copy B: Lemma E20 of R16b against exact counts on multisets of twenty elements on moduli prime to 15.
# usage: test_e.py MODE SEED SECONDS      MODE in pure7, k11, k13, mix, rand
import sys, time
import numpy as np
from math import comb
import exlib

MODE = sys.argv[1]
SEED = int(sys.argv[2])
SECS = float(sys.argv[3])
rng = np.random.default_rng(SEED)
M = 20
HALF = 1 << (M - 1)

def Z(r):
    return comb(r, r // 2) if r % 2 == 0 else 0

def ways(sizes, s):
    out = 1
    for r in sizes:
        if (r + s) % 2 or abs(s) > r:
            return 0
        out *= comb(r, (r + s) // 2)
    return out

def bound7(full, rest):
    # the text's bound for the signings outside F_0 bad at 7^l, from the structure of level l
    R = sum(rest)
    if len(full) == 0:
        return 0
    if len(full) == 1:
        g = full[0]
        return sum(ways(g, s) for s in range(-min(g), min(g) + 1) if s != 0) * Z(R)
    assert len(full) == 2
    g1, g2 = full
    num = 0
    for s1 in range(-min(g1), min(g1) + 1):
        for s2 in range(-min(g2), min(g2) + 1):
            if s1 + s2 != 0:
                num += ways(g1, s1) * ways(g2, s2)
    return num * Z(R)

NN = {2: 0, 3: 3, 4: 0, 5: 10, 6: 1, 7: 35, 8: 3, 9: 126, 10: 10}
OM = {1: 0, 2: 2, 3: 0, 4: 6, 5: 0, 6: 20, 7: 2, 8: 70, 9: 6}
def Wmax(R, memo={}):
    if R == 0:
        return 1
    if R in memo:
        return memo[R]
    best = 0
    for u in range(1, R + 1):
        best = max(best, OM.get(u, 0) * Wmax(R - u))
    memo[R] = best
    return best

def boundq(full, rest):
    # the text's bound 2 * prod n(r_t) * W(R) for the structure of the live level of q >= 11
    if len(full) != 1:
        return 0
    v = 2
    for r in full[0]:
        if r >= 2:
            v *= NN.get(r, 0)
    return v * Wmax(sum(rest))

def analyse(B, n):
    divs = [d for d in exlib.divisors(n) if d > 1]
    fac = exlib.factor(n)
    assert all(p >= 7 for p in fac)
    inF0 = np.zeros(HALF, dtype=bool)
    inF0[exlib.bad_half(B, 1)] = True
    assert int(inF0.sum()) * 2 == comb(20, 10)
    masks = np.zeros(HALF, dtype=np.int32)
    bit = {}
    for k, d in enumerate(divs):
        bit[d] = 1 << k
        idx = exlib.bad_half(B, d)
        masks[idx] |= bit[d]
    E = (masks != 0) & ~inF0
    live = {p: exlib.live_levels(B, p, a) for p, a in fac.items()}
    kindbits = {}
    for d in divs:
        fd = exlib.factor(d)
        if all(v in live[p] for p, v in fd.items()):
            q = max(fd)
            kindbits[q] = kindbits.get(q, 0) | bit[d]
    K = {q: E & ((masks & kindbits.get(q, 0)) != 0) for q in (7, 11, 13, 17, 19)}
    allk = K[7] | K[11] | K[13] | K[17] | K[19]
    out = {}
    fails = []
    if int((E & ~allk).sum()) != 0:
        fails.append("a signing of E bad at no e' with top levels live")
    e = 2 * int(E.sum())
    k = {q: 2 * int(K[q].sum()) for q in K}
    bit7all = 0
    if 7 in fac:
        for j in range(1, fac[7] + 1):
            bit7all |= bit[7 ** j]
    P7 = (~inF0) & ((masks & bit7all) != 0)
    p7 = 2 * int(P7.sum())
    l = live[7][0] if (7 in fac and live[7]) else None
    maxclass = None
    if l is not None:
        cls = {}
        for b in B:
            cls[b % 7 ** l] = cls.get(b % 7 ** l, 0) + 1
        maxclass = max(cls.values())
        full, rest = exlib.structure(B, 7, l)
        if int((P7 & ((masks & bit[7 ** l]) == 0)).sum()) != 0:
            fails.append("outside F_0, bad at a power of 7, not at 7^l")
        if int((P7 != K[7]).sum()) != 0:
            fails.append("kind 7 is not 'outside F_0 and bad at a power of 7'")
        for j in live[7][1:]:
            c = int(((~inF0) & ((masks & bit[7 ** j]) != 0)).sum())
            out["deeper"] = out.get("deeper", 0) + 1
            if c:
                fails.append("outside F_0 and bad at 7^j, j a live level above the first: %d" % (2 * c))
        b7 = bound7(full, rest)
        out["b7"] = b7
        out["s7"] = (tuple(full), tuple(rest))
        if k[7] > b7:
            fails.append("kind 7 above the number of its structure: %d > %d" % (k[7], b7))
        if k[7] > 120 and not (full == [(4, 4, 4, 2, 2, 2, 2)] and rest == []):
            fails.append("more than 120 of kind 7 outside (4,4,4,2,2,2,2)")
        if k[7] > 0 and maxclass > 8:
            fails.append("kind 7 with a class of more than eight modulo 7^l")
    else:
        if p7:
            fails.append("bad at a power of 7 outside F_0 without a live level of 7")
    if k[7] > 128:
        fails.append("kind 7 above 128")
    if k[11] > 20:
        fails.append("kind 11 above 20")
    if k[13] > 6:
        fails.append("kind 13 above 6")
    if k[17] or k[19]:
        fails.append("kind 17 or 19")
    for q in (11, 13):
        if q in fac and live[q]:
            if len(live[q]) != 1:
                fails.append("two live levels of %d" % q)
            full, rest = exlib.structure(B, q, live[q][0])
            bq = boundq(full, rest)
            out["b%d" % q] = bq
            out["s%d" % q] = (tuple(tuple(r for r in g if r > 1) for g in full), tuple(rest))
            if k[q] > bq:
                fails.append("kind %d above the number of its structure: %d > %d" % (q, k[q], bq))
    if k[11] + k[13] > 0:
        if l is None:
            fails.append("kind 11 or 13 without a live level of 7")
        else:
            if maxclass < 9:
                fails.append("kind 11 or 13 with no nine elements congruent modulo 7^l")
        if p7:
            fails.append("kind 11 or 13 together with a signing outside F_0 bad at a power of 7")
        if e > 26:
            fails.append("kind 11 or 13 and |E| > 26")
    if e > 128:
        fails.append("|E| above 128")
    out.update({"E": e, "k7": k[7], "k11": k[11], "k13": k[13], "p7": p7, "maxclass": maxclass, "live": live})
    return out, fails

def crt(parts):
    # parts: list of (modulus, list of residues); pairwise coprime moduli
    res = [0] * M
    mod = 1
    for pa, r in parts:
        inv = pow(mod, -1, pa) if mod > 1 else 1
        for i in range(M):
            t = ((int(r[i]) - res[i]) * inv) % pa
            res[i] = res[i] + mod * t
        mod *= pa
    return res, mod

def few(pa, m, rng):
    k = int(rng.integers(1, min(pa, m) + 1))
    pool = rng.choice(pa, size=k, replace=False)
    if rng.random() < 0.5:
        r = [int(pool[i % k]) for i in range(m)]
    else:
        r = [int(x) for x in rng.choice(pool, size=m)]
    return r

def rand_comp(total, parts, rng, parity=None):
    while True:
        cuts = sorted(rng.choice(total - 1, size=parts - 1, replace=False) + 1) if total > parts else list(range(1, parts))
        c = [a - b for a, b in zip(list(cuts) + [total], [0] + list(cuts))]
        if parity is None or all(x % 2 == parity for x in c):
            return c

POS7 = None
def pos7_structures():
    # the structures of a level of 7 with a positive number (full groups, R)
    global POS7
    if POS7 is not None:
        return POS7
    def parts(n, k, hi):
        if k == 0:
            if n == 0:
                yield ()
            return
        for first in range(min(hi, n - (k - 1)), 0, -1):
            if first * k < n:
                break
            for rest in parts(n - first, k - 1, first):
                yield (first,) + rest
    out = []
    for tot in range(7, M + 1):
        for g in parts(tot, 7, tot):
            if bound7([g], [M - tot]) > 0:
                out.append(([g], M - tot))
    for t1 in range(7, M - 6):
        for g1 in parts(t1, 7, t1):
            for t2 in range(7, M - t1 + 1):
                for g2 in parts(t2, 7, t2):
                    if bound7([g1, g2], [M - t1 - t2]) > 0 and (g1, g2) <= (g2, g1) or (g1 == g2 and bound7([g1, g2], [M - t1 - t2]) > 0):
                        out.append(([g1, g2], M - t1 - t2))
    POS7 = out
    return out

def gen_pure7(rng):
    a = int(rng.choice([2, 2, 3]))
    pa = 7 ** a
    u = rng.random()
    if u < 0.35:
        # level 1: one group with given sizes; random or special finer residues
        if rng.random() < 0.6:
            sizes = list(rng.permutation([[4, 4, 4, 2, 2, 2, 2], [6, 4, 2, 2, 2, 2, 2], [8, 2, 2, 2, 2, 2, 2], [14, 1, 1, 1, 1, 1, 1],
                                          [7, 3, 2, 2, 2, 2, 2], [8, 7, 1, 1, 1, 1, 1], [9, 2, 2, 2, 2, 2, 1], [7, 7, 2, 1, 1, 1, 1]][int(rng.integers(8))]))
        else:
            sizes = rand_comp(M, 7, rng, parity=(0 if rng.random() < 0.5 else None))
        r = []
        cl = rng.permutation(7)
        for c, s in zip(cl, sizes):
            v = rng.random()
            for t in range(s):
                if v < 0.3:
                    sub = 0
                elif v < 0.7:
                    sub = t % 7          # a full group below when s >= 7
                else:
                    sub = int(rng.integers(0, 7))
                x = int(c) + 7 * sub
                if a == 3:
                    x += 49 * int(rng.integers(0, 7)) * int(rng.random() < 0.3)
                r.append(x)
        return crt([(pa, r)])
    # level 2: a structure with a positive number, laid in classes modulo 7 (fewer than seven of them, or seven)
    st = pos7_structures()
    full, R = st[int(rng.integers(len(st)))]
    cl = list(rng.permutation(7))
    r = []
    for g in full:
        c = int(cl.pop())
        subs = rng.permutation(7)
        for sub, s in zip(subs, g):
            r += [c + 7 * int(sub)] * s
    left = R
    while left > 0:
        s = 2 if left == 2 or rng.random() < 0.6 else int(rng.choice([2, 4, min(6, left)]))
        s = min(s, left)
        if s % 2:
            s = left
        c = int(cl[int(rng.integers(len(cl)))])     # classes other than those of the full groups; they may repeat
        r += [c + 7 * int(rng.integers(0, 7))] * s
        left -= s
    if a == 3:
        r = [x + 49 * int(rng.integers(0, 7)) * int(rng.random() < 0.3) for x in r]
    if rng.random() < 0.15:
        i = int(rng.integers(M))
        r[i] = int(rng.integers(pa))
    return crt([(pa, r)])

def pattern7(r1, a0, rng):
    # residues modulo 7 for a set T of r1 - 1 elements such that T with an element of residue a0 can carry signings bad at 7
    others = [x for x in range(7) if x != a0]
    rng.shuffle(others)
    m1 = r1
    if m1 % 2 == 0:
        res = [a0]
        for t in range((m1 - 2) // 2):
            x = int(rng.integers(7))
            res += [x, x]
        return res
    if m1 == 7:
        return others[:]
    if m1 == 9:
        if rng.random() < 0.5:
            return [a0, a0] + others
        return [others[0]] * 3 + others[1:]
    if m1 == 11:
        u = rng.random()
        if u < 0.4:
            return [a0] * 4 + others
        if u < 0.6:
            return [others[0]] * 5 + others[1:]
        if u < 0.8:
            return [a0, a0] + [others[0]] * 3 + others[1:]
        return [others[0]] * 3 + [others[1]] * 3 + others[2:]
    return [int(rng.integers(7)) for t in range(m1 - 1)]

def patternU(u, rng):
    if u % 2 == 0:
        res = []
        for t in range(u // 2):
            x = int(rng.integers(7))
            res += [x, x]
        return res
    if u == 7:
        return list(range(7))
    if u == 9:
        o = list(rng.permutation(7))
        return [int(o[0])] * 3 + [int(x) for x in o[1:]]
    return [int(rng.integers(7)) for t in range(u)]

S11 = [((10,), ()), ((6, 5), ()), ((8, 3), ()), ((6, 3, 3), ()), ((8,), (2,)), ((6, 3), (2,)), ((6,), (4,)), ((6,), (2, 2)),
       ((3,), (7,)), ((), (9,)), ((), (7, 2)), ((9,), (1,)), ((7, 3), (1,)), ((5, 5), (1,)), ((7,), (3,)), ((5, 3, 3), (1,)), ((6, 4), (1,)), ((7, 2), (2,))]
S13 = [((8,), ()), ((6, 3), ()), ((6,), (2,)), ((), (7,)), ((7,), (1,)), ((5, 3), (1,)), ((3, 3), (3,)), ((4, 4), (1,)), ((6, 2), (1,))]

def gen_kq(q, rng):
    S = S11 if q == 11 else S13
    w = int(rng.integers(len(S))) if rng.random() < 0.8 else int(rng.integers(4 if q == 11 else 2))
    big, outs = S[w]
    R = sum(outs)
    nsingle = M - R - sum(big)
    assert nsingle + len(big) == q, (big, outs)
    need2 = R > 0
    a0 = int(rng.integers(7))
    # level of q: 1 (one group, no outside elements) or 2 (G a class modulo q)
    c = 2 if need2 else int(rng.choice([1, 1, 2]))
    subs = [int(x) for x in rng.permutation(q)]
    rq = []
    r7 = []
    g0 = int(rng.integers(q))
    def qres(sub):
        return sub if c == 1 else g0 + q * sub
    for t in range(nsingle):
        rq.append(qres(subs.pop()))
        r7.append(a0)
    for r in big:
        s = subs.pop()
        rq += [qres(s)] * r
        r7 += pattern7(r + 1, a0, rng)
    for u in outs:
        g1 = int(rng.choice([x for x in range(q) if x != g0]))
        s = int(rng.integers(q))
        rq += [g1 + q * s] * u
        r7 += patternU(u, rng)
    assert len(rq) == M and len(r7) == M, (len(rq), len(r7), big, outs)
    if rng.random() < 0.25:
        i = int(rng.integers(M))
        r7[i] = int(rng.integers(7))
    parts = [(q ** c, rq)]
    # the 7-part: level 1 on Z_7, or level 2 on Z_49 with all elements in one class modulo 7 (c = 1 only, to keep the modulus small)
    if c == 1 and rng.random() < 0.3:
        b7 = int(rng.integers(7))
        parts.append((49, [b7 + 7 * x for x in r7]))
    else:
        parts.append((7, r7))
    if q == 13 and c == 1 and len(parts[1][1]) and parts[1][0] == 7 and rng.random() < 0.4:
        parts.append((11, few(11, M, rng)))
    return crt(parts)

def gen_mix(rng):
    # a structure of 7 with a positive number at level 1 and a structure of 11 with a positive number; matched so that the
    # single elements of the group of 11 fall into as few classes modulo 7 as the structure allows
    sizes7 = [[4, 4, 4, 2, 2, 2, 2], [6, 4, 2, 2, 2, 2, 2], [8, 2, 2, 2, 2, 2, 2]][int(rng.integers(3))]
    big = [(10,), (6, 5), (8, 3), (6, 3, 3)][int(rng.integers(4))]
    nsingle = M - sum(big)
    subs = [int(x) for x in rng.permutation(11)]
    rq = []
    for t in range(nsingle):
        rq.append(subs.pop())
    for r in big:
        rq += [subs.pop()] * r
    cl = [int(x) for x in rng.permutation(7)]
    r7pool = []
    order = sorted(zip(sizes7, cl), reverse=(rng.random() < 0.7))
    for s, c in order:
        r7pool += [c] * s
    if rng.random() < 0.5:
        # keep the singles first in the largest classes; shuffle the rest
        tail = r7pool[nsingle:]
        rng.shuffle(tail)
        r7pool = r7pool[:nsingle] + tail
    else:
        rng.shuffle(r7pool)
    if rng.random() < 0.3:
        i = int(rng.integers(M))
        r7pool[i] = int(rng.integers(7))
    return crt([(11, rq), (7, r7pool)])

def gen_both(rng):
    # aimed at signings of the kind 11 AND of the kind 13 in one multiset (Z_1001): a large class A modulo 7, the other
    # elements in other classes modulo 7; modulo 13 and modulo 11 one or more large classes that take the elements outside A first
    a = int(rng.choice([12, 13, 14, 14, 14]))
    a0 = int(rng.integers(7))
    others = [x for x in range(7) if x != a0]
    rng.shuffle(others)
    out = M - a
    if out <= 6 and rng.random() < 0.8:
        r7 = [a0] * a + others[:out]
    else:
        r7 = [a0] * a + [int(rng.choice(others)) for t in range(out)]
    idxA = list(range(a))
    idxN = list(range(a, M))
    def lay(q, big):
        res = [None] * M
        subs = [int(x) for x in rng.permutation(q)]
        free = list(range(M))
        first = True
        for r in big:
            s = subs.pop()
            if first and rng.random() < 0.8:
                pick = [i for i in idxN if i in free][:r]
            else:
                pick = []
            rest = [i for i in free if i not in pick]
            rng.shuffle(rest)
            pick = pick + rest[:r - len(pick)]
            for i in pick:
                res[i] = s
                free.remove(i)
            first = False
        for i in free:
            res[i] = subs.pop()
        return res
    big13 = [(8,), (6, 3), (8,), (6, 3), (7,), (6, 2)][int(rng.integers(6))]
    big11 = [(10,), (6, 5), (8, 3), (6, 3, 3), (10,), (9,)][int(rng.integers(6))]
    n13 = M - sum(big13)
    n11 = M - sum(big11)
    if n13 + len(big13) != 13 or n11 + len(big11) != 11:
        big13, big11 = (8,), (10,)
    r13 = lay(13, big13)
    r11 = lay(11, big11)
    return crt([(7, r7), (11, r11), (13, r13)])

def gen_rand(rng):
    n = int(rng.choice([49, 77, 91, 343, 539, 637, 847, 1001]))
    parts = []
    for p, a in exlib.factor(n).items():
        parts.append((p ** a, few(p ** a, M, rng)))
    return crt(parts)

GEN = {"pure7": gen_pure7, "k11": lambda r: gen_kq(11, r), "k13": lambda r: gen_kq(13, r), "mix": gen_mix, "rand": gen_rand, "both": gen_both}[MODE]
t0 = time.time()
count = 0
nfail = 0
stats = {}
def bump(key, val):
    if val is None:
        return
    if key not in stats or val > stats[key]:
        stats[key] = val
tally = {}
eq7 = {}
eq11 = {}
while time.time() - t0 < SECS:
    B, n = GEN(rng)
    out, fails = analyse(B, n)
    count += 1
    tally[n] = tally.get(n, 0) + 1
    if fails:
        nfail += 1
        print("FAIL", n, sorted(B), fails, out, flush=True)
    bump("E", out["E"]); bump("k7", out["k7"]); bump("k11", out["k11"]); bump("k13", out["k13"])
    if out["k11"] + out["k13"] > 0:
        bump("E with kind 11 or 13", out["E"])
        tally["with kind 11 or 13"] = tally.get("with kind 11 or 13", 0) + 1
        bump("k11 + k13", out["k11"] + out["k13"])
        if out["k7"] > 0:
            tally["kinds 7 and 11/13 together"] = tally.get("kinds 7 and 11/13 together", 0) + 1
    if out["k7"] > 0:
        tally["with kind 7"] = tally.get("with kind 7", 0) + 1
        bump("largest class modulo 7^l with kind 7", out["maxclass"])
        key = out["s7"]
        if key not in eq7 or out["k7"] > eq7[key][0]:
            eq7[key] = (out["k7"], out["b7"])
    if "deeper" in out:
        tally["with two live levels of 7"] = tally.get("with two live levels of 7", 0) + 1
        bump("kind 7 with two live levels of 7", out["k7"])
    for q in (11, 13):
        if out["k%d" % q] > 0:
            key = (q, out["s%d" % q])
            if key not in eq11 or out["k%d" % q] > eq11[key][0]:
                eq11[key] = (out["k%d" % q], out["b%d" % q])
    if out["k11"] > 0 and out["k13"] > 0:
        tally["kinds 11 and 13 together"] = tally.get("kinds 11 and 13 together", 0) + 1
print("MODE", MODE, "seed", SEED, "seconds", round(time.time() - t0), "multisets", count, "failures", nfail)
print("by modulus and kind:", tally)
print("largest values:", stats)
print("kind 7 by structure (largest count met, the text's number):")
for key in sorted(eq7, key=lambda k: -eq7[k][1]):
    print("   ", key, eq7[key], "EQUAL" if eq7[key][0] == eq7[key][1] else "")
print("kinds 11, 13 by structure (largest count met, the text's number):")
for key in sorted(eq11, key=lambda k: (k[0], -eq11[k][1])):
    print("   ", key, eq11[key], "EQUAL" if eq11[key][0] == eq11[key][1] else "")
