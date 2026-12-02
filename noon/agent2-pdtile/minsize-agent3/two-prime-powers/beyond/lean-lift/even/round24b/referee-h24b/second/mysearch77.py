# Referee h24b: free walks on a given modulus (for Statement 6 (e): moduli prime to 7 or prime to 11), exact counts,
# every clause of mylib.analyse asserted on every multiset (among them: prime to 11 at most 17432, prime to 7 at most 15392).
# usage: mysearch2.py SEED SECONDS MODULUS [MODULUS ...]
import random, sys, time
import mycount as mc
import mylib3 as ml

seed, secs = int(sys.argv[1]), float(sys.argv[2])
MODS = [int(x) for x in sys.argv[3:]]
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

TOP5 = [[[6, 4, 4, 4, 4], [2]], [[6, 6, 4, 4, 2], [2]], [[8, 4, 4, 4, 2], [2]], [[10, 4, 4, 2, 2], [2]], [[15, 1, 1, 1, 1], [1] * 5],
        [[13, 3, 1, 1, 1], [1] * 5], [[13, 1, 1, 1, 1], [3, 1, 1, 1, 1]], [[4, 4, 4, 2, 2], [8]], [[4, 4, 4, 4, 4], [4]],
        [[7, 1, 1, 1, 1], [1] * 5, [4], [2], [2]], [[9, 1, 1, 1, 1], [1] * 5, [2], [2], [2]], [[4, 4, 2, 2, 2], [2] * 5],
        [[6, 6, 6, 2, 2], [2]], [[12, 4, 2, 2, 2], [2]], [[14, 2, 2, 2, 2], [2]]]
LISTS = {7: [[4, 4, 4, 4, 4, 2, 2], [6, 4, 4, 4, 2, 2, 2], [15, 4, 1, 1, 1, 1, 1], [18, 1, 1, 1, 1, 1, 1], [8, 6, 2, 2, 2, 2, 2]],
         11: [[4] + [2] * 10, [14] + [1] * 10, [3, 3] + [2] * 9, [9, 6] + [1] * 9],
         13: [[12] + [1] * 12, [7, 6] + [1] * 11, [24], [13, 11]],
         17: [[8] + [1] * 16, [24], [6, 3] + [1] * 15], 19: [[6] + [1] * 18, [24]]}

best = {}
bycase = {}
nev = 0
nwalks = 0
while time.time() - T0 < secs:
    n = rng.choice(MODS)
    f = mc.factor(n)
    assert 5 in f and f[5] >= 2
    nwalks += 1
    comps = []
    mods = []
    for p, a in sorted(f.items()):
        q = p ** a
        mods.append(q)
        if p == 5:
            r = five_level2(rng.choice(TOP5))
            if a > 2:
                r = [x + 25 * rng.choice([0, rng.randrange(q // 25)]) for x in r]
        else:
            r = spread(rng.choice(LISTS[p]), p) if rng.random() < 0.85 else [rng.randrange(p) for _ in range(24)]
            if a > 1:
                r = [x + p * rng.choice([0, 0, rng.randrange(q // p)]) for x in r]
        comps.append(r)
    B = [crt(t, mods) for t in zip(*comps)]
    o = ml.analyse(B, n); nev += 1
    cur = o["N"] if not o["heavy"] else -1
    for step in range(80):
        if not o["heavy"]:
            bycase[(n, o["case"])] = max(bycase.get((n, o["case"]), 0), o["N"])
            if o["N"] > best.get(n, (0,))[0]:
                best[n] = (o["N"], o["case"], o.get("S"), sorted(B if step == 0 else Bn))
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
                q = rng.choice(mods)
                Bn[j] = (Bn[j] + (n // q) * rng.randrange(1, q)) % n
        o = ml.analyse(Bn, n); nev += 1
        if o["heavy"]:
            continue
        if o["N"] >= cur or rng.random() < 0.03:
            cur, B = o["N"], Bn
print("free walks on the moduli %s, seed %d: %d walks, %d multisets counted exactly, every clause asserted, no failure" % (MODS, seed, nwalks, nev))
for n in sorted(best):
    print("Z_%d: largest |N'| of a multiset that is not heavy: %d, case %s, S = %s, B = %s" % ((n,) + best[n]))
print("largest |N'| by modulus and case:", dict(sorted(bycase.items())))
