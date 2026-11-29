# Referee: climbing searches aimed above 96 of 512 (nine elements) and above 344 of 2048 (eleven elements).
# The count used while climbing is the filter count (an upper bound of the true count, see ref_eng.py);
# the best multiset of every modulus is recounted exactly.
# usage: run_climb.py m seconds seed n1,n2,...
import sys, time, random
from ref_eng import *

m = int(sys.argv[1])
budget = float(sys.argv[2])
seed = int(sys.argv[3])
mods = [int(x) for x in sys.argv[4].split(',')]
rng = random.Random(seed)
t0 = time.time()
top = 96 if m == 9 else 344
C = {n: (Ctx(n, m), crt_units(n), factor(n)) for n in mods}
evals = {n: 0 for n in mods}
best = {n: (0, None) for n in mods}
attop = {n: 0 for n in mods}
above = []
starts = 0


def start(n):
    c, u, f = C[n]
    comps = {}
    kind = rng.random()
    for p, a in f.items():
        idx = list(range(m))
        rng.shuffle(idx)
        if kind < 0.4 and p < m:
            k = p - 1
            comps[p] = pattern_tree([idx[:m - k]] + [[t] for t in idx[m - k:]], p, a, rng.randint(1, a), rng)
        elif kind < 0.7:
            comps[p] = rand_tree(idx, p, a, rng, stay=0.2, heavy=0.7)
        else:
            comps[p] = {t: rng.randrange(p ** a) for t in idx}
    return combine(n, comps, u)


def move(B, n):
    c, u, f = C[n]
    B = list(B)
    r = rng.random()
    t = rng.randrange(m)
    p = rng.choice(list(f))
    P = p ** f[p]
    if r < 0.45:      # new residue modulo one prime power for one element
        new = rng.randrange(P)
        B[t] = (B[t] + (new - B[t] % P) * u[p]) % n
    elif r < 0.7:     # copy another element's residue modulo one prime power
        s = rng.randrange(m)
        B[t] = (B[t] + (B[s] % P - B[t] % P) * u[p]) % n
    elif r < 0.85:    # change one digit
        k = rng.randrange(f[p])
        B[t] = (B[t] + rng.randrange(1, p) * p ** k * u[p]) % n
    elif r < 0.95:
        B[t] = rng.randrange(n)
    else:
        s = rng.randrange(m)
        B[t] = B[s]
    return B


while time.time() - t0 < budget:
    n = rng.choice(mods)
    c = C[n][0]
    B = start(n)
    cur = c.count_upper(B)
    evals[n] += 1
    starts += 1
    stale = 0
    while stale < 250 and time.time() - t0 < budget:
        B2 = move(B, n)
        c2 = c.count_upper(B2)
        evals[n] += 1
        if c2 >= top:
            ce = c.count_exact(B2)
            if ce > top:
                above.append((n, B2, ce))
                print('REFUTATION?', n, B2, ce, flush=True)
            if ce == top:
                attop[n] += 1
            c2 = ce
        if c2 > cur:
            stale = 0
        else:
            stale += 1
        if c2 >= cur:
            B, cur = B2, c2
            if cur > best[n][0]:
                best[n] = (cur, list(B))
print('m =', m, 'seed', seed, 'starts', starts, 'seconds %.0f' % (time.time() - t0))
tot = 0
for n in mods:
    b, B = best[n]
    ce = C[n][0].count_exact(B) if B else None
    tot += evals[n]
    print('Z_%d: evaluations %d | largest count met (filter count) %d, recounted exactly %s, at %s | evaluations with exactly %d: %d'
          % (n, evals[n], b, ce, B, top, attop[n]))
print('evaluations in all:', tot, '| multisets above %d: %d' % (top, len(above)))
for a in above:
    print('  ABOVE:', a)
