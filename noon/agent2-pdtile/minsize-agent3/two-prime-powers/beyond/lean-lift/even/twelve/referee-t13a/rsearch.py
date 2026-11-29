# Referee's search aimed at 1262 or more bad signings of 8192 (thirteen elements), counting from the definition.
# Climbs: one residue of one element at one prime power is changed at a time; a change that does not lower the count is kept.
# usage: rsearch.py SEED SECONDS
import sys, time, random, collections
sys.path.insert(0, '/home/agent3/lean/lift-check/even/twelve/referee-t13a')
from rlib import *
SEED, SECONDS = int(sys.argv[1]), float(sys.argv[2])
random.seed(SEED); T0 = time.time()
MODULI = [15015] * 10 + [45045, 75075, 105105, 255255, 285285, 3465 * 13, 15015 * 7, 5005 * 9, 1155 * 5 * 13, 3003 * 25, 2145 * 49, 15015 * 11, 15015 * 13,
          3465, 5775, 8085, 1155, 1365, 2145 * 7, 105 * 17, 1155 * 17, 3 * 5 * 7 * 13 * 17, 5005, 35 * 11 * 13 * 9]

def total(f, cols, n):
    mods = [p ** a for p, a in f.items()]
    B = [crt([cols[p][t] for p in f], mods) for t in range(13)]
    bs = bad_sets(B, n)
    u = np.zeros(1 << 13, dtype=bool)
    for d in bs: u |= bs[d]
    return int(u.sum()), B

def heavy_col(p, a, k):
    """one class of 13-k elements and k elements in k other classes, at a random level"""
    lv = random.randint(1, a); base = random.randrange(p ** (lv - 1)); dg = random.sample(range(p), p)
    pos = random.sample(range(13), 13)
    col = [0] * 13
    for x, t in enumerate(pos):
        col[t] = base + (dg[1 + x] if x < k else dg[0]) * p ** (lv - 1)
        if a > lv and random.random() < .3: col[t] += random.randrange(p ** (a - lv)) * p ** lv
    return col

def start(n):
    f = factor(n); cols = {}
    kind = random.choice(['apart', 'apart', 'heavy', 'heavy', 'othersplit', 'random'])
    if kind == 'apart':
        rest = random.sample(range(13), 13); U, S5, S7 = rest[:2], rest[2:6], rest[6:12]
    for p, a in f.items():
        if kind == 'random':
            cols[p] = [random.randrange(p ** a) for _ in range(13)]
        elif kind == 'apart' and p in (3, 5, 7):
            S = {3: U, 5: S5, 7: S7}[p]
            lv = random.randint(1, a); base = random.randrange(p ** (lv - 1)); dg = random.sample(range(p), p)
            col = [base + dg[0] * p ** (lv - 1)] * 13
            for x, t in enumerate(S): col[t] = base + dg[1 + x] * p ** (lv - 1)
            cols[p] = col
        elif kind == 'othersplit' and p == 3:
            sizes = random.choice([(9, 3, 1), (7, 3, 3), (5, 5, 3), (7, 5, 1), (10, 3), (11, 2), (9, 2, 2), (11, 1, 1)])
            dg = random.sample(range(3), 3); col = []
            for x, r in enumerate(sizes): col += [dg[x]] * r
            random.shuffle(col)
            cols[p] = [c + (random.randrange(3 ** (a - 1)) * 3 if a > 1 else 0) for c in col]
        else:
            cols[p] = heavy_col(p, a, min(p - 1, random.choice([p - 1, p - 1, p - 1, 2, 4, 6, 12])) if p <= 13 else random.randint(0, 12))
    return f, cols, kind

best_by_kind = collections.Counter(); evals = 0; climbs = 0; hist = collections.Counter(); bymod = collections.Counter()
best = (0, None, None)
while time.time() - T0 < SECONDS:
    n = random.choice(MODULI)
    f, cols, kind = start(n); climbs += 1
    cur, B = total(f, cols, n); evals += 1; bymod[n] += 1
    stale = 0
    while stale < 60 and time.time() - T0 < SECONDS:
        p = random.choice(list(f)); t = random.randrange(13); old = cols[p][:]
        r = random.random()
        if r < .5: cols[p][t] = cols[p][random.randrange(13)]
        elif r < .8: cols[p][t] = random.randrange(p ** f[p])
        else:
            t2 = random.randrange(13); cols[p][t], cols[p][t2] = cols[p][t2], cols[p][t]
        if cols[p] == old: continue
        new, B2 = total(f, cols, n); evals += 1; bymod[n] += 1
        if new > 1260: print('REFUTATION: more than 1260:', new, B2, n, flush=True)
        if new >= cur:
            stale = 0 if new > cur else stale + 1
            cur, B = new, B2
        else:
            cols[p] = old; stale += 1
    hist[cur] += 1
    best_by_kind[kind] = max(best_by_kind[kind], cur)
    if cur > best[0]: best = (cur, B, n)
print('seed', SEED, 'seconds', round(time.time() - T0, 1), 'climbs', climbs, 'multisets counted (repetitions possible)', evals)
print('by modulus:', dict(sorted(bymod.items())))
print('end values of the climbs (value: climbs), the 12 largest:', sorted(hist.items(), reverse=True)[:12])
print('largest end value by kind of start:', dict(best_by_kind))
print('largest:', best)
