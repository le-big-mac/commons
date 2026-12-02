# Referee h24b: searches among multisets of twenty-four elements that are not heavy for more than 17440 (exact counts, mycount.py).
# usage: mysearch.py MODE SEED SECONDS
#   caseC : the level of 5 is fixed in case C (a class of one element, at least five groups, not C5); the residues at 7 and 11 walk
#   free  : single elements walk freely (any residue of the modulus), heavy multisets are refused
import random, sys, time
import numpy as np
import mycount as mc
import mylib2 as ml

mode, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(seed)
T0 = time.time()

def crt(res, mods):
    n = 1
    for m in mods:
        n *= m
    x = 0
    for r, m in zip(res, mods):
        q = n // m
        x += r * q * pow(q, -1, m)
    return x % n

def spread(sizes, nres):
    cs = rng.sample(range(nres), len(sizes))
    out = []
    for s, c in zip(sizes, cs):
        out += [c] * s
    rng.shuffle(out)
    return out

def five_level2(groups):
    cls = rng.sample(range(5), len(groups))
    out = []
    for g, c in zip(groups, cls):
        ds = rng.sample(range(5), len(g))
        for s, d in zip(g, ds):
            out += [c + 5 * d] * s
    return out

def five_level3(groups, lowlive):
    if lowlive:
        slots = [(a, b) for a in range(5) for b in range(5)]
    else:
        slots = [(a, b) for a in rng.sample(range(5), 4) for b in rng.sample(range(5), 4)]
    rng.shuffle(slots)
    out = []
    for g, (a, b) in zip(groups, slots):
        ds = rng.sample(range(5), len(g))
        for s, d in zip(g, ds):
            out += [a + 5 * b + 25 * d] * s
    return out

# the structures of case C, from my table's definitions (generated here again, small)
from math import ceil
def parts(n, k, mx=None):
    if mx is None:
        mx = n
    if k == 0:
        if n == 0:
            yield ()
        return
    for first in range(min(mx, n - (k - 1)), 0, -1):
        if first * k < n:
            break
        for rest in parts(n - first, k - 1, first):
            yield (first,) + rest
def even_parts(n, mx=None):
    if mx is None:
        mx = n
    if n == 0:
        yield ()
        return
    for first in range(min(mx, n), 1, -1):
        if first % 2:
            continue
        for rest in even_parts(n - first, first):
            yield (first,) + rest
FULL = [p for tot in range(5, 25) for p in parts(tot, 5) if len({x % 2 for x in p}) == 1]
def multisets(maxtot):
    out = []
    def rec(start, chosen, tot):
        if chosen:
            out.append((tuple(chosen), tot))
        for j in range(start, len(FULL)):
            s = sum(FULL[j])
            if tot + s <= maxtot:
                chosen.append(FULL[j]); rec(j, chosen, tot + s); chosen.pop()
    rec(0, [], 0)
    return out
CSTRUCT = []
for fulls, tot in multisets(24):
    R = 24 - tot
    if R % 2:
        continue
    for outside in even_parts(R):
        c = len(outside)
        for g in ([0] if c == 0 else range(ceil(c / 4), c + 1)):
            S = (tuple(sorted(fulls, reverse=True)), outside, g)
            if len(fulls) >= 2 and ml.case_and_bound(S)[0] == "C":
                CSTRUCT.append(S)
assert len(CSTRUCT) == 89, len(CSTRUCT)

def groups_of(S):
    fulls, outside, g = S
    gs = [list(f) for f in fulls]
    # split the classes outside into g groups, each of one to four classes, at random
    cl = list(outside)
    rng.shuffle(cl)
    while True:
        cuts = [[] for _ in range(g)]
        for j, u in enumerate(cl):
            if j < g:
                cuts[j].append(u)
            else:
                cuts[rng.randrange(g)].append(u)
        if all(1 <= len(c) <= 4 for c in cuts):
            break
    return gs + cuts

def seven_start():
    m = rng.randrange(6)
    if m == 0:
        return spread([4, 4, 4, 4, 4, 2, 2], 7)
    if m == 1:
        return spread(rng.choice([[15, 4, 1, 1, 1, 1, 1], [18, 1, 1, 1, 1, 1, 1], [13, 6, 1, 1, 1, 1, 1], [16, 3, 1, 1, 1, 1, 1], [13, 4, 3, 1, 1, 1, 1]]), 7)
    if m == 2:
        return spread(rng.choice([[4, 4, 4, 3, 3, 3, 3], [9, 5, 2, 2, 2, 2, 2], [7, 7, 2, 2, 2, 2, 2], [6, 4, 4, 4, 2, 2, 2], [8, 6, 2, 2, 2, 2, 2]]), 7)
    if m == 3:
        return None          # by the classes of 5: filled by the caller
    return [rng.randrange(7) for _ in range(24)]

def eleven_start():
    m = rng.randrange(4)
    if m == 0:
        return spread([4] + [2] * 10, 11)
    if m == 1:
        return spread(rng.choice([[14] + [1] * 10, [9, 6] + [1] * 9, [12, 3] + [1] * 9]), 11)
    if m == 2:
        return [rng.randrange(11)] * 24
    return [rng.randrange(11) for _ in range(24)]

best = (0, None, None)
bestrest = (0, None, None)
nev = 0
bycase = {}
def evaluate(B, n):
    global nev, best, bestrest
    o = ml.analyse(B, n)        # asserts the theorem and the clauses of the case
    nev += 1
    bycase[o["case"]] = max(bycase.get(o["case"], 0), o["N"])
    if not o["heavy"] and o["N"] > best[0]:
        best = (o["N"], o["case"], (n, sorted(B), o.get("S")))
    if o["case"] == "C" and o["X"] > bestrest[0]:
        bestrest = (o["X"], o["N"], (n, sorted(B), o.get("S")))
    return o

if mode == "caseC":
    nstarts = 0
    while time.time() - T0 < secs:
        nstarts += 1
        # the structures with a large Tool 1 number in half of the draws
        if rng.random() < 0.5:
            S = rng.choice(sorted(CSTRUCT, key=lambda S: -ml.tool1(S[0], S[1]))[:15])
        else:
            S = rng.choice(CSTRUCT)
        gs = groups_of(S)
        which = rng.randrange(3)
        if len(gs) <= 5 and which == 0:
            mods = (25, 7, 11); r5 = five_level2(gs)
        elif len(gs) <= 5 and which == 1:
            mods = (25, 49, 11); r5 = five_level2(gs)
        else:
            mods = (125, 7, 11); r5 = five_level3(gs, rng.random() < 0.5)
        n = mods[0] * mods[1] * mods[2]
        r7 = seven_start()
        if r7 is None:
            # one residue of 7 for each class modulo 5 (the level below), or by the classes of the level itself
            key = 5 if rng.random() < 0.5 else mods[0]
            mp = {}
            r7 = [mp.setdefault(x % key, rng.randrange(7)) for x in r5]
        if mods[1] == 49:
            r7 = [x + 7 * rng.choice([0, 0, rng.randrange(7)]) for x in r7]
        r11 = eleven_start()
        cur = None
        B = [crt(t, mods) for t in zip(r5, r7, r11)]
        o = evaluate(B, n)
        if o["case"] != "C":
            continue
        cur = o["N"] + 4 * o["X"]
        for step in range(120):
            if time.time() - T0 > secs:
                break
            r7n, r11n = list(r7), list(r11)
            mv = rng.randrange(5)
            j = rng.randrange(24)
            if mv == 0:
                r7n[j] = rng.randrange(mods[1])
            elif mv == 1:
                r7n[j] = r7n[rng.randrange(24)]
            elif mv == 2:
                r11n[j] = rng.randrange(11)
            elif mv == 3:
                r11n[j] = r11n[rng.randrange(24)]
            else:
                k = rng.randrange(24)
                r7n[j], r7n[k] = r7n[k], r7n[j]
            Bn = [crt(t, mods) for t in zip(r5, r7n, r11n)]
            o = evaluate(Bn, n)
            assert o["case"] == "C"
            if o["N"] + 4 * o["X"] >= cur or rng.random() < 0.02:
                cur, r7, r11 = o["N"] + 4 * o["X"], r7n, r11n
    print("caseC, seed %d: %d starts, %d multisets counted exactly, every clause asserted, no failure" % (seed, nstarts, nev))
else:
    starts = []
    S7 = [4, 4, 4, 4, 4, 2, 2]; S11 = [4] + [2] * 10
    def b1925(groups, s7=S7, s11=S11):
        r5 = five_level2(groups)
        return [crt(t, (25, 7, 11)) for t in zip(r5, spread(s7, 7), spread(s11, 11))]
    nwalks = 0
    while time.time() - T0 < secs:
        nwalks += 1
        m = rng.randrange(9)
        n = 1925
        if m == 0:
            B = b1925([[6, 4, 4, 4, 4], [2]])
        elif m == 1:
            B = b1925([rng.choice([[6, 6, 4, 4, 2], [8, 4, 4, 4, 2], [10, 4, 4, 2, 2], [6, 6, 6, 2, 2]]), [2]])
        elif m == 2:
            B = b1925([[15, 1, 1, 1, 1], [1, 1, 1, 1, 1]])
        elif m == 3:
            B = b1925(rng.choice([[[13, 3, 1, 1, 1], [1] * 5], [[13, 1, 1, 1, 1], [3, 1, 1, 1, 1]], [[13, 1, 1, 1, 1], [1] * 5, [2]]]))
        elif m == 4:
            # the 12870 of 7: (15,4,1^5) at 7 with (20,1,1,1,1) at 5, lifted to Z_1925
            r7 = [0] * 15 + [1] * 4 + [2, 3, 4, 5, 6]
            r5 = [0] * 15 + [1, 2, 3, 4] + [0] * 5
            r5 = [x + 5 * rng.choice([0, rng.randrange(5)]) for x in r5]
            B = [crt(t, (25, 7, 11)) for t in zip(r5, r7, spread(S11, 11))]
        elif m == 5:
            S = rng.choice(CSTRUCT)
            gs = groups_of(S)
            if len(gs) > 5:
                continue
            B = b1925(gs)
        elif m == 6:
            # a heavy list with one element moved away (the neighbours of the heavy multisets)
            H = rng.choice([[6, 6, 4, 4, 4], [8, 4, 4, 4, 4], [10, 4, 4, 4, 2], [6, 6, 6, 4, 2]])
            r5 = spread(H, 5)
            r5 = [x + 5 * rng.randrange(5) if rng.random() < 0.1 else x for x in r5]
            B = [crt(t, (25, 7, 11)) for t in zip(r5, spread(S7, 7), spread(S11, 11))]
        elif m == 7:
            n = 13475
            r5 = five_level2([[6, 4, 4, 4, 4], [2]])
            r49 = [x + 7 * rng.choice([0, 0, rng.randrange(7)]) for x in spread(S7, 7)]
            B = [crt(t, (25, 49, 11)) for t in zip(r5, r49, spread(S11, 11))]
        else:
            n = 2275
            B = [crt(t, (25, 7, 13)) for t in zip(five_level2([[6, 4, 4, 4, 4], [2]]), spread(S7, 7), spread([12] + [1] * 12, 13))]
        o = evaluate(B, n)
        cur = o["N"] if not o["heavy"] else -1
        if o["heavy"]:
            # walk until not heavy
            pass
        for step in range(100):
            if time.time() - T0 > secs:
                break
            Bn = list(B)
            for _ in range(rng.choice([1, 1, 2])):
                j = rng.randrange(24)
                mv = rng.randrange(4)
                if mv == 0:
                    Bn[j] = rng.randrange(n)
                elif mv == 1:
                    Bn[j] = Bn[rng.randrange(24)]
                else:
                    # change one component (5, 7 or 11 part) only
                    q = rng.choice([p ** a for p, a in mc.factor(n).items()])
                    rest = n // q
                    Bn[j] = (Bn[j] + rest * rng.randrange(1, q)) % n
            o = evaluate(Bn, n)
            if o["heavy"]:
                continue
            if o["N"] >= cur or rng.random() < 0.03:
                cur, B = o["N"], Bn
    print("free, seed %d: %d walks, %d multisets counted exactly, every clause asserted, no failure" % (seed, nwalks, nev))
print("largest |N'| of a multiset that is not heavy:", best)
print("case C: largest number X of signings outside Pure_i and A(B):", bestrest)
print("largest |N'| by case found:", dict(sorted(bycase.items())))
