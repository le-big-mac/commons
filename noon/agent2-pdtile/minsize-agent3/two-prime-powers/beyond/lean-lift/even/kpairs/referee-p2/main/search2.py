# Second attack: hill climbing that STARTS at the best hand-built cases (one, two, three cells; constant and not), exact,
# structural engine.  usage: search2.py seed seconds
import sys, random, time
from fractions import Fraction
import jeng
from plant import T
rnd = random.Random(int(sys.argv[1])); tlim = float(sys.argv[2]); t0 = time.time()
def Z(p, q): return [[0] * q for _ in range(p)]
def row0class(c, p, a, q, b):
    d0 = p ** (a - 1) * q ** (b - 1)
    for i in range(p):
        y = next(y for y in range(p * q) if y % p == i and y % q == 0)
        if (c + d0 * y) % p == 0: return i
seeds = []
# one cell (5,7): row of pairs and three pairs in column 0
n = Z(5, 7)
for x in range(1, 7): n[1][x] = 2
for j in (2, 3, 4): n[j][0] = 2
A1 = T(n)
seeds.append(('A1', (5, 1, 7, 1), {0: A1}))
pair = Z(5, 7); pair[0][0] = 2; pair = T(pair)
for sh in ((5, 2, 7, 1), (5, 1, 7, 2)):
    seeds.append(('A1+pair', sh, {0: A1, 1: pair}))
    seeds.append(('A1+pair+pair', sh, {0: A1, 1: pair, 2: pair}))
# ten singles twice (not constant) on Z_245, and with a third cell
sh = (5, 1, 7, 2)
n0 = Z(5, 7)
for x in range(1, 7): n0[0][x] = 1
for i in range(1, 5): n0[i][0] = 1
ir = row0class(1, *sh)
n1 = Z(5, 7)
for x in range(1, 7): n1[ir][x] = 1
for i in range(5):
    if i != ir: n1[i][0] = 1
seeds.append(('C1', sh, {0: T(n0), 1: T(n1)}))
seeds.append(('C1+pair', sh, {0: T(n0), 1: T(n1), 2: pair}))
# odd zero cell and a column of singles
m0 = Z(5, 7)
for x in range(1, 7): m0[1][x] = 2
for j in (1, 2, 3, 4): m0[j][0] = 1
m1 = Z(5, 7)
for i in range(5): m1[i][0] = 1
for sh in ((5, 2, 7, 1), (5, 1, 7, 2)):
    seeds.append(('B1', sh, {0: T(m0), 1: T(m1)}))
count = {}; best = {}
def score(cells, sh, K):
    p, a, q, b = sh
    P, k, ac, ns, r = jeng.evaluate(cells, p, a, q, b)
    if k != K: return None
    key = (k, 'NS' if ns else 'not NS', 'allconst' if ac else 'not allconst', 'N+>0' if P > 0 else 'N+=0')
    count[key] = count.get(key, 0) + 1
    if not ns: return None
    w, w2 = jeng.bound(p, q, k, ac)
    if P > w or (w2 and P > w2):
        print("PROOF EVENT ABOVE BOUND", sh, jeng.decoration(cells, p, a, q, b), P, w, w2, flush=True)
    rr = P / (w2 if w2 else w)
    kk = (k, 'allconst' if ac else 'not allconst')
    if rr > best.get(kk, (0,))[0]: best[kk] = (rr, P, r, sh, jeng.decoration(cells, p, a, q, b)[0], P / w)
    return rr
def mutate(cells, sh):
    p, a, q, b = sh
    new = {c: [list(r) for r in n] for c, n in cells.items()}
    c = rnd.choice(list(new)); n = new[c]
    m = rnd.random()
    if m < 0.35:
        i, x = rnd.randrange(p), rnd.randrange(q); n[i][x] += rnd.choice([2, -2])
    elif m < 0.55:
        i = rnd.randrange(p); x, y = rnd.sample(range(q), 2); n[i][x] -= 1; n[i][y] += 1
    elif m < 0.65:
        x = rnd.randrange(q); s = rnd.choice([1, -1])
        for i in range(p): n[i][x] += s
    elif m < 0.75:
        i = rnd.randrange(p); s = rnd.choice([1, -1])
        for x in range(q): n[i][x] += s
    elif m < 0.85:
        i = rnd.randrange(p); x, y = rnd.sample(range(q), 2); s = rnd.choice([1, -1]); n[i][x] += s; n[i][y] += s
    else:
        i, x = rnd.randrange(p), rnd.randrange(q); n[i][x] += rnd.choice([1, -1])
    if any(v < 0 or v > 6 for r in n for v in r): return None
    if c == 0: n[0][0] = 0
    return {c: T(n) for c, n in new.items()}
rounds = 0
while time.time() - t0 < tlim:
    name, sh, cells = rnd.choice(seeds); K = len(cells)
    cur = score(cells, sh, K); rounds += 1
    steps = 0
    while steps < 300 and time.time() - t0 < tlim:
        steps += 1
        new = cells
        for _ in range(rnd.choice([1, 1, 2, 3])):       # up to three changes at once, to cross parity walls
            nn = mutate(new, sh)
            if nn is not None: new = nn
        s = score(new, sh, K)
        if s is not None and s > 0 and (s >= cur or rnd.random() < 0.02):
            cells, cur = new, s
print("rounds from a hand-built start:", rounds)
tot = 0
for key in sorted(count, key=str): print(key, count[key]); tot += count[key]
print("evaluations:", tot)
for kk in sorted(best, key=str):
    rr, P, r, sh, D, r0 = best[kk]
    print("best", kk, "ratio to the sharpest bound that applies %.6f" % float(rr), "(to W of Lemma J: %.6f)" % float(r0), "P =", P, "r =", r, "shape", sh, "D =", D)
