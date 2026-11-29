# Search aimed at 98 or more bad signings of 512 (nine elements): hill climbing with restarts, counts from the definition.
import sys, time, random; sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/referee-n2')
from chk import *
from gen import *
seed = int(sys.argv[1]); secs = float(sys.argv[2]); mods = [int(x) for x in sys.argv[3].split(',')]
rng = random.Random(seed); t0 = time.time()
best = Counter(); evals = Counter(); hits96 = Counter(); hits94 = Counter(); restarts = Counter(); overall = 0
seen96 = set()
def is_critical(B, n):
    i0, s3 = first_split(B, n); L5 = live_levels(B, n, 5); L7 = live_levels(B, n, 7)
    return s3 == (7, 1, 1) and bool(L5) and L5[0][1][0][0] == (5, 1, 1, 1, 1) and bool(L7) and L7[0][1][0][0] == (3, 1, 1, 1, 1, 1, 1)
while time.time()-t0 < secs:
    n = rng.choice(mods); ps = [p for p in (3, 5, 7, 11, 13) if n % p == 0]
    r = rng.random()
    if r < 0.5: B = [rng.randrange(n) for _ in range(9)]
    elif r < 0.8:
        B = [rng.randrange(n) for _ in range(rng.randint(3, 6))]
        while len(B) < 9: B.append((rng.choice(B) + rng.choice([0, 0] + [n//p*rng.randrange(p) for p in ps])) % n)
    else:
        base = [0, 0, 0, 1, 2, 3, 39, 75, 90]; f = n//105 if n % 105 == 0 else 1
        B = [(b*f + rng.choice([0]*6 + [n//p*rng.randrange(p) for p in ps])) % n for b in base]
    cur = int(count_bad(np.array([B]), n)[0]); restarts[n] += 1; stall = 0
    K = max(8, min(96, 40000//n))
    while stall < 25 and time.time()-t0 < secs:
        cand = []
        for _ in range(K):
            C = B[:]
            for _ in range(rng.choice((1, 1, 1, 2))):
                k = rng.randrange(9); rr = rng.random()
                if rr < 0.35: C[k] = rng.randrange(n)
                elif rr < 0.75:
                    p = rng.choice(ps); C[k] = (C[rng.randrange(9)] + n//(p**rng.randint(1, vp(n, p)))*rng.randrange(p)) % n
                else:
                    p = rng.choice(ps); q = p**rng.randint(1, vp(n, p)); C[k] = (C[k] + q*rng.randrange(n//q)) % n
            cand.append(C)
        cts = count_bad(np.array(cand), n); evals[n] += K
        for C, ct in zip(cand, cts):
            ct = int(ct)
            if ct >= 95:
                cr = is_critical(C, n)
                if ct > 96 or not cr: print('!!! REFUTATION CANDIDATE', ct, C, n, 'critical' if cr else 'not critical', flush=True)
                hits96[n] += 1; seen96.add((n, tuple(sorted(C))))
            elif ct == 94: hits94[n] += 1
        t = int(np.argmax(cts)); ct = int(cts[t])
        if ct > cur: B, cur, stall = cand[t], ct, 0
        elif ct == cur and rng.random() < 0.5: B = cand[t]; stall += 1
        else: stall += 1
        if cur > best[n]: best[n] = cur
    overall = max(overall, cur)
print('search seed', seed, round(time.time()-t0), 's; moduli', mods)
print('largest number of bad signings met:', max(best.values()), '; by modulus:', sorted(best.items()))
print('multisets counted, by modulus:', sorted(evals.items()), '; total', sum(evals.values()))
print('restarts by modulus:', sorted(restarts.items()))
print('candidates with 96 (all checked critical), by modulus:', sorted(hits96.items()), '; different multisets with 96:', len(seen96))
print('candidates with exactly 94, by modulus:', sorted(hits94.items()))
