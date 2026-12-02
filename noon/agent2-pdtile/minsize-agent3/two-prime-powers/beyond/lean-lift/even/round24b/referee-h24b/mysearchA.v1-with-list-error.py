# Referee h24b: walks in the case (a) of Statement 6 (no pure signing at any level of 5), where the bound is N24's crude 14572:
# starts with the structures of 7 that give 12870 ((15,4,1^5) and (18,1^6) with (20,1,1,1,1) at 5), residues at 11 and 13 by lists.
# usage: mysearchA.py SEED SECONDS
import random, sys, time
import mycount as mc
import mylib2 as ml
seed, secs = int(sys.argv[1]), float(sys.argv[2])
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
L11 = [[4] + [2] * 10, [14] + [1] * 10, [9, 6] + [1] * 9, [12, 3] + [1] * 9, [24], [13, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]]
L13 = [[12] + [1] * 12, [7, 6] + [1] * 11, [24], [10, 3] + [1] * 11]
best = {}
bycase = {}
nev = 0
nwalks = 0
while time.time() - T0 < secs:
    nwalks += 1
    kind = rng.randrange(3)
    if kind == 0:      # (15,4,1^5) at 7: T = 15, Q = 4, five single elements; at 5: T and the single elements in one class, Q in the four others
        r7 = [0] * 15 + [1] * 4 + [2, 3, 4, 5, 6]
        r5 = [0] * 15 + [1, 2, 3, 4] + [0] * 5
    elif kind == 1:    # (18,1^6) at 7: T = 18 with (14 + b_0 and four single elements) as (15,1^4) at 5; the single elements of 7 with b_0
        r7 = [0] * 18 + [1, 2, 3, 4, 5, 6]
        r5 = [0] * 14 + [1, 2, 3, 4] + [0] * 6
    else:              # (13,6,1^5) / (16,3,1^5) at 7 with a random level of 5 of few classes
        r7 = spread(rng.choice([[13, 6, 1, 1, 1, 1, 1], [16, 3, 1, 1, 1, 1, 1], [13, 4, 3, 1, 1, 1, 1], [15, 4, 1, 1, 1, 1, 1]]), 7)
        r5 = [rng.choice([0, 0, 0, 1, 2, 3, 4]) for _ in range(24)]
    which = rng.randrange(4)
    if which == 0:
        mods = (5, 7, 11); comps = [r5, r7, spread(rng.choice(L11), 11)]
    elif which == 1:
        mods = (25, 7, 11); comps = [[x + 5 * rng.choice([0, 0, rng.randrange(5)]) for x in r5], r7, spread(rng.choice(L11), 11)]
    elif which == 2:
        mods = (5, 7, 13); comps = [r5, r7, spread(rng.choice(L13), 13)]
    else:
        mods = (5, 7, 11, 13); comps = [r5, r7, spread(rng.choice(L11), 11), spread(rng.choice(L13), 13)]
    n = 1
    for m in mods:
        n *= m
    B = [crt(t, mods) for t in zip(*comps)]
    o = ml.analyse(B, n); nev += 1
    cur = o["N"] if not o["heavy"] else -1
    cand = B
    for step in range(60):
        if not o["heavy"]:
            bycase[o["case"]] = max(bycase.get(o["case"], 0), o["N"])
            if o["N"] > best.get(o["case"], (0,))[0]:
                best[o["case"]] = (o["N"], n, sorted(cand))
        if time.time() - T0 > secs:
            break
        cand = list(B)
        j = rng.randrange(24)
        mv = rng.randrange(3)
        if mv == 0:
            q = rng.choice(mods)
            cand[j] = (cand[j] + (n // q) * rng.randrange(1, q)) % n
        elif mv == 1:
            q = rng.choice(mods)
            k = rng.randrange(24)
            # take the residue of another element modulo q
            cand[j] = crt([(cand[k] if m == q else cand[j]) % m for m in mods], mods)
        else:
            cand[j] = cand[rng.randrange(24)]
        o = ml.analyse(cand, n); nev += 1
        if o["heavy"]:
            continue
        if o["N"] >= cur or rng.random() < 0.03:
            cur, B = o["N"], cand
print("case (a) walks, seed %d: %d walks, %d multisets counted exactly, every clause asserted, no failure" % (seed, nwalks, nev))
for c in sorted(best):
    print("case %s: largest |N'| %d on Z_%d, B = %s" % ((c,) + best[c]))
print("largest |N'| by case found:", dict(sorted(bycase.items())))
