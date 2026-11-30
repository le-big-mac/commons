# rf_srchmod.py P SEED SECONDS : Corollary P by search with exact counts on Z_(4849845/P), P in {3, 5, 7}:
# from the multiset with 198848 of rf_lead2.py (use P = 5); any move of one or two residues; asserted in each: count <= the text's upper end.
import sys, time, random, math
from rf_cnt import *
from rf_lib2 import *
P = int(sys.argv[1]); seed = int(sys.argv[2]); secs = float(sys.argv[3]); rng = random.Random(seed); t0 = time.time()
n = 4849845 // P; mods = [q for q in (3, 5, 7, 11, 13, 17, 19) if q != P]; C = Counter(21)
UPPER = {3: 62838, 5: 199102, 7: 234708}[P]; LOWER = {3: 62692, 5: 198828, 7: 234668}[P]; LEAD = {3: 62702, 5: 198864, 7: 234708}[P]
PIC = [36008, 42679, 64351, 68845, 159901, 254050, 260001, 408163, 479407, 508060, 561478, 612535, 734839, 750127, 756079, 757792, 769510, 833266, 836878, 878476, 879763]  # the start: the multiset with 198848 found by rf_lead2.py (modulus prime to 5)
def back(R): return [crt(r, mods) for r in R]
def move(R):
    R = [r[:] for r in R]
    for _ in range(rng.choice([1, 1, 2])):
        k = rng.randrange(len(mods))
        if rng.random() < 0.4:
            i, j = rng.sample(range(21), 2); R[i][k], R[j][k] = R[j][k], R[i][k]
        else:
            i = rng.randrange(21); R[i][k] = R[rng.randrange(21)][k] if rng.random() < 0.7 else rng.randrange(mods[k])
    return R
best = (0, None, None); ncount = 0; nstart = 0; top = {}; above_lead = 0
while time.time() - t0 < secs:
    R = [[b % q for q in mods] for b in PIC]
    for _ in range(rng.randint(0, 3)): R = move(R)
    cur = count(back(R), n, C=C)[0]; ncount += 1; nstart += 1; T = rng.choice([0, 10, 40]); stall = 0
    while time.time() - t0 < secs and stall < 300:
        R2 = move(R); B2 = back(R2); c2, least, _ = count(B2, n, C=C); ncount += 1
        assert c2 <= UPPER, ("ABOVE THE TEXT'S UPPER END", c2, B2)
        if c2 > LEAD: above_lead += 1
        top[c2] = top.get(c2, 0) + 1
        if c2 > best[0]: best = (c2, B2, least)
        if c2 >= cur or (T and rng.random() < math.exp((c2 - cur) / T)):
            stall = 0 if c2 > cur else stall + 1; R, cur = R2, c2
        else: stall += 1
print("modulus %d (4849845 without %d), seed %d: starts %d, exact counts %d in %d s; asserted in each: count <= %d (the text's upper end)" % (n, P, seed, nstart, ncount, int(time.time() - t0), UPPER))
print("  the largest count met: %d (the text's lower end: %d); counts above the referee's lead %d: %d" % (best[0], LOWER, LEAD, above_lead))
print("  its multiset:", sorted(best[1]), "; by least divisor:", best[2], "; classes:", {p: classes(best[1], p) for p in mods})
print("  the six largest counts met (count: times):", sorted(top.items(), reverse=True)[:6])
