# rf_srch.py MODE SEED SECONDS : a search by exact counts on Z_4849845 against Theorem O.
# MODE c133: from Proposition X's multiset and from random multisets with its three structures; the moves keep the class
#            sizes modulo 3, 5, 7 (swap two elements' residues there, or change a residue modulo 11, 13, 17, 19).
# MODE o3o : the same with another structure modulo 7 (asserts 244960; reports the lead's 244880).
# MODE out : any move; every multiset of the setting M is refused; asserts 245760 and the numbers of the cases.
import sys, time, random, math
from rf_cnt import *
from rf_lib2 import *
mode = sys.argv[1]; seed = int(sys.argv[2]); secs = float(sys.argv[3]); rng = random.Random(seed); t0 = time.time()
n = 4849845; mods = [3, 5, 7, 11, 13, 17, 19]; C = Counter(21)
X = [166335, 553770, 1708245, 2066064, 2294580, 2321550, 2325750, 2339337, 2545725, 2589795, 2605845, 2722720, 2802660, 2858856, 3061065, 3174930, 3403400, 3585945, 3682680, 4117113, 4500435]
PIC = [2722720, 2858856, 2339337, 4117113, 2066064, 218505, 3403400, 3680250, 2802660, 166335, 4500435, 2545725, 3174930, 1708245, 3061065, 2605845, 553770, 2321550, 2325750, 2589795, 3585945]
BOUND = {'O1': 215998, 'O2': 239762, 'O3o': 244960, 'O3c': 245760, 'M': 248462}
def res(B): return [[b % q for q in mods] for b in B]
def back(R): return [crt(r, mods) for r in R]
def cnt(B):
    c, least, _ = count(B, n, C=C); return c
def move(R, free):
    R = [r[:] for r in R]
    for _ in range(rng.choice([1, 1, 2])):
        k = rng.choice(free)
        if k <= 2 and mode != 'out':
            i, j = rng.sample(range(21), 2); R[i][k], R[j][k] = R[j][k], R[i][k]
        else:
            i = rng.randrange(21); R[i][k] = R[rng.randrange(21)][k] if rng.random() < 0.7 else rng.randrange(mods[k])
    return R
def start():
    if mode == 'c133': 
        R = res(X)
    elif mode == 'o3o':
        R = res(PIC)   # spoil the structure at 7: put four of the class of fifteen into the class of one single element
        big = max(set(r[2] for r in R), key=lambda v: sum(r[2] == v for r in R)); single = [r[2] for r in R if r[2] != big]
        tgt = rng.choice(single); k = rng.choice([4, 4, 2, 6, 3])
        for i in rng.sample([i for i in range(21) if R[i][2] == big], k): R[i][2] = tgt
    else:
        R = res(rng.choice([X, PIC]))
    for _ in range(rng.randint(0, 6)): R = move(R, [0, 1, 2, 3, 4, 5, 6])
    return R
best_all = {}; ncount = 0; nstart = 0; lead_fail = 0; counts_top = {}
while time.time() - t0 < secs:
    R = start(); B = back(R); case = classify(B, n)[0]
    if mode == 'c133' and case != 'O3c': continue
    if mode == 'o3o' and case != 'O3o': continue
    if mode == 'out' and case == 'M': continue
    cur = cnt(B); ncount += 1; nstart += 1; T = rng.choice([0, 20, 60]); stall = 0
    while time.time() - t0 < secs and stall < 400:
        R2 = move(R, [0, 1, 2, 3, 4, 5, 6] if mode != 'c133' or rng.random() < 0.5 else [3, 4, 5, 6]); B2 = back(R2); case2 = classify(B2, n)[0]
        if mode == 'c133' and case2 != 'O3c': continue
        if mode == 'o3o' and case2 != 'O3o': continue
        if mode == 'out' and case2 == 'M': continue
        c2 = cnt(B2); ncount += 1
        assert c2 <= BOUND[case2], ("ABOVE THE NUMBER OF ITS CASE", case2, c2, B2)
        assert c2 <= 245760, ("OUTSIDE M ABOVE 245760", c2, B2)
        if case2 == 'O3o' and c2 > 244880: lead_fail += 1
        if c2 > best_all.get(case2, (0,))[0]: best_all[case2] = (c2, B2)
        counts_top[c2] = counts_top.get(c2, 0) + 1
        if c2 >= cur or (T and rng.random() < math.exp((c2 - cur) / T)):
            stall = 0 if c2 > cur else stall + 1
            R, cur = R2, c2
        else: stall += 1
print("mode %s seed %d: starts %d, exact counts %d in %d s on Z_%d; asserted in each: count <= the number of its case (%s) and <= 245760" % (mode, seed, nstart, ncount, int(time.time() - t0), n, BOUND))
print("  the largest count met by case:", {k: v[0] for k, v in best_all.items()})
for k, v in best_all.items(): print("   ", k, v[0], sorted(v[1]), {p: classes(v[1], p) for p in mods})
print("  the eight largest counts met (count: times):", sorted(counts_top.items(), reverse=True)[:8])
print("  counts above 244880 in the case O3 with another structure of 7:", lead_fail)
