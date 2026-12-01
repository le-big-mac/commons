# Referee's search: classes of fourteen elements with |Z_0(X)| above the cap of the 3-split (Statement Z14),
# and T14's two columns (II \ F_0, III \ F_0) as bounds for every multiset met.  Everything from the definition
# (zz14lib).  usage: zclimb.py SEED SECONDS MODE   (MODE: pairs | mix | free)
import sys, time, random, math, json
import numpy as np
from zz14lib import *

seed = int(sys.argv[1]); budget = float(sys.argv[2]); mode = sys.argv[3]
random.seed(seed)
t0 = time.time()

SPLITS = [s for s in T14 if len(s) > 1]
MODS = []
for k in (1, 2, 3, 4):
    for m0 in (5, 7, 35, 35, 35, 25, 49, 175, 245, 55, 65, 77, 91, 385, 455):
        n = 3 ** k * m0
        if False:
            MODS.append(n)

MODS = [27, 81, 243, 729, 81, 243, 2187]
def crt(comps, pps, n):
    x = 0
    for r, q in zip(comps, pps):
        m = n // q
        x += r * m * pow(m, -1, q)
    return x % n

best = {}      # split -> (Z, n, B)
bestII = {}; bestIII = {}
viol = []
nev = 0
bysplit = {}

def evaluate(B, n):
    global nev
    p = pieces14(B, n)
    nev += 1
    s = p["sizes"]
    bysplit[s] = bysplit.get(s, 0) + 1
    cap = zcap(s)
    c2, c3 = T14[s]
    bad = []
    if p["Z"] > cap:
        bad.append("Z")
    if p["II"] > c2:
        bad.append("II")
    if p["III"] > c3:
        bad.append("III")
    if s == (10, 2, 2) and (p["IIo"] > 428 or p["IIIo"] > 152):
        bad.append("outside N'")
    if p["bad"] > 4046:
        bad.append("4046")
    if bad:
        viol.append((bad, n, sorted(B), p))
        print("VIOLATION", bad, n, sorted(B), p, flush=True)
    if s not in best or p["Z"] > best[s][0]:
        best[s] = (p["Z"], n, sorted(B))
    if s not in bestII or p["II"] > bestII[s][0]:
        bestII[s] = (p["II"], n, sorted(B))
    if s not in bestIII or p["III"] > bestIII[s][0]:
        bestIII[s] = (p["III"], n, sorted(B))
    return p

def run(n, split, level, kind, steps):
    f = sorted(factor(n).items())
    pps = [p ** a for p, a in f]
    k3 = f[0][1]
    assert f[0][0] == 3 and level <= k3
    base = random.randrange(3 ** (level - 1))
    digs = random.sample(range(3), len(split))
    # atoms: (class index, multiplicity)
    atoms = []
    for t, s in enumerate(split):
        if kind == "pairs":
            atoms += [(t, 2)] * (s // 2) + [(t, 1)] * (s % 2)
        elif kind == "singles":
            atoms += [(t, 1)] * s
        elif kind == "triples":
            # triples b, b + n/3, b + 2n/3 (multiplicity -3 marks a triple), then pairs and singles
            r = s
            while r:
                if r >= 3 and k3 > level and (r % 2 == 1 or random.random() < 0.5):
                    atoms.append((t, -3)); r -= 3
                elif r >= 2 and random.random() < 0.8:
                    atoms.append((t, 2)); r -= 2
                else:
                    atoms.append((t, 1)); r -= 1
        elif kind == "blocks":
            r = s
            while r:
                mlt = min(r, random.choice((1, 1, 1, 2, 3, 4, 5, 6, 8, 9, 10, 12)))
                atoms.append((t, mlt)); r -= mlt
        else:
            r = s
            while r:
                mlt = min(r, random.choice((1, 1, 2, 2, 2, 3, 4)))
                atoms.append((t, mlt)); r -= mlt
    def rnd_comp(i, t, pool):
        p, a = f[i]
        if p == 3:
            hi = random.randrange(3 ** (k3 - level)) if k3 > level else 0
            return base + 3 ** (level - 1) * digs[t] + 3 ** level * hi
        if pool:
            return random.choice(pool[i])
        return random.randrange(pps[i])
    pool = [[random.randrange(q) for _ in range(random.choice((2, 3, 5, 7)))] for q in pps]
    comps = [[rnd_comp(i, t, pool) for i in range(len(f))] for t, _ in atoms]
    def build(cs):
        B = []
        for (t, mlt), c in zip(atoms, cs):
            x = crt(c, pps, n)
            if mlt == -3:
                B += [x, (x + n // 3) % n, (x + 2 * n // 3) % n]
            else:
                B += [x] * mlt
        return B
    def obj(p):
        return p["Z"] + 0.3 * (p["II"] + p["III"])
    cur = obj(evaluate(build(comps), n))
    for step in range(steps):
        if time.time() - t0 > budget:
            return
        T = 6.0 * (1 - step / steps) + 0.3
        new = [list(c) for c in comps]
        for _ in range(random.choice((1, 1, 1, 2))):
            a = random.randrange(len(atoms))
            i = random.randrange(len(f))
            t = atoms[a][0]
            if f[i][0] == 3:
                if k3 == level:
                    continue
                if random.random() < 0.5:
                    o = random.randrange(len(atoms))
                    hi = new[o][i] // 3 ** level
                    new[a][i] = base + 3 ** (level - 1) * digs[t] + 3 ** level * hi
                else:
                    new[a][i] = rnd_comp(i, t, None)
            else:
                if random.random() < 0.6:
                    new[a][i] = new[random.randrange(len(atoms))][i]
                else:
                    new[a][i] = rnd_comp(i, t, pool if random.random() < 0.5 else None)
        v = obj(evaluate(build(new), n))
        if v >= cur or random.random() < math.exp((v - cur) / T):
            comps, cur = new, v

nruns = 0
while time.time() - t0 < budget:
    n = random.choice(MODS)
    k3 = v3(n)
    level = random.choice([l for l in (1, 1, 1, 2, 3) if l <= k3])
    if mode == "pairs":
        split = random.choice(SPLITS); kind = "pairs"
    elif mode == "mix":
        split = random.choice(SPLITS); kind = random.choice(("singles", "mixed", "mixed"))
    elif mode == "all":
        split = random.choice(SPLITS + [(10, 2, 2), (9, 5), (6, 6, 2), (6, 4, 4), (8, 4, 2), (5, 5, 4), (7, 4, 3), (11, 3), (7, 7), (6, 5, 3)])
        kind = random.choice(("pairs", "pairs", "mixed", "singles"))
    elif mode == "odd":
        n = random.choice([45, 63, 135, 135, 189, 315, 315, 405, 567, 945, 945, 2835, 1575, 2205, 675, 495, 585, 693, 819, 3465, 4095, 225, 441])
        k3 = v3(n)
        level = random.choice([l for l in (1, 1, 1, 2) if l < k3])
        split = random.choice([s for s in SPLITS if any(x % 2 for x in s)] + [(9, 5), (9, 5), (7, 4, 3), (5, 5, 4), (11, 3), (7, 7), (6, 5, 3), (9, 3, 2), (8, 3, 3), (7, 5, 2)])
        kind = random.choice(("triples", "triples", "triples", "blocks", "blocks", "mixed"))
    else:
        split = random.choice([(10, 2, 2), (9, 5), (6, 6, 2), (6, 4, 4), (8, 4, 2), (5, 5, 4), (7, 4, 3), (11, 3), (7, 7), (6, 5, 3)])
        kind = random.choice(("pairs", "mixed", "singles"))
    steps = 200 if n > 3000 else 350
    run(n, split, level, kind, steps)
    nruns += 1

print("seed", seed, "mode", mode, "runs", nruns, "multisets evaluated", nev, "seconds", round(time.time() - t0))
print("violations:", len(viol))
print("by 3-split: number of multisets; largest |Z_0| met / cap; largest II\\F_0 met / column; largest III\\F_0 met / column")
for s in sorted(best, key=lambda s: -zcap(s)):
    print(s, bysplit[s], "| Z", best[s][0], "/", zcap(s), "| II", bestII[s][0], "/", T14[s][0], "| III", bestIII[s][0], "/", T14[s][1],
          "| at Z_%d" % best[s][1], best[s][2])
json.dump({"best": {str(s): best[s] for s in best}, "bestII": {str(s): bestII[s] for s in bestII},
           "bestIII": {str(s): bestIII[s] for s in bestIII}, "viol": [(a, b, c, {k: (list(v) if isinstance(v, tuple) else v) for k, v in d.items()}) for a, b, c, d in viol]},
          open("zclimb-%d-%s-pow3.json" % (seed, mode), "w"))
