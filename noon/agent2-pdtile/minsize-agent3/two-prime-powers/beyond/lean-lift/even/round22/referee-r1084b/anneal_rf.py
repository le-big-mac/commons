# Referee's search at level 1: eleven pairs on Z_(3m), five pairs in the class 0 modulo 3, four in the class 1, two in
# the class 2 (first split (10,8,4) at level 1).  The count is exact: a multiset of pairs has, for each pair, the
# states ++ (2 roots), +- or -+ (0, two signings), -- ; so the 3^11 states with weights 2^(number of zeros) carry all
# 4194304 signings.  Bad at d from rf_lib's criterion A (integer vectors).  The best multisets are recounted over all
# signings by rf_lib.pieces22 at the end.
# usage: anneal_rf.py M SEED SECONDS
import sys, time, random, math
import numpy as np
import rf_lib as L

m, seed, secs = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(seed)
n = 3 * m
DIV = L.divisors(n)
CLS = [0] * 5 + [1] * 4 + [2] * 2

def states(k):
    idx = np.arange(3 ** k)
    T = np.zeros((3 ** k, k), dtype=np.int32)
    for i in range(k):
        T[:, i] = (idx // 3 ** i) % 3 - 1
    wt = 2 ** (T == 0).sum(axis=1)
    return T, wt.astype(np.int64)
T5, w5 = states(5)
T6, w6 = states(6)
WT = (w6[:, None] * w5[None, :])
assert int(WT.sum()) == 4194304

def elem(c, r):
    # the element of Z_(3m) that is c modulo 3 and r modulo m
    return (c * m * pow(m, -1, 3) + r * 3 * pow(3, -1, m)) % n

# The search's own count uses two random integer projections of the criterion's vectors (a hash: a false "bad" needs a
# collision of both); the best multiset is recounted exactly over all signings by rf_lib at the end.
nrng = np.random.default_rng(seed + 1000)
HT = {}
for d in DIV:
    ps_d = L.primes_of(d)
    rv = nrng.integers(-2 ** 40, 2 ** 40, size=(d, 2), dtype=np.int64)
    H = np.zeros((n, 2), dtype=np.int64)
    for x in range(n):
        vec = {x % d: 1}
        for p in ps_d:
            sft = d // p
            nw = {}
            for r_, c_ in vec.items():
                nw[r_] = nw.get(r_, 0) + c_
                r2 = (r_ + sft) % d
                nw[r2] = nw.get(r2, 0) - c_
            vec = nw
        for r_, c_ in vec.items():
            if c_:
                H[x] += c_ * rv[r_]
    HT[d] = H
T5l, T6l = T5.astype(np.int64), T6.astype(np.int64)

def count(res):
    B = [elem(c, r) for c, r in zip(CLS, res)]
    bad = np.zeros((729, 243), dtype=bool)
    for d in DIV:
        H = HT[d][B]
        a = T5l @ H[:5]
        b = -(T6l @ H[5:])
        bad |= (b[:, None, 0] == a[None, :, 0]) & (b[:, None, 1] == a[None, :, 1])
    return int(WT[bad].sum())

KNOWN = [9, 11, 28, 31, 27, 25, 0, 15, 5, 15, 5]   # the multiset of the text's Remark L (1) modulo 35, in the order X, Y, Z
def start(kind):
    if kind == 'known':
        return [r + 35 * rng.randrange(m // 35) for r in KNOWN]
    if kind == 'random':
        return [rng.randrange(m) for _ in range(11)]
    # few classes modulo each prime
    ps = [p ** next(a for a in range(1, 20) if m % p ** (a + 1)) for p in L.primes_of(m)]   # the prime powers of m
    res = []
    pools = {p: rng.sample(range(p), min(p, rng.choice([3, 4, 5, 7]))) for p in ps}
    for i in range(11):
        r = 0
        for p in ps:
            a = rng.choice(pools[p])
            Mp = m // p
            r += a * Mp * pow(Mp, -1, p)
        res.append(r % m)
    return res

t0 = time.time()
best_all = (0, None)
evals = 0
starts = []
kinds = []
ps = [p ** next(a for a in range(1, 20) if m % p ** (a + 1)) for p in L.primes_of(m)]   # the prime powers of m
while time.time() - t0 < secs:
    kind_used = (['known', 'few', 'random'] if m % 35 == 0 else ['few', 'random'])[len(starts) % (3 if m % 35 == 0 else 2)]
    res = start(kind_used)
    cur = count(res)
    evals += 1
    best = (cur, list(res))
    T = 60.0
    stall = 0
    while time.time() - t0 < secs and stall < 2200:
        i = rng.randrange(11)
        new = list(res)
        r = rng.random()
        if r < 0.6:
            # change the residue modulo one prime only
            p = rng.choice(ps)
            a = rng.randrange(p)
            Mp = m // p
            new[i] = (res[i] + (a - res[i] % p) * Mp * pow(Mp, -1, p)) % m
        elif r < 0.8:
            j = rng.randrange(11)
            new[i] = res[j]
        else:
            new[i] = rng.randrange(m)
        if new == res:
            continue
        c = count(new)
        evals += 1
        if c >= cur or rng.random() < math.exp((c - cur) / T):
            if c > cur:
                stall = 0
            res, cur = new, c
            if cur > best[0]:
                best = (cur, list(res))
        stall += 1
        T = max(2.0, T * 0.9985)
    starts.append(best[0])
    kinds.append(kind_used)
    if best[0] > best_all[0]:
        best_all = best
    print(f'   start {len(starts)} ({kind_used}): best count {best[0]} (S\' u N\' = {best[0] - 705432 - 100800}), residues modulo {m}: {best[1]}', flush=True)
print(f'Z_{n}, seed {seed}: starts {len(starts)}, counts {evals}, seconds {time.time() - t0:.0f}; best of each start: {sorted(zip(starts, kinds))}')
c, res = best_all
B = sorted(elem(cc, r) for cc, r in zip(CLS, res) for _ in range(2))
P = L.pieces22(B, n)
tot = int(P['bad'].sum())
print(f'best: {c}; recount over all signings: {tot} ({"EQUAL" if tot == c else "DIFFERENT"}); split {P["sizes"]}; '
      f'E {int(P["E"].sum())}, S\' {int(P["Sp"].sum())} = {int(P["SX"].sum())} + {int(P["SY"].sum())} + {int(P["SZD"].sum())}, '
      f'N\' {int(P["Np"].sum())}, |S\' u N\'| {int((P["Sp"] | P["Np"]).sum())}; multiset {B}')
for p in ps:
    cl = {}
    for b in B:
        cl[b % p] = cl.get(b % p, 0) + 1
    print(f'   classes modulo {p}: {sorted(cl.values(), reverse=True)}')
