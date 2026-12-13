# lemma1_check.py (the reader's own): Lemma 1 on random whole-numbered functions.
#   ((A + I)^p f)(x, z)  =  sum_s f(x + p s, z) + f~(x, z + p) + f~(x, z - p) + f(x, z)   (mod p)
# Groups: products of cycles given by their orders; step sets: random non-empty sets of non-zero elements closed under negation (so
# steps of order 2, sets that do not generate, primes dividing the group's order all occur); h = 1..9; every prime up to 19 (so p = 2,
# p dividing 2m, p larger than 2m all occur); and the half-space, imitated by a slab of H = hc + p layers of which only the layers
# 1..hc are compared (a walk of p steps from there cannot feel the far face), with f~ the plain odd continuation.
# The left side is computed by applying A + I p times with exact whole numbers (python integers), not by any formula.
import sys, random, itertools
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
PR = [2, 3, 5, 7, 11, 13, 17, 19]
def apply(f, N, h, nbr):
    g = [[0] * h for _ in range(N)]
    for x in range(N):
        fx = f[x]; gx = g[x]
        for z in range(h):
            v = fx[z]
            for y in nbr[x]: v += f[y][z]
            if z > 0: v += fx[z - 1]
            if z < h - 1: v += fx[z + 1]
            gx[z] = v
    return g
def cont_finite(col, h, zz):
    m = h + 1; r = zz % (2 * m)
    if r == 0 or r == m: return 0
    return col[r - 1] if r < m else -col[2 * m - r - 1]
def cont_half(col, zz):
    if zz == 0: return 0
    return col[zz - 1] if zz > 0 else -col[-zz - 1]
tests = 0; bad = 0; seen = {'p=2': 0, 'p divides 2m': 0, 'p > 2m': 0, 'p divides |G|': 0, 'a step of order 2': 0, 'steps do not generate': 0, 'h=1': 0, 'h=2': 0, 'half-space': 0, 'p s = 0 for a step': 0}
TYPES = [(2,), (3,), (4,), (5,), (6,), (7,), (9,), (10,), (2, 2), (2, 4), (3, 3), (2, 2, 2), (2, 6), (4, 4), (3, 5), (2, 2, 3), (5, 5), (2, 3, 3)]
for rep in range(int(sys.argv[2]) if len(sys.argv) > 2 else 3):
    for t in TYPES:
        el = list(itertools.product(*[range(d) for d in t])); ix = {e: i for i, e in enumerate(el)}; N = len(el)
        addt = lambda e, s, mult=1: tuple((a + mult * b) % d for a, b, d in zip(e, s, t))
        nz = el[1:]; S = set()
        for s in random.sample(nz, random.randint(1, min(4, len(nz)))): S.add(s); S.add(tuple((-a) % d for a, d in zip(s, t)))
        S = sorted(S); nbr = [[ix[addt(e, s)] for s in S] for e in el]
        gen = {el[0]}; grow = True
        while grow:
            new = {addt(e, s) for e in gen for s in S} - gen; grow = bool(new); gen |= new
        for h in list(range(1, 10)) + ['half']:
            for p in PR:
                if h == 'half': hc = 4; H = hc + p
                else: hc = H = h
                f = [[random.randint(-5, 5) for _ in range(H)] for _ in range(N)]
                g = f
                for _ in range(p): g = apply(g, N, H, nbr)
                ok = True
                for x in range(N):
                    for z in range(1, hc + 1):
                        rhs = sum(f[ix[addt(el[x], s, p)]][z - 1] for s in S) + f[x][z - 1]
                        if h == 'half': rhs += cont_half(f[x], z + p) + cont_half(f[x], z - p)
                        else: rhs += cont_finite(f[x], h, z + p) + cont_finite(f[x], h, z - p)
                        if (g[x][z - 1] - rhs) % p: ok = False
                tests += 1; bad += not ok
                if not ok: print('DIFFERS', t, S, h, p)
                seen['p=2'] += p == 2; seen['half-space'] += h == 'half'; seen['h=1'] += h == 1; seen['h=2'] += h == 2
                if h != 'half': seen['p divides 2m'] += (2 * (h + 1)) % p == 0; seen['p > 2m'] += p > 2 * (h + 1)
                seen['p divides |G|'] += N % p == 0; seen['a step of order 2'] += any(addt(s, s) == el[0] for s in S); seen['steps do not generate'] += len(gen) < N
                seen['p s = 0 for a step'] += any(addt(el[0], s, p) == el[0] for s in S)
print('Lemma 1: %d trials (group, random step set, h or half-space, prime, random f with values -5..5); %d differ' % (tests, bad))
print('trials of each kind: %s' % seen)
