# Referee (for E): a short climb on the whole count of multisets of twenty-two elements on Z_2835 with first split
# (14,4,4) whose class of fourteen keeps the residues modulo 27 and modulo 5 of T14's multiset (so |Z(C)| = 580 is
# expected; it is counted each time), free residues modulo 7 of its seven pairs, and free classes of four
# (two pairs each, or four equal elements).  Every multiset goes through row22chk.check (Lemma III14 signing by signing).
# usage: anneal22.py SEED SECONDS
import sys, time, random, math
from zz14lib import *
from row22chk import check

seed = int(sys.argv[1]); budget = float(sys.argv[2])
random.seed(seed)
t0 = time.time()
n = 2835
T14M = [97, 127, 298, 469, 481, 500, 870]
def crt(r81, r5, r7):
    x = 0
    for r, q in ((r81, 81), (r5, 5), (r7, 7)):
        m = n // q
        x += r * m * pow(m, -1, q)
    return x % n
best = None; nev = 0; fails = 0; hist = {}
def build(state):
    c7, ya, za = state
    B = []
    for v, r7 in zip(T14M, c7):
        B += [crt(3 * (v % 27), v % 5, r7)] * 2
    for atoms in (ya, za):
        for (r81, r5, r7, mult) in atoms:
            B += [crt(r81, r5, r7)] * mult
    return B
def ev(state):
    global best, nev, fails
    r = check(build(state), n, "anneal")
    nev += 1
    if r["fails"]:
        fails += 1
        print("FAIL", r, flush=True)
    hist[r["ZC"]] = hist.get(r["ZC"], 0) + 1
    if best is None or r["outsideF0"] > best["outsideF0"]:
        best = dict(r); best["B"] = sorted(build(state))
        print("best so far", {k: best[k] for k in ("outsideF0", "E", "III_outside_F0_N", "Sprime", "Sprime_outside_N", "Nprime", "ZC", "B")}, flush=True)
    return r["outsideF0"]
def rnd_atoms(cls):
    k = random.choice((1, 2, 2))
    out = []
    r81 = cls + 3 * random.randrange(27); r5 = random.randrange(5)
    for _ in range(k):
        # two pairs start congruent modulo 405 and differ modulo 7 at most
        out.append([r81, r5, random.randrange(7), 4 // k])
    return out
while time.time() - t0 < budget:
    c7 = [v % 7 for v in T14M]
    if random.random() < 0.7:
        i, j = random.sample(range(7), 2); c7[i] = c7[j]
    ya = rnd_atoms(1); za = rnd_atoms(2)
    if random.random() < 0.7:
        # both classes of four in one class of 5
        for a in za:
            a[1] = ya[0][1]
    state = (c7, ya, za)
    cur = ev(state)
    for step in range(45):
        if time.time() - t0 > budget:
            break
        T = 300.0 * (1 - step / 45) + 20
        c7, ya, za = [list(state[0]), [list(a) for a in state[1]], [list(a) for a in state[2]]]
        r = random.random()
        if r < 0.25:
            c7[random.randrange(7)] = random.randrange(7)
        else:
            atoms = ya if random.random() < 0.5 else za
            a = random.choice(atoms)
            k = random.choice((0, 1, 1, 2, 2))
            if k == 0:
                a[0] = a[0] % 3 + 3 * random.randrange(27)
                if len(atoms) == 2 and random.random() < 0.6:
                    a[0] = atoms[0][0] if a is atoms[1] else atoms[1][0]
            elif k == 1:
                a[1] = random.randrange(5)
            else:
                a[2] = random.choice(c7) if random.random() < 0.5 else random.randrange(7)
        new = (c7, ya, za)
        v = ev(new)
        if v >= cur or random.random() < math.exp((v - cur) / T):
            state, cur = new, v
print("seed", seed, "multisets", nev, "failures", fails, "seconds", round(time.time() - t0), "; |Z(C)| met:", sorted(hist.items()))
print("BEST", best)
