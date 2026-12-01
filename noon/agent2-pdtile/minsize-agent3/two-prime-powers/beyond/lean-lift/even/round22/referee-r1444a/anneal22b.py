# Referee, second look: a short climb among eleven pairs on Z_8505 with first split (14,4,4), from the planner's
# multiset and from a start under (6,6,4,4,2) at 5; every multiset through row22chk.check (all 2^22 signings).
# Searched: more than 131324 bad signings outside "sum 0" (Theorem R1444+ (b)); more than 836930 in all.
# usage: anneal22b.py SEED SECONDS
import sys, time, random, math
from zz14lib import *
from row22chk import check

seed = int(sys.argv[1]); budget = float(sys.argv[2])
random.seed(seed); t0 = time.time()
n = 8505
PL = [15, 873, 2967, 3873, 5701, 5701, 6279, 6549, 7512, 8291, 8291]
def parts(x):
    return [x % 243, x % 5, x % 7]
def crt(c):
    x = 0
    for r, q in zip(c, (243, 5, 7)):
        m = n // q
        x += r * m * pow(m, -1, q)
    return x % n
nev = 0; fails = 0; best = None; over = 0
def ev(state):
    global nev, fails, best, over
    B = []
    for c in state:
        B += [crt(c)] * 2
    if split3(B, n)[1] != (14, 4, 4):
        return None
    r = check(B, n, "pairs")
    nev += 1
    if r["fails"]:
        fails += 1; print("FAIL", r, sorted(B), flush=True)
    if r["outsideF0"] > 131324:
        over += 1; print("ABOVE 131324", r, sorted(B), flush=True)
    if best is None or r["outsideF0"] > best[0]:
        best = (r["outsideF0"], r["bad"], r["III_outside_F0_N"], r["Sprime"], r["Sprime_outside_N"], r["Nprime"], r["ZC"], sorted(B))
    return r["outsideF0"]
while time.time() - t0 < budget:
    state = [parts(x) for x in PL]
    if random.random() < 0.5:
        # another structure of 5: move the two classes of four apart
        for c in state:
            if random.random() < 0.3:
                c[1] = random.randrange(5)
    cur = ev(state)
    if cur is None:
        continue
    for step in range(40):
        if time.time() - t0 > budget:
            break
        T = 200.0 * (1 - step / 40) + 10
        new = [list(c) for c in state]
        a = random.randrange(11); i = random.choice((0, 1, 1, 2, 2))
        if i == 0:
            md = random.choice((3, 9, 27))
            new[a][0] = (new[a][0] % md + md * random.randrange(243 // md)) % 243
        else:
            new[a][i] = new[random.randrange(11)][i] if random.random() < 0.6 else random.randrange((243, 5, 7)[i])
        v = ev(new)
        if v is None:
            continue
        if v >= cur or random.random() < math.exp((v - cur) / T):
            state, cur = new, v
print("seed", seed, "seconds", round(time.time() - t0), "; multisets of the row counted:", nev, "; failures:", fails, "; above 131324:", over)
print("largest row (outside F_0, bad signings, III outside F_0 and N', |S'|, |S' outside N'(B)|, |N'(B)|, |Z(C)|, multiset):", best)
