# Referee h24b, second look: two walks with exact counts (mycount.py), every clause of mylib3.analyse asserted on every multiset.
#   c5 : the two structures of Statement 4b at level 2 with the five groups in five classes modulo 5 (level 1 live):
#        the signings at divisors with the lower exponent of 5 are at most 280 (first structure), 420 (second)   [asserted in mylib3]
#   e14: (2,2,2,2,2) with a class of fourteen at level 2, the class of fourteen with levels of 5 above:
#        at most 1024 signings outside F_0 at divisors with a higher exponent of 5, and |N'| <= 10012               [asserted in mylib3]
# usage: mywalk2.py MODE SEED SECONDS
import random, sys, time
import mycount as mc
import mylib3 as ml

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

nev = 0
nwalks = 0
best = {}
if mode == "c5":
    while time.time() - T0 < secs:
        nwalks += 1
        first = rng.random() < 0.6
        other = rng.choice([(7,), (7, 11), (7, 13), (7, 11, 13)])
        mods = (25,) + other
        n = 1
        for m in mods:
            n *= m
        d1 = rng.sample(range(5), 5)
        if first:
            groups = [[9, 1, 1, 1, 1], [1] * 5, [2], [2], [2]]
        else:
            groups = [[1] * 5, [1] * 5, [10], [2], [2]]
        r5 = []
        r7 = []
        res7 = rng.sample(range(7), 7)
        design = rng.random() < 0.7
        for gi, (g, pre) in enumerate(zip(groups, d1)):
            for si, (size, dg) in enumerate(zip(g, rng.sample(range(5), len(g)))):
                r5 += [pre + 5 * dg] * size
                if not design:
                    r7 += [rng.randrange(7) for _ in range(size)]
                elif first:
                    # O = (1^5) in five residues; the classes of two in the two others; the class of nine in one residue, single elements in the four others
                    if gi == 0:
                        r7 += [res7[si]] * size
                    elif gi == 1:
                        r7 += [res7[si]]
                    else:
                        r7 += [res7[5], res7[6]]
                else:
                    if gi in (0, 1):
                        r7 += [res7[si]]
                    elif gi == 2:
                        r7 += [res7[5]] * 5 + [res7[6]] * 5 if rng.random() < 0.5 else [res7[5]] * 7 + [res7[6]] * 3
                    else:
                        r7 += [res7[5], res7[6]]
        comps = [r5, r7]
        for q in other[1:]:
            if rng.random() < 0.5:
                comps.append(spread([5] + [1] * 10 + [9], 11)[:24] if q == 11 and False else [rng.randrange(q) for _ in range(24)])
            else:
                lists = {11: [[4] + [2] * 10, [14] + [1] * 10, [24]], 13: [[12] + [1] * 12, [24]]}[q]
                comps.append(spread(rng.choice(lists), q))
        B = [crt(t, mods) for t in zip(*comps)]
        o = ml.analyse(B, n); nev += 1
        if o["case"] != "C5":
            continue
        cur = o["low"]
        key = (o["S"][1], o["lowlive"])
        for step in range(80):
            if o["case"] == "C5" and o["low"] > best.get(key, (-1,))[0]:
                best[key] = (o["low"], o["N"], n)
            if time.time() - T0 > secs:
                break
            cand = list(B)
            for _ in range(rng.choice([1, 1, 2])):
                j = rng.randrange(24)
                q = rng.choice(other)
                if rng.random() < 0.5:
                    cand[j] = (cand[j] + (n // q) * rng.randrange(1, q)) % n
                else:
                    k = rng.randrange(24)
                    cand[j] = (cand[j] + (n // q) * ((cand[k] - cand[j]) * pow(n // q, -1, q) % q)) % n
            o = ml.analyse(cand, n); nev += 1
            assert o["case"] == "C5"
            if o["low"] >= cur or rng.random() < 0.03:
                cur, B = o["low"], cand
    print("c5 walks, seed %d: %d walks, %d multisets counted exactly, every clause asserted, no failure" % (seed, nwalks, nev))
    for key in sorted(best):
        print("classes outside %s, a live level below %s: the most signings at divisors with the lower exponent of 5: %d (|N'| = %d, Z_%d)" % (key + best[key]))
else:
    INNER = [[4, 4, 2, 2, 2], [8, 1, 1, 1, 1, 2], [2, 2, 2, 2, 2, 4], [10, 1, 1, 1, 1], [6, 2, 2, 2, 2], [1, 1, 1, 1, 1, 9], [4, 4, 4, 1, 1], [6, 4, 2, 1, 1]]
    while time.time() - T0 < secs:
        nwalks += 1
        five = rng.choice([125, 125, 625])
        other = rng.choice([(7,), (7,), (7, 11), (7, 13)])
        mods = (five,) + other
        n = 1
        for m in mods:
            n *= m
        a, b = rng.sample(range(5), 2)
        r5 = []
        for dg in rng.sample(range(5), 5):
            r5 += [a + 5 * dg] * 2
        hd = [rng.randrange(25) for _ in range(5)]   # each class of two keeps ONE residue above the second level (v1 gave the two elements different digits: then no signing at a higher level)
        c25 = b + 5 * rng.randrange(5)
        inner = rng.choice(INNER)
        if len(inner) == 5:
            digs = rng.sample(range(5), 5)
            k0 = []
            for s, d in zip(inner, digs):
                k0 += [c25 + 25 * d] * s
        elif rng.random() < 0.5:
            # five classes as a full group at level 3, the last size in one of them again (bigger class) or random digits
            digs = rng.sample(range(5), 5)
            k0 = []
            for s, d in zip(inner[:5], digs):
                k0 += [c25 + 25 * d] * s
            k0 += [c25 + 25 * rng.randrange(5)] * inner[5]
        else:
            k0 = [c25 + 25 * rng.randrange(5) for _ in range(14)]
        if five == 625:
            k0 = [x + 125 * rng.choice([0, 0, rng.randrange(5)]) for x in k0]
            r5 = [r5[2 * (t // 2)] + 25 * hd[t // 2] for t in range(10)]
        else:
            r5 = [r5[2 * (t // 2)] + 25 * (hd[t // 2] % 5) for t in range(10)]
        r5 = r5 + k0
        m7 = rng.randrange(5)
        if m7 == 0:
            r7 = spread([4, 4, 4, 4, 4, 2, 2], 7)
        elif m7 == 1:
            r7 = [rng.randrange(7) for _ in range(10)] + [rng.randrange(7)] * 14
        elif m7 == 2:
            res = rng.sample(range(7), 7)
            r7 = [rng.randrange(7) for _ in range(10)] + [res[t // 2] for t in range(14)]
        elif m7 == 3:
            res = rng.sample(range(7), 7)
            r7 = [rng.randrange(7) for _ in range(10)] + [res[0]] * 8 + res[1:7]
        else:
            r7 = [rng.randrange(7) for _ in range(24)]
        comps = [r5, r7]
        for q in other[1:]:
            comps.append(spread([4] + [2] * 10, 11) if (q == 11 and rng.random() < 0.5) else [rng.randrange(q) for _ in range(24)])
        B = [crt(t, mods) for t in zip(*comps)]
        o = ml.analyse(B, n); nev += 1
        if o["case"] != "E+" or o.get("S") != (((2, 2, 2, 2, 2),), (14,), 1):
            continue
        cur = o["high"] * 8 + o["N"]
        for step in range(80):
            if o.get("S") == (((2, 2, 2, 2, 2),), (14,), 1):
                if o["high"] > best.get("high", (-1,))[0]:
                    best["high"] = (o["high"], o["N"], n)
                if o["N"] > best.get("N", (-1,))[0]:
                    best["N"] = (o["N"], o["high"], n)
            if time.time() - T0 > secs:
                break
            cand = list(B)
            for _ in range(rng.choice([1, 1, 2])):
                j = rng.randrange(24)
                mv = rng.randrange(3)
                if mv == 0 and j >= 10:
                    # another digit of 5 above the second level (the structure of level 2 stays)
                    cand[j] = (cand[j] + (n // five) * ((25 * rng.randrange(1, five // 25)) * pow(n // five, -1, five) % five)) % n
                else:
                    q = rng.choice(other)
                    if mv == 1:
                        cand[j] = (cand[j] + (n // q) * rng.randrange(1, q)) % n
                    else:
                        k = rng.randrange(24)
                        cand[j] = (cand[j] + (n // q) * ((cand[k] - cand[j]) * pow(n // q, -1, q) % q)) % n
            o = ml.analyse(cand, n); nev += 1
            assert o.get("S") == (((2, 2, 2, 2, 2),), (14,), 1), o.get("S")
            val = o["high"] * 8 + o["N"]
            if val >= cur or rng.random() < 0.03:
                cur, B = val, cand
    print("e14 walks, seed %d: %d walks, %d multisets counted exactly, every clause asserted, no failure" % (seed, nwalks, nev))
    print("(2,2,2,2,2) with a class of fourteen: the most signings outside F_0 at divisors with a higher exponent of 5 (count, |N'|, modulus):", best.get("high"),
          "; the largest |N'| (|N'|, higher, modulus):", best.get("N"))
