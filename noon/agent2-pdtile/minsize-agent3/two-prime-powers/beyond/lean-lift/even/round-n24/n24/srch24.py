"""N24: a search for multisets of twenty-four elements with many signings outside "sum 0" that are bad at a divisor
prime to 3 (|N'|); N22's srch22.py with twenty-four elements.  The state is, for each prime power q of the modulus, the
residue of each element modulo q; a move changes one residue of ONE element (or of two elements): single elements, no
pairs kept.  Annealing with restarts; every value is an exact count (cnt24.nprime).
usage: srch24.py SECONDS SEED START q1,q2,...   START = random | few | best (the record's lists (6,6,4,4,4), (4^5,2,2),
(4,2^10) modulo 5, 7, 11, with random higher digits modulo 25, 49, 121, then moves) | nh (as few; a heavy multiset counts 0)
| nhbest (start ((4^5); 4) at 25 with the record's lists at 7 and 11; a heavy multiset counts 0)"""
import sys, time, random, math
import cnt24, build24
SEC = float(sys.argv[1]); SEED = int(sys.argv[2]); START = sys.argv[3]; MODS = [int(x) for x in sys.argv[4].split(',')]
rng = random.Random(SEED); n = 1
for q in MODS: n *= q
BEST = {5: (6, 6, 4, 4, 4), 7: (4, 4, 4, 4, 4, 2, 2), 11: (4,) + (2,) * 10}
def prime_of(q):
    for p in (5, 7, 11, 13, 17, 19, 23):
        if q % p == 0: return p
def start():
    lists = []
    for q in MODS:
        p = prime_of(q)
        if START in ('best', 'nhbest') and p in BEST and not (START == 'nhbest' and p == 5):
            l = build24.from_sizes(BEST[p], p, rng); lists.append([r + p * rng.randrange(q // p) for r in l])
        elif START == 'nhbest' and q == 25:
            l = [5 * t for t in range(5) for _ in range(4)] + [1 + 5 * 2] * 4; rng.shuffle(l); lists.append(l)
        elif START in ('few', 'nh'):
            k = rng.randint(min(q, 5), min(q, 13)); cl = [rng.randrange(q) for _ in range(k)]
            lists.append([rng.choice(cl) for _ in range(24)])
        else: lists.append([rng.randrange(q) for _ in range(24)])
    return lists
def heavy(B):
    i = 1
    while n % 5 ** i == 0:
        c = {}
        for x in B: c[x % 5 ** i] = c.get(x % 5 ** i, 0) + 1
        if len(c) > 1: return len(c) == 5 and all(v % 2 == 0 for v in c.values())
        i += 1
    return False
def value(lists):
    B, _n = build24.build(lists, MODS)
    if START in ('nh', 'nhbest') and heavy(B): return 0, B
    return cnt24.nprime(B, n), B
t0 = time.time(); best = (-1, None); evals = 0; runs = 0; pairs_best = None
while time.time() - t0 < SEC:
    cur = start(); v, B = value(cur); evals += 1; runs += 1; T = max(50.0, v / 20); stall = 0
    if v > best[0]: best = (v, B); print('%.0f s  run %d  eval %d  value %d (a start)  n = %d  B = %s' % (time.time() - t0, runs, evals, v, n, B), flush=True)
    while time.time() - t0 < SEC and stall < 300:
        new = [l[:] for l in cur]
        for _ in range(rng.choice((1, 1, 2))):
            k = rng.randrange(len(MODS)); t = rng.randrange(24)
            if rng.random() < 0.5: new[k][t] = rng.randrange(MODS[k])
            else: new[k][t] = new[k][rng.randrange(24)]          # join the class of another element
        w, B2 = value(new); evals += 1
        if w >= v or rng.random() < math.exp((w - v) / T):
            if w > v: stall = 0
            cur, v, B = new, w, B2
        else: stall += 1
        T = max(1.0, T * 0.995)
        if v > best[0]:
            best = (v, B); print('%.0f s  run %d  eval %d  value %d  n = %d  B = %s' % (time.time() - t0, runs, evals, v, n, B), flush=True)
B = best[1]; ispairs = all(B.count(x) % 2 == 0 for x in B)
print('END  modulus %d  start %s  seed %d  seconds %.0f  runs %d  exact counts %d  largest value %d  all elements in pairs: %s  B = %s' % (n, START, SEED, time.time() - t0, runs, evals, best[0], ispairs, B))
