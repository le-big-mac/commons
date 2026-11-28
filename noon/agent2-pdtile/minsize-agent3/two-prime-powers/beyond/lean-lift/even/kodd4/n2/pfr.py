# (PF) on random forests all of whose components have even size (the unproved case; a graph follows from a spanning
# forest with the same components), on 8, 10 or 12 odd primes: the first ones, or a random subset of the primes <= 47.
# usage: pfr.py seed seconds
import sys, time, random
from nlib import comps_of, popcount
seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
P = [p for p in range(3, 48) if all(p % d for d in range(2, int(p ** 0.5) + 1))]
t0 = time.time()
cases = fails = 0
bysize = {}
worst = None
while time.time() - t0 < secs:
    n = rng.choice([8, 8, 10, 10, 12])
    F = P[:n] if rng.random() < 0.5 else sorted(rng.sample(P, n))
    idx = list(range(n)); rng.shuffle(idx)
    blocks = []; pos = 0
    while pos < n:
        size = min(n - pos, rng.choice([2, 2, 2, 4, 4, 6, 8, 12]))
        blocks.append(idx[pos:pos + size]); pos += size
    adj = [0] * n
    kind = rng.choice(["random", "path", "star"])
    for b in blocks:
        for j in range(1, len(b)):
            par = b[rng.randrange(j)] if kind == "random" else (b[j - 1] if kind == "path" else b[0])
            adj[b[j]] |= 1 << par; adj[par] |= 1 << b[j]
    comps = comps_of((1 << n) - 1, adj, n)
    c = len(comps)
    psum = [0] * (1 << n)
    for m in range(1, 1 << n):
        low = (m & -m).bit_length() - 1
        psum[m] = psum[m & (m - 1)] + F[low]
    nS = len(set(psum))
    parts = []
    for m in range(1, 1 << n):
        if popcount(m) % 2 == 0: continue
        mm = m; ok = True
        while mm:
            v = (mm & -mm).bit_length() - 1; mm &= mm - 1
            if adj[v] & m: ok = False; break
        if ok: parts.append([psum[m & cm] for cm in comps])
    lhs = 0
    for em in range(1 << (c - 1)):
        sg = [1 if em >> j & 1 else -1 for j in range(c - 1)] + [1]
        lhs += len({sum(s * x for s, x in zip(sg, pt)) for pt in parts})
    lhs *= 2; rhs = (1 << (c - 1)) * nS
    cases += 1; bysize[n] = bysize.get(n, 0) + 1
    r = (rhs - lhs) / rhs
    if worst is None or r < worst[0]: worst = (round(r, 4), F, [[F[i] for i in b] for b in blocks], kind)
    if lhs > rhs:
        fails += 1
        if fails <= 5: print("PF-FAIL", F, blocks, kind, lhs, rhs)
print(f"seed {seed}, {secs} s: forests with all components even: {cases} (by number of primes: {sorted(bysize.items())}); failures of (PF): {fails}; smallest relative slack: {worst}")
