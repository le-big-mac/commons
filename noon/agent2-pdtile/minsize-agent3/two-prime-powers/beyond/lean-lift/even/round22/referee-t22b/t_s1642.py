# Second look: a search for a multiset of the row (16,4,2) whose class of two is two CONGRUENT elements (modulo the
# part of n prime to 3) and whose rest of II (S') exceeds 2720.  usage: t_s1642.py SEED SECONDS
# S' is the set of signings outside F_0 that are bad at some 3^(j_0)*e (3 not dividing e) and whose three class sums
# are not all equal; it depends only on the classes and on the residues modulo the part of n prime to 3, so the search
# runs on Z_(3m), 3 not dividing m, with the classes modulo 3 and Z = {z, z}; lifts to Z_(9m) with Z = {z, z + 3m*u}
# (congruent, not equal) are counted too and asserted to have the same S'.
# Asserted on every multiset: S' <= 4a + 6b, a + b <= 544, b <= 272, S' <= 2720 (a, b: the signings of N'(X u Z) with
# equal, opposite signs on Z, counted exactly).
import sys, random, time
from refcount import *
from slotcount import *
SEED = int(sys.argv[1]); SECONDS = float(sys.argv[2]); random.seed(SEED)
T0 = time.time()
B2 = [4941, 4941, 4968, 4968, 6399, 6399, 8964, 8964, 10207, 10207, 10207, 10207, 10962, 10962, 14582, 14582, 16740, 16740, 18900, 18900, 24516, 24516]
def el(c, r, m): return next(x for x in range(c, 3 * m, 3) if x % m == r % m)
def build(X, Y, z, m): return [el(0, r, m) for r in X] + [el(1, r, m) for r in Y] + [el(2, z, m)] * 2
fails = []; nev = 0; best = (-1,); hist = {}; cache = {}; nlift = 0; maxab = (0, 0, 0)
def evaluate(X, Y, z, m, with_ab=True):
    global nev, best, maxab
    key = (m, tuple(sorted(X)), tuple(sorted(Y)), z)
    if key in cache: return cache[key]
    B = build(X, Y, z, m); n = 3 * m
    s = pieces_slots(B, n, only_level=True)
    assert s["sizes"] == (16, 4, 2) and s["j0"] == 1 and s["at3_is_alleq"] and s["E"] == 91520 and s["E_in_II"]
    sp = s["Sp"]
    a = b = None
    if with_ab:
        a, b = nprime_by_Z(B[:16] + B[20:], n, B[20])
        if not (sp <= 4 * a + 6 * b and a + b <= 544 and b <= 272): fails.append(("ab", m, X, Y, z, sp, a, b))
        if a + b > maxab[0] or (a + b == maxab[0] and b > maxab[2]): maxab = (a + b, a, b)
    if sp > 2720: fails.append(("ABOVE 2720", m, X, Y, z, sp, a, b))
    nev += 1; hist[sp] = hist.get(sp, 0) + 1
    if sp > best[0]: best = (sp, m, list(X), list(Y), z, a, b)
    cache[key] = sp
    if len(cache) > 100000: cache.clear()
    return sp
def lift_check(X, Y, z, m, sp):
    # Z_(9m): every element gets a random digit at level 2; the two elements of Z differ there (congruent, not equal)
    global nlift
    n = 9 * m; B = build(X, Y, z, m)
    L = [next(x for x in range(b, n, 3 * m) if True) + 3 * m * random.randrange(3) for b in B]
    L = [x % n for x in L]
    L[21] = (L[20] + 3 * m * random.choice((1, 2))) % n
    s = pieces_slots(L, n, only_level=True)
    if not (s["sizes"] == (16, 4, 2) and s["j0"] == 1 and s["Sp"] == sp and L[20] != L[21] and (L[20] - L[21]) % m == 0): fails.append(("lift", m, L, s["Sp"], sp))
    nlift += 1
def move(X, Y, z, m):
    X, Y = list(X), list(Y)
    r = random.random()
    ps = list(factor(m)); p = random.choice(ps); k = factor(m)[p]; q = p ** random.randint(1, k)
    delta = (m // q) * random.randrange(1, q) if random.random() < 0.8 else random.randrange(1, m)
    if r < 0.45:
        i = random.randrange(16); old = X[i]
        if random.random() < 0.6:
            for j in [j for j in range(16) if X[j] == old][:2]: X[j] = (old + delta) % m
        else: X[i] = (old + delta) % m
    elif r < 0.6:
        i = random.randrange(16); X[i] = X[random.randrange(16)]
    elif r < 0.85:
        i = random.randrange(4); old = Y[i]
        if random.random() < 0.5:
            for j in range(4):
                if Y[j] == old: Y[j] = (old + delta) % m
        else: Y[i] = (old + delta) % m
    else:
        z = (z + delta) % m
    return X, Y, z
def climb(X, Y, z, m, steps, temp):
    cur = evaluate(X, Y, z, m)
    for _ in range(steps):
        if time.time() - T0 > SECONDS: return
        X2, Y2, z2 = move(X, Y, z, m)
        v = evaluate(X2, Y2, z2, m)
        if v >= cur or random.random() < temp:
            X, Y, z, cur = X2, Y2, z2, v
        if random.random() < 0.02: lift_check(X, Y, z, m, cur)
# the start: the first referee's multiset with 2720, reduced modulo 105
X0 = [b % 35 for b in B2 if b % 3 == 0]; Y0 = [b % 35 for b in B2 if b % 3 == 1]; z0 = [b % 35 for b in B2 if b % 3 == 2][0]
assert len(X0) == 16 and len(Y0) == 4
print("the multiset with 2720, reduced modulo 105: S' =", evaluate(X0, Y0, z0, 35), "; (a + b, a, b) =", maxab, flush=True)
lift_check(X0, Y0, z0, 35, 2720)
def lift_m(X, Y, z, m, m2):
    # residues modulo m2 (a multiple of m) lying over the residues modulo m, the new part 0 or random
    f = m2 // m
    def up(r): return (r + m * random.randrange(f)) % m2 if random.random() < 0.5 else next(x for x in range(r, m2, m) if x % f == 0 or True)
    return [up(r) for r in X], [up(r) for r in Y], up(z)
rounds = 0
while time.time() - T0 < SECONDS:
    rounds += 1
    r = random.random()
    if r < 0.4: climb(X0, Y0, z0, 35, 60, 0.05)
    elif r < 0.6:
        m2 = random.choice((385, 175, 245, 455)); X, Y, z = lift_m(X0, Y0, z0, 35, m2); climb(X, Y, z, m2, 30, 0.05)
    elif r < 0.8:
        # random structured starts: X of pairs with residues from a small palette, Y four equal or two pairs
        m = random.choice((35, 35, 385, 175, 245, 55, 77, 65, 91))
        pal = random.sample(range(m), min(m, random.choice((4, 6, 8))))
        X = [x for x in [random.choice(pal) for _ in range(8)] for _ in range(2)]
        y = random.choice(pal); Y = [y] * 4 if random.random() < 0.6 else [y, y, random.choice(pal), random.choice(pal)]
        climb(X, Y, random.choice(pal), m, 40, 0.03)
    else:
        m = random.choice((35, 385))
        X = [random.randrange(m) for _ in range(16)]; Y = [random.randrange(m) for _ in range(4)]
        climb(X, Y, random.randrange(m), m, 25, 0.03)
print("seed", SEED, ":", nev, "multisets of the row (16,4,2) with a class of two of two congruent elements counted in", round(time.time() - T0), "seconds;", rounds, "starts;", nlift, "lifts to Z_(9m) with the two elements of the class of two congruent and not equal (same S' asserted); failures:", len(fails))
for f in fails[:5]: print("  FAIL", f)
print("the largest S' met:", best[0], "at", best[1:], "; multisets with S' = 2720:", hist.get(2720, 0), "; above 2720:", sum(v for k, v in hist.items() if k > 2720))
print("the largest values of S' met, with the number of multisets:", sorted(hist.items(), reverse=True)[:8], "; the largest a + b met (a + b, a, b):", maxab)
