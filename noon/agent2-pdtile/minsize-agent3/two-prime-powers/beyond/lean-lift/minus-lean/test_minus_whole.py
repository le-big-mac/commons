# test of the sharper Corollary U in the form of the Lean statement (exponents e, flipOdd, divisors of 2^k n' and of n')
import itertools, random, cmath
def divs(n): return [d for d in range(1, n + 1) if n % d == 0]
def run(seed):
    rng = random.Random(seed); m = rng.randint(1, 8); k = rng.randint(0, 3); nn = rng.choice([1, 3, 5, 7, 9, 15, 21])
    top = rng.choice([4, 8, 16, 40, 2 ** k * nn]); e = [rng.randrange(top) for _ in range(m)]
    def badat(eps, d):
        z = cmath.exp(2j * cmath.pi / d); return abs(sum((1 if eps[i] else -1) * z ** e[i] for i in range(m))) < 1e-9
    def flip(eps): return tuple((not eps[i]) if e[i] % 2 == 1 else eps[i] for i in range(m))
    L1 = L2 = R1 = R2 = 0
    D, Dn = divs(2 ** k * nn), divs(nn)
    for eps in itertools.product([False, True], repeat=m):
        f = flip(eps); b = [d for d in Dn if badat(eps, d)]; bf = [d for d in Dn if badat(f, d)]
        L1 += any(badat(eps, d) for d in D); L2 += bool(b) and bool(bf); R1 += bool(b); R2 += bool(set(b) & set(bf))
    return L1 + L2 <= 2 * R1 + R2, (L1, L2, R1, R2)
bad = eq = strict = 0
for s in range(4000):
    ok, t = run(s)
    if not ok: bad += 1; print('VIOLATION', s, t)
    eq += (t[0] + t[1] == 2 * t[2] + t[3]); strict += (t[1] > t[3])
print('cases 4000; violations', bad, '; with equality', eq, '; with the second term above the last (sharper than twice)', strict)
