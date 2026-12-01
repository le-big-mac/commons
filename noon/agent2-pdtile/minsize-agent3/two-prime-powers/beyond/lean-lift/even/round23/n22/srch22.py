"""N22: a search for multisets of twenty-two elements with many signings outside "sum 0" that are bad at a divisor
prime to 3 (|N'|).  The state is, for each prime power q of the modulus, the residue of each element modulo q; a move
changes one residue of one element, or of two; annealing, with restarts.  Every value is an exact count (cnt22.nprime).
usage: srch22.py SECONDS SEED START q1,q2,...     START = random | paired | few | best (the structures of the text, then moves)
| fix10 | fix8 | fix4 (the residues modulo 7 held at (10,2^6), (8,4,2^5), (4,4,4,4,2,2,2); added after the runs A, B, C)
| nh | nhbest (the value of a heavy multiset is taken as 0; nhbest starts from ((4,4,4,4,4); 2) at 25; added later still)"""
import sys, time, random, math
import cnt22, build22
SEC = float(sys.argv[1]); SEED = int(sys.argv[2]); START = sys.argv[3]; MODS = [int(x) for x in sys.argv[4].split(',')]
rng = random.Random(SEED); n = 1
for q in MODS: n *= q
FIX7 = {'fix10': (10, 2, 2, 2, 2, 2, 2), 'fix8': (8, 4, 2, 2, 2, 2, 2), 'fix4': (4, 4, 4, 4, 2, 2, 2)}      # added after the runs A, B, C
MOVABLE = [k for k in range(len(MODS)) if not (START in FIX7 and MODS[k] == 7)]
def start():
    if START == 'best':
        lists = []
        for q in MODS:
            if q == 5: lists.append(build22.from_sizes((6, 4, 4, 4, 4), 5, rng))
            elif q == 7: lists.append(build22.from_sizes((4, 4, 4, 4, 2, 2, 2), 7, rng))
            elif q == 11: lists.append(build22.from_sizes((2,) * 11, 11, rng))
            else: lists.append([rng.randrange(q) for _ in range(22)])
        return lists
    if START == 'paired':
        lists = []
        for q in MODS:
            l = [rng.randrange(q) for _ in range(11)]; lists.append([l[t // 2] for t in range(22)])
        return lists
    if START == 'few':       # few classes modulo each prime power: residues from a small set
        lists = []
        for q in MODS:
            k = rng.randint(min(q, 5), min(q, 13)); cl = [rng.randrange(q) for _ in range(k)]
            lists.append([rng.choice(cl) for _ in range(22)])
        return lists
    if START == 'nhbest':
        lists = []
        for q in MODS:
            if q == 25: lists.append([0 + 5 * t for t in range(5) for _ in range(4)] + [1 + 5 * 2] * 2)
            elif q == 7: lists.append(build22.from_sizes((4, 4, 4, 4, 2, 2, 2), 7, rng))
            elif q == 11: lists.append(build22.from_sizes((2,) * 11, 11, rng))
            else: lists.append([rng.randrange(q) for _ in range(22)])
        return lists
    if START in FIX7:
        return [build22.from_sizes(FIX7[START], 7, rng) if q == 7 else [rng.randrange(q) for _ in range(22)] for q in MODS]
    return [[rng.randrange(q) for _ in range(22)] for q in MODS]
def heavy(B):
    i = 1
    while 5 ** i <= n and n % 5 ** i == 0:
        c = {}
        for x in B: c[x % 5 ** i] = c.get(x % 5 ** i, 0) + 1
        if len(c) > 1: return len(c) == 5 and all(v % 2 == 0 for v in c.values())
        i += 1
    return False
def value(lists):
    B, _n = build22.build(lists, MODS)
    if START in ('nh', 'nhbest') and heavy(B): return 0, B
    return cnt22.nprime(B, n), B
t0 = time.time(); best = (-1, None); evals = 0; runs = 0
while time.time() - t0 < SEC:
    cur = start(); v, B = value(cur); evals += 1; runs += 1; T = max(50.0, v / 20); stall = 0
    while time.time() - t0 < SEC and stall < 400:
        new = [l[:] for l in cur]
        for _ in range(rng.choice((1, 1, 2))):
            k = rng.choice(MOVABLE); t = rng.randrange(22)
            if rng.random() < 0.5: new[k][t] = rng.randrange(MODS[k])
            else: new[k][t] = new[k][rng.randrange(22)]          # join the class of another element
        w, B2 = value(new); evals += 1
        if w >= v or rng.random() < math.exp((w - v) / T):
            if w > v: stall = 0
            cur, v, B = new, w, B2
        else: stall += 1
        T = max(1.0, T * 0.995)
        if v > best[0]:
            best = (v, B); print('%.0f s  run %d  eval %d  value %d  n = %d  B = %s' % (time.time() - t0, runs, evals, v, n, B), flush=True)
print('END  modulus %d  start %s  seed %d  seconds %.0f  runs %d  exact counts %d  largest value %d  B = %s' % (n, START, SEED, time.time() - t0, runs, evals, best[0], best[1]))
