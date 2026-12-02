# Referee h24b: walks around the built multisets of mybuilt4.py (case (a), 13794 on Z_385 and 14046 on Z_5005): is there more than 14572?
# usage: mysearchA2.py SEED SECONDS
import random, sys, time
import mycount as mc
import mylib2 as ml
seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
T0 = time.time()
STARTS = [(385, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 20, 22, 35, 70, 95, 99, 170, 175, 176, 210, 245, 250, 253, 325]),
          (5005, [0, 0, 0, 0, 0, 0, 0, 0, 420, 710, 1710, 1716, 1925, 1995, 2135, 2485, 2715, 2717, 3080, 3710, 3715, 3718, 4715, 4719])]
best = {}
nev = 0
nwalks = 0
above = 0
while time.time() - T0 < secs:
    nwalks += 1
    n, B = rng.choice(STARTS)
    B = list(B)
    mods = sorted(mc.factor(n))
    o = ml.analyse(B, n); nev += 1
    cur = o["N"]
    for step in range(120):
        if time.time() - T0 > secs:
            break
        cand = list(B)
        for _ in range(rng.choice([1, 1, 2])):
            j = rng.randrange(24)
            q = rng.choice(mods)
            if rng.random() < 0.5:
                cand[j] = (cand[j] + (n // q) * rng.randrange(1, q)) % n
            else:
                k = rng.randrange(24)
                cand[j] = (cand[j] + (n // q) * ((cand[k] - cand[j]) * pow(n // q, -1, q) % q)) % n
        o = ml.analyse(cand, n); nev += 1
        if o["heavy"]:
            continue
        if o["N"] > best.get(o["case"], (0,))[0]:
            best[o["case"]] = (o["N"], n, sorted(cand))
        if o["case"] == "no5" and o["N"] > 14072:
            above += 1
        if o["N"] >= cur or rng.random() < 0.05:
            cur, B = o["N"], cand
print("walks around the built multisets of case (a), seed %d: %d walks, %d multisets counted exactly, every clause asserted, no failure" % (seed, nwalks, nev))
for c in sorted(best):
    print("case %s: largest |N'| met in the walks %d on Z_%d, B = %s" % ((c,) + best[c]))
print("multisets without a pure signing with more than 14072:", above)
