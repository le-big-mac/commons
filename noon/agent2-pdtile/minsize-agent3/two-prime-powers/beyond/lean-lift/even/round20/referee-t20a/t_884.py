# Second look: Lemma S884 and Theorem R884 against exact counts (refcnt.bad_at, from the definition).
# Multisets of twenty with first split (8,8,4) (classes X, Y, Z modulo 3).
# mode s:  modulus 3*m, m prime to 3; B one full group (4,4,4,4,4) at level 1 of 5 (or not, with probability 1/5);
#          S' = signings bad at some d with 3 | d, outside F_0, three class sums not all equal.  Climbs for |S'|.
# mode t:  modulus 9*35 or 27*35: climbs for the number of bad signings outside F_0 (the row: 34402).
# usage: t_884.py MODE SEED SECONDS
import sys, time, random
import numpy as np
from collections import Counter
from refcnt import bad_at, divisors, sums

mode, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(seed)
S = sums(20)
OUT0 = S != 0
codes = np.arange(1 << 20)


def crt(res, mods):
    x, n = 0, 1
    for r, m in zip(res, mods):
        while x % m != r % m:
            x += n
        n *= m
    return x


def class_sum(pos):
    s = np.zeros(1 << 20, dtype=np.int64)
    for j in pos:
        s += 1 - 2 * ((codes >> j) & 1)
    return s


def nprime_sub(B, pos, m):
    sub = [B[j] for j in pos]
    u = np.zeros(1 << len(sub), dtype=bool)
    for d in divisors(m):
        if d > 1:
            u |= bad_at(sub, d)
    return int((u & (sums(len(sub)) != 0)).sum())


def one_group5(B, amax):
    for a in range(1, amax + 1):
        if len({b % 5 ** (a - 1) for b in B}) == 1:
            c = Counter(b % 5 ** a for b in B)
            if len(c) == 5:
                return tuple(sorted(c.values(), reverse=True))
    return None


stats = Counter()
fails = []
best = {}


def check(cond, what, B, n):
    stats["assert " + what.split(":")[0]] += 1
    if not cond:
        fails.append((what, n, list(B)))
        print("FAILURE:", what, n, list(B), flush=True)


def note(key, val, B, n, extra=""):
    if key not in best or val > best[key][0]:
        best[key] = (val, n, list(B), extra)


def pieces(B, n, m):
    """B in the order X (8), Y (8), Z (4); n = 3*m.  returns |S'| and asserts the lemma."""
    X, Y, Z = list(range(8)), list(range(8, 16)), list(range(16, 20))
    sx, sy, sz = class_sum(X), class_sum(Y), class_sum(Z)
    II = np.zeros(1 << 20, dtype=bool)
    NP = np.zeros(1 << 20, dtype=bool)
    for d in divisors(n):
        if d > 1:
            x = bad_at(B, d)
            if d % 3 == 0:
                II |= x
            else:
                NP |= x
    II &= OUT0; NP &= OUT0
    eq = (sx == sy) & (sy == sz)
    E = II & eq
    Sp = II & ~eq
    nE, nS, nN = int(E.sum()), int(Sp.sum()), int(NP.sum())
    tot = int((II | NP).sum())
    P, Q, R = nprime_sub(B, X + Y, m), nprime_sub(B, X + Z, m), nprime_sub(B, Y + Z, m)
    cX = int((Sp & (sx != sy) & (sx != sz)).sum())
    cY = int((Sp & (sy != sx) & (sy != sz)).sum())
    cZ = int((Sp & (sz != sx) & (sz != sy)).sum())
    g = one_group5(B, 2 if m % 25 == 0 else 1)
    under = g == (4, 4, 4, 4, 4)
    check(nE == 26656, "R4: |E| = 26656, met %d" % nE, B, n)
    check(2 * cX <= P * Q and 2 * cY <= P * R and 2 * cZ <= Q * R, "S884: the three counts %s against P, Q, R = %s" % ((cX, cY, cZ), (P, Q, R)), B, n)
    check(P <= 136 and Q <= 8 and R <= 8, "N16 (e), N12: P, Q, R = %s" % ((P, Q, R),), B, n)
    check(nS <= 1120, "R4: |S'| at most 1120, met %d" % nS, B, n)
    if under:
        stats["under (4,4,4,4,4)"] += 1
        check(nS <= 1056, "S884: |S'| at most 1056, met %d" % nS, B, n)
        if P > 128:
            stats["under (4,4,4,4,4) with P > 128"] += 1
            check(nS <= 848, "S884: |S'| at most 848 if P > 128, met %d" % nS, B, n)
            note("|S'| with P > 128", nS, B, n, "P, Q, R = %s" % ((P, Q, R),))
        check(nN <= 2178, "N20: 2178", B, n)
        note("|S'| under (4,4,4,4,4)", nS, B, n, "P, Q, R = %s; counts for X, Y, Z = %s; N' = %d; outside F_0 in all %d" % ((P, Q, R), (cX, cY, cZ), nN, tot))
        note("|S'| + |N'| under (4,4,4,4,4)", nS + nN, B, n, "S' %d, N' %d" % (nS, nN))
        note("P under (4,4,4,4,4)", P, B, n)
    else:
        check(nN <= 2076, "N20 (b), (c): at most 2076 outside (4,4,4,4,4), met %d" % nN, B, n)
        note("|S'| not under (4,4,4,4,4)", nS, B, n, "P, Q, R = %s; N' = %d" % ((P, Q, R), nN))
    check(tot <= 34402, "R884: at most 34402 outside F_0, met %d" % tot, B, n)
    note("outside F_0 in all (no level 2 of 3)", tot, B, n)
    stats["multisets"] += 1
    return nS


def start_s():
    m = rng.choice([35, 35, 35, 35, 35, 35, 5, 175, 55, 385])
    mods = [3] + ([25] if m % 25 == 0 else [5]) + ([7] if m % 7 == 0 else []) + ([11] if m % 11 == 0 else [])
    r3 = [0] * 8 + [1] * 8 + [2] * 4
    if rng.random() < .8:
        # (4,4,4,4,4): the classes of 5 dealt over X, Y, Z by a pattern for Z
        z = rng.choice([(2, 2, 0, 0, 0), (2, 2, 0, 0, 0), (2, 2, 0, 0, 0), (4, 0, 0, 0, 0), (2, 1, 1, 0, 0), (1, 1, 1, 1, 0), (3, 1, 0, 0, 0)])
        zz = list(z); rng.shuffle(zz); z = tuple(zz)
        for _ in range(200):
            x = [rng.choice([v for v in range(0, 5 - z[c]) if rng.random() < .3 or (v - z[c]) % 2 == 0] or [0]) for c in range(5)]
            if sum(x) == 8:
                break
        else:
            x = [2, 2, 2, 2, 0] if z[3] == 0 and z[4] == 0 and z[2] == 0 and z == (2, 2, 0, 0, 0) and False else None
        if x is None:
            return None
        y = [4 - z[c] - x[c] for c in range(5)]
        r5 = [c for c in range(5) for _ in range(x[c])] + [c for c in range(5) for _ in range(y[c])] + [c for c in range(5) for _ in range(z[c])]
    else:
        r5 = [rng.randrange(5) for _ in range(20)]
    if 25 in mods:
        r5 = [5 * c + 1 for c in r5] if rng.random() < .5 else [c + 5 * rng.choice([0, 0, 1]) for c in r5]
    cols = [r3, r5]
    if 7 in mods:
        k = rng.random()
        if k < .4:
            pat = [t for t, s in enumerate(rng.choice([(4, 4, 4, 2, 2, 2, 2), (6, 4, 2, 2, 2, 2, 2), (8, 2, 2, 2, 2, 2, 2)])) for _ in range(s)]
            rng.shuffle(pat)
        elif k < .7:
            pat = [rng.choice([0, 0, 0, 1]) for _ in range(20)]
        else:
            pat = [rng.randrange(7) for _ in range(20)]
        cols.append(pat)
    if 11 in mods:
        cols.append([rng.choice([0, 0, 0, 1, 2]) for _ in range(20)])
    return [crt(tuple(c[j] for c in cols), mods) for j in range(20)], 3 * m, m, mods


def move(B, mods):
    C = list(B)
    k = rng.random()
    if k < .45 and len(mods) > 2:   # change a residue modulo 7 or 11 of one element
        j = rng.randrange(20)
        t = rng.randrange(2, len(mods))
        res = [C[j] % q for q in mods]
        res[t] = rng.choice([rng.randrange(mods[t]), C[rng.randrange(20)] % mods[t]])
        C[j] = crt(res, mods)
    else:                           # exchange the residues modulo 5 (25) of two elements: keeps (4,4,4,4,4) and the split
        i, j = rng.sample(range(20), 2)
        ri = [C[i] % q for q in mods]; rj = [C[j] % q for q in mods]
        ri[1], rj[1] = rj[1], ri[1]
        C[i], C[j] = crt(ri, mods), crt(rj, mods)
    return C


def total_outside(B, n):
    u = np.zeros(1 << 20, dtype=bool)
    for d in divisors(n):
        if d > 1:
            u |= bad_at(B, d)
    return int((u & OUT0).sum())


t0 = time.time()
climbs = 0
if mode == "f":
    from math import comb
    from itertools import product
    def comps(total, caps):
        if len(caps) == 1:
            if 0 <= total <= caps[0]:
                yield (total,)
            return
        for v in range(min(total, caps[0]) + 1):
            for rest in comps(total - v, caps[1:]):
                yield (v,) + rest
    def ways(r, s):
        return comb(r, (r + s) // 2) if abs(s) <= r and (r + s) % 2 == 0 else 0
    seen, vals = set(), Counter()
    top = []
    for z in comps(4, (4,) * 5):
        for x in comps(8, tuple(4 - v for v in z)):
            y = tuple(4 - a_ - b_ for a_, b_ in zip(x, z))
            key = tuple(sorted(zip(x, y, z)))
            key = min(key, tuple(sorted(zip(y, x, z))))
            if key in seen:
                continue
            seen.add(key)
            tot = 0
            for a_ in range(-8, 9):
                for b_ in range(-8, 9):
                    if (a_, b_) == (0, 0):
                        continue
                    # per class: sum of X minus sum of Y is a_, sum of X minus sum of Z is b_; generating function by total sum
                    poly = {0: 1}
                    for xc, yc, zc in key:
                        cl = Counter()
                        for u in range(-xc, xc + 1):
                            w3 = ways(xc, u) * ways(yc, u - a_) * ways(zc, u - b_)
                            if w3:
                                cl[3 * u - a_ - b_] += w3
                        new = Counter()
                        for t1, c1 in poly.items():
                            for t2, c2 in cl.items():
                                new[t1 + t2] += c1 * c2
                        poly = new
                        if not poly:
                            break
                    tot += sum(c for t, c in poly.items() if t != 0)
            vals[tot] += 1
            top.append((tot, key))
    top.sort(reverse=True)
    print("mode f: all %d deals (up to order of the classes and X <-> Y) of one full group (4,4,4,4,4) of 5 over the classes (8,8,4) on Z_15: |S'| by the formula; values (value: deals):" % len(seen), sorted(vals.items(), reverse=True)[:8])
    for tot, key in top[:3]:
        B = []
        for cls_ in range(3):
            for c, col in enumerate(key):
                B += [crt((cls_, c), (3, 5))] * col[cls_]
        v = pieces(B, 15, 5)
        print("   deal (x, y, z by class):", key, "formula", tot, "exact count of |S'|:", v, flush=True)
        check(v == tot, "formula against exact count", B, 15)
elif mode == "d":
    ends = Counter()
    key = ((0, 2, 2), (2, 0, 2), (2, 2, 0), (2, 2, 0), (2, 2, 0))
    r3, r5 = [], []
    for cls_ in range(3):
        for c, col in enumerate(key):
            r3 += [cls_] * col[cls_]; r5 += [c] * col[cls_]
    while time.time() - t0 < secs:
        q = rng.choice([7, 7, 7, 11, 13]) if seed % 2 else 7
        mods = [3, 5, q]
        k = rng.random()
        if k < .35:
            rq = [rng.choice([0, 0, 0, 1, 2]) for _ in range(20)]
        elif k < .7:
            rq = [rng.randrange(q) for _ in range(20)]
        else:
            rq = [j % q for j in range(20)]; rng.shuffle(rq)
        B = [crt((r3[j], r5[j], rq[j]), mods) for j in range(20)]
        n, m = 15 * q, 5 * q
        v = pieces(B, n, m)
        stale = 0
        while stale < 40 and time.time() - t0 < secs:
            C = list(B)
            for _ in range(rng.choice([1, 1, 2])):
                j = rng.randrange(20)
                C[j] = crt((r3[j], r5[j], rng.choice([rng.randrange(q), C[rng.randrange(20)] % q])), mods)
            w = pieces(C, n, m)
            if w >= v:
                stale = 0 if w > v else stale + 1
                B, v = C, w
            else:
                stale += 1
        climbs += 1
        ends[v] += 1
    print("mode d seed %d: %d climbs from the deal with 72 at 15, %d multisets counted in %.0f seconds; failures: %d" % (seed, climbs, stats["multisets"], time.time() - t0, len(fails)))
    print("   ends of the climbs for |S'| (value: number), the eight largest:", sorted(ends.items(), reverse=True)[:8])
elif mode == "s":
    ends = Counter()
    while time.time() - t0 < secs:
        st = start_s()
        if st is None:
            continue
        B, n, m, mods = st
        v = pieces(B, n, m)
        stale = 0
        while stale < 25 and time.time() - t0 < secs:
            C = move(B, mods)
            w = pieces(C, n, m)
            if w >= v:
                stale = 0 if w > v else stale + 1
                B, v = C, w
            else:
                stale += 1
        climbs += 1
        ends[v] += 1
    print("mode s seed %d: %d climbs, %d multisets counted in %.0f seconds; failures: %d" % (seed, climbs, stats["multisets"], time.time() - t0, len(fails)))
    print("   ends of the climbs for |S'| (value: number), the eight largest:", sorted(ends.items(), reverse=True)[:8])
else:
    # the row with deeper levels of 3: classes of eight with their own 3-splits; totals against 34402
    ends = Counter()
    top = (0, None, None)
    cnt = 0
    while time.time() - t0 < secs:
        n = rng.choice([315, 945, 945])
        p3 = n // 35
        def cls(size, r):
            # residues modulo p3 of a class r modulo 3 with a random tree
            out = []
            sp = rng.choice([(4, 2, 2), (4, 2, 2), (6, 2), (4, 4), (2, 2, 2, 2), (8,)]) if size == 8 else rng.choice([(4,), (2, 2), (4,)])
            used = rng.sample(range(p3 // 3), len(sp)) if len(sp) <= p3 // 3 else [0] * len(sp)
            for t, s in enumerate(sp):
                out += [r + 3 * used[t]] * s
            return out[:size] + [r] * (size - len(out))
        r3 = cls(8, 0) + cls(8, 1) + cls(4, 2)
        r5 = [c for c in range(5) for _ in range(4)]; rng.shuffle(r5)
        r7 = [t for t, s in enumerate(rng.choice([(4, 4, 4, 2, 2, 2, 2), (4, 4, 4, 2, 2, 2, 2), (20,)])) for _ in range(s)]; rng.shuffle(r7)
        B = [crt((a, b, c), (p3, 5, 7)) for a, b, c in zip(r3, r5, r7)]
        v = total_outside(B, n); cnt += 1
        stale = 0
        while stale < 15 and time.time() - t0 < secs:
            C = list(B)
            i, j = rng.sample(range(20), 2)
            t = rng.choice([1, 1, 2, 0])
            mods = (p3, 5, 7)
            ri = [C[i] % q for q in mods]; rj = [C[j] % q for q in mods]
            if t == 0:   # exchange the residues modulo p3 inside one class modulo 3 only
                if ri[0] % 3 != rj[0] % 3:
                    continue
            ri[t], rj[t] = rj[t], ri[t]
            C[i], C[j] = crt(ri, mods), crt(rj, mods)
            w = total_outside(C, n); cnt += 1
            if sorted(Counter(x % 3 for x in C).values()) != [4, 8, 8]:
                continue
            check(w <= 34402, "R884: at most 34402 outside F_0, met %d" % w, C, n)
            if w >= v:
                stale = 0 if w > v else stale + 1
                B, v = C, w
            else:
                stale += 1
        climbs += 1
        ends[v] += 1
        if v > top[0]:
            top = (v, n, sorted(B))
    print("mode t seed %d: %d climbs, %d counts in %.0f seconds; failures: %d; the largest number outside F_0 met for (8,8,4): %d on Z_%s %s" % (seed, climbs, cnt, time.time() - t0, len(fails), top[0], top[1], top[2]))
    print("   ends of the climbs (value: number), the six largest:", sorted(ends.items(), reverse=True)[:6])
for kk in sorted(stats):
    print("  ", kk, stats[kk])
for kk in sorted(best):
    print("   largest", kk, ":", best[kk][0], "on Z_%d" % best[kk][1], best[kk][2], best[kk][3])
for x in fails[:20]:
    print("FAILED:", x)
