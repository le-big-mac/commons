# Point 6: "another tree".  Twenty-four elements as twelve pairs with the first split (20, 2, 2) and, for the class of
# twenty, a first split OTHER than the (8, 6, 6) of the best tree: (16, 2, 2) (the inner shape of the record for twenty),
# (10, 6, 4) or (12, 4, 4); below it the best one-at-a-time tree (tree_dp.py).  The residues modulo the power of 3 are
# fixed by the tree; the residues of the pairs modulo 5 and 7 are searched by annealing; EVERY count is exact
# (cyc_count.py).  The number to pass on Z_(3^k*35) is 3205812.
# usage: othertree24.py a,b,c SEED SECONDS T0 T1
import sys, math, random, time
import cyc_count as cc
from tree_dp import best, E

inner = tuple(int(x) for x in sys.argv[1].split(","))
seed = int(sys.argv[2]); secs = float(sys.argv[3]); T0 = float(sys.argv[4]); T1 = float(sys.argv[5])
rng = random.Random(seed)
order = [(24, (20, 2, 2)), (20, inner)]
state = tuple(sorted((2, 2) + inner, reverse=True))
v, rest = best(state)
order += [(x, sp) for x, sp, g in rest if g > 0]
J = len(order)
# digits of the twelve pairs
classes = [list(range(12))]
dig = [[0] * J for _ in range(12)]
for lev, (size, sp) in enumerate(order):
    c = next(c for c in classes if 2 * len(c) == size)
    classes.remove(c)
    pos = 0
    for d, part in enumerate(sp):
        sub = c[pos:pos + part // 2]; pos += part // 2
        for p in sub: dig[p][lev] = d
        if sub: classes.append(sub)
r3 = [sum(d * 3 ** k for k, d in enumerate(dg)) for dg in dig]
N3 = 3 ** J; N = N3 * 35
small = [p for p in range(12) if dig[p][0] != 0]
def crt(a, r5, r7):
    for x in range(a, N, N3):
        if x % 5 == r5 and x % 7 == r7: return x
def count(R):
    xs = [crt(r3[p], R[p][0], R[p][1]) for p in range(12)]
    residues, mu = cc.from_elements([x for x in xs for _ in (0, 1)], N)
    first, *_ = cc.count(N, residues, mu, verbose=False)
    return sum(first.values()), first, sorted(xs)
# a start with the shape of the record: modulo 5 the small pairs fill one class and the ten others lie as (3, 3, 2, 2)
# pairs on the four others; modulo 7 the small pairs fill one class and the ten lie as (2, 2, 2, 2, 1, 1)
big = [p for p in range(12) if p not in small]
def start():
    R = [[0, 0] for _ in range(12)]
    a = big[:]; rng.shuffle(a)
    for p, r in zip(a, [1, 1, 1, 2, 2, 2, 3, 3, 4, 4]): R[p][0] = r
    a = big[:]; rng.shuffle(a)
    for p, r in zip(a, [1, 1, 2, 2, 3, 3, 4, 4, 5, 6]): R[p][1] = r
    return R
t0 = time.time()
R = start(); cur, f, xs = count(R)
p3 = sum(val for d, val in f.items() if d > 1 and set(cc.factor(d)) == {3})
print(f"TREE {' ; '.join(f'{x}->{sp}' for x, sp in order)}; modulus Z_{N}; the part from the powers of 3: {p3} (the best tree has 463024); start {cur}", flush=True)
bestc = cur; made = 1
while time.time() - t0 < secs:
    frac = (time.time() - t0) / secs
    T = T0 * (T1 / T0) ** frac
    Q = [r[:] for r in R]
    kind = rng.random()
    which = rng.randrange(2); q = (5, 7)[which]
    if kind < 0.5:
        p = rng.randrange(12); Q[p][which] = rng.randrange(q)
    else:
        p, p2 = rng.sample(range(12), 2); Q[p][which], Q[p2][which] = Q[p2][which], Q[p][which]
    if Q == R: continue
    c, f, xs = count(Q); made += 1
    if c > bestc:
        bestc = c
        print(f"BEST {c} at {time.time() - t0:.0f} s: pairs at {xs}; first: {dict(sorted(f.items()))}", flush=True)
    if c >= cur or rng.random() < math.exp((c - cur) / T):
        R, cur = Q, c
print(f"END inner split {inner} seed {seed}: exact counts made {made}; largest {bestc} on Z_{N} (to pass: 3205812); {'MORE' if bestc > 3205812 else 'not more'}", flush=True)
