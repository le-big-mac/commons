# A search against Fact E20 (ii): twenty elements on a modulus prime to 15, |E(B)| (signings outside sum 0 bad at some d > 1) pushed up by single moves.
# usage: climb.py SEED SECONDS
import sys, time, random
import numpy as np
import rc, chk
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()

def E_of(B, n):
    ds, M, S = rc.masks(B, n)
    mask = sum(1 << j for j, d in enumerate(ds) if d > 1)
    return 2 * int((((M & mask) != 0) & (S != 0)).sum())

best = {}; evals = 0; starts = 0
while time.time() - t0 < secs:
    n = rng.choice((77, 77, 91, 539, 1001, 143))
    kind = rng.choice(('pairs7', 'pairs7', 'random', 'single'))
    if kind == 'pairs7':
        sizes = rng.choice(((4, 4, 4, 2, 2, 2, 2), (6, 4, 2, 2, 2, 2, 2), (8, 2, 2, 2, 2, 2, 2), (4, 4, 4, 4, 2, 2), (6, 6, 2, 2, 2, 2), (4, 4, 4, 4, 4)))
        r7 = [c for c, s in enumerate(sizes) for _ in range(s)]
        B = [rc.crt([r7[t] % 7, rng.randrange(n // 7)], [7, n // 7]) if n % 7 == 0 and n % 49 else rng.randrange(n) for t in range(20)]
        if rng.random() < .7:
            for t in range(0, 20, 2): B[t + 1] = B[t] if (B[t] % 7 == B[t + 1] % 7) else B[t + 1]
    elif kind == 'single':
        c = rng.randrange(n); B = [(c + (n // rng.choice((7, 11, 13))) * rng.randrange(13)) % n if rng.random() < .8 else rng.randrange(n) for _ in range(20)]
    else:
        B = [rng.randrange(n) for _ in range(20)]
    cur = E_of(B, n); evals += 1; starts += 1
    for step in range(120):
        if time.time() - t0 > secs: break
        C = list(B)
        z = rng.random(); t = rng.randrange(20)
        if z < .4: C[t] = rng.randrange(n)
        elif z < .7: C[t] = C[rng.randrange(20)]
        else:
            p = rng.choice([q for q in (7, 11, 13) if n % q == 0]); C[t] = (C[t] + (n // p) * rng.randrange(1, p)) % n
        v = E_of(C, n); evals += 1
        assert v <= 128, ("Fact E20 (ii) FAILS", n, C, v)
        if v >= cur - (2 if rng.random() < .1 else 0): B, cur = C, v
        if cur > best.get(n, (0,))[0]: best[n] = (cur, list(B))
print("climb seed", seed, ":", starts, "starts,", evals, "exact counts of |E|; asserted <= 128 for each; largest met by modulus:", {n: v[0] for n, v in best.items()})
print("seconds", round(time.time() - t0))
