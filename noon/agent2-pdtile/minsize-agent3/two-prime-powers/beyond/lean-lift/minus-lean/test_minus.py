# test of the sharper "twice" in the abstract form of the Lean statement (any abelian group V = Z/m or Z, any values)
import itertools, random
def run(seed):
    rng = random.Random(seed); n = rng.randint(1, 7); K = rng.randint(0, 3); nc = rng.randint(1, 3); m = rng.choice([0, 2, 3, 4, 5])
    pos = [rng.randint(0, 9) for _ in range(n)]; val = [[rng.randint(-2, 2) for _ in range(n)] for _ in range(nc)]
    red = (lambda x: x % m) if m else (lambda x: x)
    def csum(v, eps, M, r): return red(sum((1 if eps[k] else -1) * v[k] for k in range(n) if pos[k] % M == r))
    def lb(v, eps, j):
        if j == 0: return red(sum((1 if eps[k] else -1) * v[k] for k in range(n))) == 0
        return all(csum(v, eps, 2 ** j, r) == csum(v, eps, 2 ** j, r + 2 ** (j - 1)) for r in range(2 ** (j - 1)))
    A = B0 = I = F1 = 0
    for eps in itertools.product([False, True], repeat=n):
        a = any(lb(v, eps, j) for v in val for j in range(K + 1)); b0 = any(lb(v, eps, 0) for v in val); b1 = any(lb(v, eps, 1) for v in val)
        f1 = any(all(csum(v, eps, 2, r) == 0 for r in range(2)) for v in val)
        A += a; B0 += b0; I += (b0 and b1); F1 += f1
    return A + I <= 2 * B0 + F1, (A, I, B0, F1, K, m)
bad = 0; eq = 0; strict = 0
for s in range(20000):
    ok, t = run(s)
    if not ok: bad += 1; print('VIOLATION', s, t)
    A, I, B0, F1, K, m = t
    eq += (A + I == 2 * B0 + F1); strict += (I > F1)
print('cases 20000; violations', bad, '; with equality', eq, '; with I > F1 (the bound is sharper than twice)', strict)
