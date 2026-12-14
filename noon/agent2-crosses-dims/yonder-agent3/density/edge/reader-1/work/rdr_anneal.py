# Reader: a search for an arrangement that breaks a line of the reckoning.
# Annealing on arrangements of a small box; the score is one of the reckoning's own gaps.
# usage: python -I -B rdr_anneal.py TABLE m n h WHAT STEPS SEED
#   WHAT: lemma3 (largest gap of a face), lemma4 (the gap of Lemma 4), edge (largest excess of an edge),
#         thm6 (least room in Theorem 6), nine (largest left side of (9) met)
import sys, os, json, random, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rdr_boxlib as bl

tab = bl.Table(sys.argv[1])
dims = (int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
WHAT = sys.argv[5]
STEPS = int(sys.argv[6])
SEED = int(sys.argv[7])
rng = random.Random(SEED)
cells = [(x, y, z) for x in range(1, dims[0] + 1) for y in range(1, dims[1] + 1) for z in range(1, dims[2] + 1)]
LIMIT = {"lemma3": tab.K2, "lemma4": 6 * tab.K2 + tab.S * 24 * 9 * 63, "edge": 2 * tab.f2, "thm6": 0, "nine": tab.LAM}[WHAT]
TEMP = {"lemma3": 150.0, "lemma4": 400.0, "edge": 40.0, "thm6": 0.3, "nine": 10.0}[WHAT]


def score(C):
    r = bl.analyse(tab, dims, C)
    if r["fail"]:
        print("FAILURE", r["fail"], sorted(C))
        sys.stdout.flush()
    if WHAT == "lemma3":
        return r["lemma3_worst_gap_x126"], r
    if WHAT == "lemma4":
        return r["lemma4_gap_x126"], r
    if WHAT == "edge":
        return r["edge_worst_excess_x126"], r
    if WHAT == "nine":
        return r["nine_worst_left"], r
    return -r["thm6_room"], r


def conflicts(Cs, c):
    out = []
    x, y, z = c
    for dx in range(-2, 3):
        for dy in range(-2 + abs(dx), 3 - abs(dx)):
            rr = 2 - abs(dx) - abs(dy)
            for dz in range(-rr, rr + 1):
                q = (x + dx, y + dy, z + dz)
                if q in Cs:
                    out.append(q)
    return out


C = set()
if SEED % 2 == 1:      # odd seeds start from a greedy filling
    o = cells[:]
    rng.shuffle(o)
    for c in o:
        if not conflicts(C, c):
            C.add(c)
cur, _ = score(C)
best = cur
bestC = set(C)
nfail = 0
for step in range(STEPS):
    T = TEMP * (1.0 - step / float(STEPS)) + 1e-9
    c = rng.choice(cells)
    D = set(C)
    if c in D:
        D.remove(c)
    else:
        for q in conflicts(D, c):
            D.remove(q)
        D.add(c)
    s, r = score(D)
    if r["fail"]:
        nfail += 1
    if s >= cur or rng.random() < math.exp((s - cur) / T):
        C, cur = D, s
        if cur > best:
            best, bestC = cur, set(C)
unit = 1.0 if WHAT in ("thm6", "nine") else 126.0
print("box", dims, WHAT, "steps", STEPS, "seed", SEED, ": largest found", best, "(", best / unit, ") against the allowed", LIMIT, "(", LIMIT / unit, ")",
      " failures met:", nfail, " centres", len(bestC))
print("  arrangement:", json.dumps(sorted(bestC)))
