# OUTSIDE THE CLAIM (the text does not claim the prime 3): the same search with 3 as one of the two primes.
# Attack on the constants of Lemma J (ii) and J': hill climbing for a large P(N+)/bound under NS(p, a), exact, with the
# structural engine (cells independent; no list of signings).  usage: search.py K seed seconds
import sys, random, time
from fractions import Fraction
import jeng
from plant import planted_cell, T
K = int(sys.argv[1]); rnd = random.Random(int(sys.argv[2])); tlim = float(sys.argv[3]); t0 = time.time()
if K == 1:
    shapes = [(3, 1, 5, 1), (3, 1, 7, 1), (5, 1, 3, 1), (7, 1, 3, 1)]
else:
    shapes = [(3, 2, 5, 1), (3, 1, 5, 2), (5, 1, 3, 2), (5, 2, 3, 1), (3, 2, 7, 1), (3, 1, 7, 2)]
count = {}; best = {}
def score(cells, sh):
    p, a, q, b = sh
    P, k, ac, ns, r = jeng.evaluate(cells, p, a, q, b)
    if k != K: return None
    key = (sh, 'NS' if ns else 'not NS', 'allconst' if ac else 'not allconst', 'N+>0' if P > 0 else 'N+=0')
    count[key] = count.get(key, 0) + 1
    if not ns: return None
    w, w2 = jeng.bound(p, q, k, ac)
    if P > w or (w2 and P > w2):
        print("PROOF EVENT ABOVE BOUND", sh, jeng.decoration(cells, p, a, q, b), P, w, w2, flush=True)
    ww = w2 if w2 else w
    rr = P / ww
    for kk in ((sh, ac), ('any', ac)):
        if rr > best.get(kk, (0,))[0]:
            best[kk] = (rr, P, r, sh, jeng.decoration(cells, p, a, q, b)[0], P / w)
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
    elif m < 0.93:
        i, x = rnd.randrange(p), rnd.randrange(q); n[i][x] += rnd.choice([1, -1])
    else:
        x = rnd.randrange(q); s = rnd.choice([2, -2])
        for i in range(p): n[i][x] += s
    if any(v < 0 or v > 4 for r in n for v in r): return None
    if c == 0: n[0][0] = 0
    return {c: T(n) for c, n in new.items()}
starts = 0
while time.time() - t0 < tlim:
    sh = rnd.choice(shapes); p, a, q, b = sh
    d0 = p ** (a - 1) * q ** (b - 1)
    cells = {0: planted_cell(rnd, p, q, True)}
    for c in (rnd.sample(range(1, d0), K - 1) if K > 1 else []): cells[c] = planted_cell(rnd, p, q, False)
    cur = score(cells, sh)
    if cur is None or cur == 0:
        continue
    starts += 1
    stale = 0
    while stale < 400 and time.time() - t0 < tlim:
        new = mutate(cells, sh)
        if new is None: continue
        s = score(new, sh)
        if s is not None and (s > cur or (s == cur and rnd.random() < 0.3)):
            if s > cur: stale = 0
            cells, cur = new, s
        else: stale += 1
print("K =", K, "starts with a positive NS case:", starts)
tot = 0
for key in sorted(count, key=str): print(key, count[key]); tot += count[key]
print("evaluations with k = K:", tot)
for kk in sorted(best, key=str):
    rr, P, r, sh, D, r0 = best[kk]
    print("best", kk, "ratio to the sharpest bound that applies %.6f" % float(rr), "(to W of Lemma J: %.6f)" % float(r0), "P =", P, "r =", r, "D =", D)
