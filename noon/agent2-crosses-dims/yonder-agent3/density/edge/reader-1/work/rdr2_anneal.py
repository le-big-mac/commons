# Reader, second look: a search for an arrangement that breaks a line of the reckoning of width Wd.
# usage: python -I -B rdr2_anneal.py TABLE WD m n h WHAT STEPS SEED
import sys, os, json, random, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rdr2_boxlib as bl
tab = bl.Table(sys.argv[1], int(sys.argv[2]))
dims = (int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))
WHAT = sys.argv[6]; STEPS = int(sys.argv[7]); SEED = int(sys.argv[8])
rng = random.Random(SEED)
cells = [(x, y, z) for x in range(1, dims[0] + 1) for y in range(1, dims[1] + 1) for z in range(1, dims[2] + 1)]
S = tab.S
LIMIT = {"lemma3": tab.K2, "lemma4": 6 * tab.K2 + S * 24 * 9 * 63, "edge": tab.rng2, "ten": 0, "nine": tab.LAM, "cuts": 8 * tab.W * tab.g2, "near": S * 8 * 504}[WHAT]
TEMP = {"lemma3": 0.6, "lemma4": 3.0, "edge": 0.3, "ten": 3.0, "nine": 0.05, "cuts": 0.5, "near": 0.5}[WHAT] * 63 * S

def score(C):
    r = bl.analyse(tab, dims, C)
    if r["fail"]:
        print("FAILURE", r["fail"], sorted(C)); sys.stdout.flush()
    if WHAT == "lemma3": return r["lemma3_gap_S63"], r
    if WHAT == "lemma4": return r["lemma4_gap_S63"], r
    if WHAT == "edge": return r["edge_excess_S63"], r
    if WHAT == "nine": return r["nine_worst_left"], r
    if WHAT == "cuts": return r["single"]["cuts"], r
    if WHAT == "near": return S * r["single"]["near"], r
    return -r["room10"] * 63 * S, r

def conflicts(Cs, c):
    out = []; x, y, z = c
    for dx in range(-2, 3):
        for dy in range(-2 + abs(dx), 3 - abs(dx)):
            rr = 2 - abs(dx) - abs(dy)
            for dz in range(-rr, rr + 1):
                q = (x + dx, y + dy, z + dz)
                if q in Cs: out.append(q)
    return out

C = set()
if SEED % 2 == 1:
    o = cells[:]; rng.shuffle(o)
    for c in o:
        if not conflicts(C, c): C.add(c)
cur, _ = score(C); best = cur; bestC = set(C); nfail = 0
for step in range(STEPS):
    T = TEMP * (1.0 - step / float(STEPS)) + 1e-9
    c = rng.choice(cells); D = set(C)
    if c in D: D.remove(c)
    else:
        for q in conflicts(D, c): D.remove(q)
        D.add(c)
    s, r = score(D)
    if r["fail"]: nfail += 1
    if s >= cur or rng.random() < math.exp((s - cur) / T):
        C, cur = D, s
        if cur > best: best, bestC = cur, set(C)
print("width", tab.WD, "box", dims, WHAT, "steps", STEPS, "seed", SEED, ": largest found", best / (63.0 * S), "against the allowed", LIMIT / (63.0 * S), " failures met:", nfail, " centres", len(bestC))
print("  arrangement:", json.dumps(sorted(bestC)))
