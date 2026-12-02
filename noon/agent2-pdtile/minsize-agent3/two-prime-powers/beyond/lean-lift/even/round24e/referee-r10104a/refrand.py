# Referee: random and forced pairs of classes of ten; the set Pi from the definition over all 1024 x 1024 pairs;
# every assertion of refcase.analyse (the lemma's case number, 11780, Lemma A1010+, the steps of the proofs, the referee's numbers).
import sys, time
import numpy as np
from refcase import analyse
from refbuilt_tools import crt

COMP = {10: [((6,2,2), 8), ((4,4,2), 3), ((7,3), 3), ((4,3,3), 3), ((8,2), 2), ((5,5), 2), ((6,4), 2), ((5,3,2), 1), ((8,1,1), 1),
             ((6,3,1), 1), ((5,4,1), 1), ((9,1), 1), ((7,2,1), 1)],
        6: [((2,2,2), 6), ((3,3), 3), ((4,2), 3), ((4,1,1), 2), ((5,1), 1), ((3,2,1), 1)],
        4: [((2,2), 3), ((2,1,1), 1), ((3,1), 1)], 3: [((1,1,1), 3), ((2,1), 1)], 2: [((1,1), 1)],
        8: [((4,4), 1), ((6,2), 1), ((4,2,2), 2), ((5,3), 1), ((3,3,2), 1)], 7: [((4,3), 1), ((5,2), 1), ((3,2,2), 1), ((3,3,1), 1)],
        5: [((3,2), 1), ((3,1,1), 2), ((4,1), 1), ((2,2,1), 1)], 9: [((3,3,3), 1), ((6,3), 1), ((5,4), 1)]}

def tree(rng, size, level, K, force=None, pnone=0.35):
    if size == 1 or level > K: return [0] * size
    if force is None and rng.random() < (pnone if size > 2 else 0.8): return [0] * size
    t = level
    while t <= K and force is None and rng.random() < 0.35: t += 1
    if t > K: return [0] * size
    if force is not None: comp = force
    else:
        opts = COMP[size]; w = np.array([x[1] for x in opts], dtype=float)
        comp = opts[int(rng.choice(len(opts), p=w / w.sum()))][0]
    dg = [int(x) for x in rng.permutation(3)[:len(comp)]]
    out = []
    for part, g in zip(comp, dg):
        out += [g * 3**(t - 1) + s for s in tree(rng, part, t + 1, K, pnone=pnone)]
    return out

def resid(rng, q, bal_ok):
    m = rng.random()
    if q % 5 == 0 and bal_ok and m < 0.45:
        base = [0,0,1,1,2,2,3,3,4,4]
        if rng.random() < 0.3: base = [int(x) for x in rng.permutation(base)]
        mult = 1 if q == 5 else (int(rng.choice([1, 5, 7, 11])) if q in (35, 55) else 1)
        r = [(b * mult) % q for b in base] if q == 5 else None
        if q == 5: return r
        if q == 25: return [b + 5 * int(rng.integers(0, 5)) * int(rng.random() < 0.3) for b in base]
    if m < 0.6: return [0] * 10
    if m < 0.8:
        a = int(rng.integers(1, q)); pr = float(rng.choice([0.15, 0.3, 0.5]))
        return [a if rng.random() < pr else 0 for _ in range(10)]
    if m < 0.9:
        vals = [int(rng.integers(0, q)) for _ in range(5)]
        return [vals[i // 2] for i in range(10)]
    return [int(x) for x in rng.integers(0, q, size=10)]

def make(rng, K, qs, forceX=None, forceY=None, later=False):
    X3 = tree(rng, 10, 1, K, force=forceX, pnone=0.3)
    lv = 1
    if later:
        lv = int(rng.integers(2, max(3, K)))
    Y3 = tree(rng, 10, lv, K, force=forceY, pnone=0.3)
    mods = [3**K] + qs
    cx = [X3] + [resid(rng, q, False) if rng.random() < 0.7 else resid(rng, q, True) for q in qs]
    cy = [Y3] + [resid(rng, q, True) for q in qs]
    X = [crt([c[i] for c in cx], mods) for i in range(10)]
    Y = [crt([c[i] for c in cy], mods) for i in range(10)]
    n = 1
    for m in mods: n *= m
    return X, Y, n

FAMS = {
  "pure3": [(K, []) for K in (2, 3, 4, 5, 6)],
  "five": [(K, [5]) for K in (2, 3, 4, 5)],
  "seven": [(K, [7]) for K in (2, 3, 4, 5)],
  "eleven": [(K, [11]) for K in (2, 3, 4)],
  "thirteen": [(K, [13]) for K in (2, 3, 4)],
  "twentyfive": [(K, [25]) for K in (2, 3, 4)],
  "fiveseven": [(K, [5, 7]) for K in (3, 4, 5)],
  "fiveeleven": [(K, [5, 11]) for K in (3, 4)],
  "fivethirteen": [(K, [5, 13]) for K in (3, 4)],
  "fivesevenel": [(K, [5, 7, 11]) for K in (4, 5)],
}
TOPY = [(6,2,2), (6,2,2), (4,3,3), (4,4,2), (7,3), (5,5), (8,2)]

def run(fam, mode, seed, secs, stats):
    rng = np.random.default_rng(seed); t0 = time.time(); cnt = 0
    while time.time() - t0 < secs:
        K, qs = FAMS[fam][int(rng.integers(0, len(FAMS[fam])))]
        if mode == "free": X, Y, n = make(rng, K, qs)
        elif mode == "top":
            if K < 3: continue
            X, Y, n = make(rng, K, qs, forceX=(6,2,2), forceY=TOPY[int(rng.integers(0, len(TOPY)))], later=True)
        elif mode == "first":
            if K < 3: continue
            fx = [(7,3), (4,4,2), (4,3,3), (8,2), (5,5)][int(rng.integers(0, 5))]
            X, Y, n = make(rng, K, qs, forceX=fx, forceY=(6,2,2) if rng.random() < 0.6 else None, later=True)
        r = analyse(X, Y, n); cnt += 1
        key = (r["case"], "N'(Y) not empty" if r["npY"] else "N'(Y) empty")
        s = stats.setdefault(key, [0, -1, None, None, None])
        s[0] += 1
        if r["tot"] > s[1]: s[1:] = [r["tot"], r["num"], r["plus"], r["mine"]]
        g = stats.setdefault("partners", {})
        for q in r.get("partners_b", []):
            ck = r["case"].split(" Y=")[0]
            g[ck] = max(g.get(ck, 0), q)
        mk = stats.setdefault("modkinds", {}); kk = (fam, mode); mk[kk] = mk.get(kk, 0) + 1
    return cnt

if __name__ == "__main__":
    seed = int(sys.argv[1]); secs = float(sys.argv[2]); fams = sys.argv[3].split(","); modes = sys.argv[4].split(",")
    stats = {}; total = 0
    for fam in fams:
        for mode in modes:
            c = run(fam, mode, seed, secs, stats); total += c
            print(f"family {fam}, mode {mode}, seed {seed}: {c} pairs analysed, every assertion held", flush=True)
    print("TOTAL pairs:", total)
    print("| case | N'(Y) | pairs | largest |Pi| met | the text's number of the case | A1010+ | referee's number |")
    for key in sorted(k for k in stats if isinstance(k, tuple)):
        s = stats[key]
        print(f"| {key[0]} | {key[1]} | {s[0]} | {s[1]} | {s[2]} | {s[3]} | {s[4]} |" + (" MET" if s[1] == s[2] and s[1] > 0 else ""))
    print("largest number of partners of one signing of N'(Y) in step (b), by case:", stats.get("partners"))
    print("pairs by (family, mode):", stats.get("modkinds"))
