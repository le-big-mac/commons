# Copy F1 of the referee of p3.  Theorem 2 (d) against exact counts, from the definitions:
# u_3(D) = sum over d = 3m | L (m > 1, 3 !| m) of P(v_d new at d, v_d = r mod 2), all signings, exact integers;
# divisor by divisor against e1's Lemma 3 (ii) (with the true k(d)) when n_1 + n_2 <= 8, and u_3 < T3S / T3A.
# usage: python test_d_f1.py SEED NDEC
import sys, random, itertools
from fractions import Fraction as Fr
import numpy as np

T3S = Fr(8080433602703012981967847938654442643360637, 2177807148294006166165597487563316553318400000)
T3A = Fr(7878445741144746490332284148576579975744381, 1088903574147003083082798743781658276659200000)

def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]
def pfac(n): return [p for p in range(2, n + 1) if n % p == 0 and all(p % q for q in range(2, p))]

def polymul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): c[i + j] += x * y
    return c
def polydiv_exact(a, b):   # a / b, integer monic b, low degree first
    a = a[:]; q = [0] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        q[i] = a[i + len(b) - 1]
        for j, y in enumerate(b): a[i + j] -= q[i] * y
    assert not any(a)
    return q
_cyc = {}
def cyclo(d):
    if d not in _cyc:
        p = [-1] + [0] * (d - 1) + [1]
        for e in divisors(d):
            if e < d: p = polydiv_exact(p, cyclo(e))
        _cyc[d] = p
    return _cyc[d]
_rem = {}
def rems(d):               # rems(d)[j] = X^j mod Phi_d, j < d, as integer vectors of length phi(d)
    if d not in _rem:
        phi = cyclo(d); n = len(phi) - 1
        out = []; cur = [1] + [0] * (n - 1) if n > 0 else []
        for j in range(d):
            out.append(cur[:])
            nxt = [0] + cur[:-1]; top = cur[-1]
            for i in range(n): nxt[i] -= top * phi[i]
            cur = nxt
        _rem[d] = np.array(out, dtype=np.int64)
    return _rem[d]
_signs = {}
def signs(r):
    if r not in _signs:
        a = np.arange(1 << r, dtype=np.int64)[:, None]
        _signs[r] = (1 - 2 * ((a >> np.arange(r, dtype=np.int64)[None, :]) & 1)).astype(np.int64)
    return _signs[r]

def values(D, L):
    """for each d | L: (exists (bool array over signings), v (int array))"""
    r = len(D); S = signs(r); out = {}
    for d in divisors(L):
        R = rems(d)[[b % d for b in D]]          # r x phi(d)
        M = S @ R
        ex = ~np.any(M[:, 1:] != 0, axis=1) if M.shape[1] > 1 else np.ones(len(S), bool)
        out[d] = (ex, -M[:, 0])
    return out

def new_at(vals, d):
    ex, v = vals[d]; ok = ex.copy()
    for p in pfac(d):
        ex2, v2 = vals[d // p]
        ok &= ~(ex2 & (v2 == v))
    return ok

def kcells(D, d):
    rad = 1
    for p in pfac(d): rad *= p
    d0 = d // rad
    return len(set(b % d0 for b in list(D) + [0]))

def e1_bound(m, k):
    ps = pfac(m)
    if len(ps) == 1:
        q = ps[0]; w = Fr(1, 2 ** (k - 1)) * Fr(1, 4 ** (q - 1))
        return min(w, Fr(257, 131072)) if q == 5 else w
    w = Fr(1, 2 ** (k - 1)) * Fr(1, 4)
    for p in ps: w *= Fr(1, 2 ** (p - 2))
    return w

def u3_terms(D, L):
    r = len(D); vals = values(D, L); out = {}
    for d in divisors(L):
        if d % 3 == 0 and d % 9 != 0 and d > 3:
            nw = new_at(vals, d) & ((vals[d][1] - r) % 2 == 0)
            out[d] = Fr(int(nw.sum()), 1 << r)
    return out

def gen(rng, L, n1, n2, n0max):
    q = rng.choice([p for p in pfac(L) if p != 3])
    cl = lambda t: [b for b in range(L) if b % 3 == t]
    kind = rng.choice(['rand', 'few', 'plant', 'plant', 'plantpert'])
    def pick(t, n, y=None):
        pool = cl(t) if y is None else [b for b in cl(t) if b % q == y]
        return [rng.choice(pool) for _ in range(n)]
    if kind == 'rand':
        return pick(1, n1) + pick(2, n2) + pick(0, rng.randint(0, n0max)), kind
    if kind == 'few':
        a = pick(1, 2); b = pick(2, 2); c = pick(0, 3)
        return [rng.choice(a) for _ in range(n1)] + [rng.choice(b) for _ in range(n2)] + [rng.choice(c) for _ in range(rng.randint(0, n0max))], kind
    # planted: a pair of D_1 and a pair of D_2 in one class y mod q, the rest of the layers in pairs (copies), D_0 with pairs or singles in the other classes
    y = rng.randrange(1, q)
    D1 = pick(1, 1, y) * 2; D2 = pick(2, 1, y) * 2
    while len(D1) < n1: D1 += pick(1, 1, rng.choice([y, rng.randrange(q)])) * 2
    while len(D2) < n2: D2 += pick(2, 1, rng.choice([y, rng.randrange(q)])) * 2
    D0 = []
    mult = rng.choice([1, 2, 2])
    for z in range(1, q):
        if z != y and len(D0) + mult <= n0max: D0 += pick(0, 1, z) * mult
    D = D1 + D2 + D0
    if kind == 'plantpert' and D0:
        i = rng.randrange(len(D)); D[i] = rng.choice(cl(D[i] % 3))
    return D, kind

def main():
    seed = int(sys.argv[1]); ndec = int(sys.argv[2]); rng = random.Random(seed)
    # fixed cases first
    fixed = [
        ("w2 referee, (n0,n1,n2)=(3,3,2), ODD n_1: outside the hypothesis", 15, [1, 7, 13, 14, 5, 3, 6, 12]),
        ("Proposition O q=5, layers (2,2)", 15, [1, 1, 11, 11, 12, 12, 3, 3, 9, 9]),
        ("w2 fact 2, layers (2,8)", 15, [2, 2, 8, 8, 11, 11, 14, 14, 10, 10]),
        ("w2 fact (A), layers (8,2)", 15, [1, 1, 4, 4, 7, 7, 13, 13, 5, 5]),
        ("e1 referee, Z_75, layers (2,2), two cells", 75, [55, 10, 5, 35, 15, 45, 51, 6, 36, 66, 21]),
    ]
    for name, L, D in fixed:
        n1 = sum(1 for b in D if b % 3 == 1); n2 = sum(1 for b in D if b % 3 == 2)
        t = u3_terms(D, L); u3 = sum(t.values())
        print("%s: Z_%d %s layers (%d,%d): terms %s; u_3 = %s = %.7f; < T3S: %s; < T3A: %s" % (
            name, L, D, n1, n2, {d: str(x) for d, x in t.items() if x}, u3, float(u3), u3 < T3S, u3 < T3A))
    layers_small = [(2, 2), (2, 4), (4, 2), (4, 4), (2, 6), (6, 2)]
    layers_big = [(2, 8), (8, 2), (4, 6), (6, 4), (6, 6), (4, 8), (8, 4), (2, 10), (10, 2)]
    cnt = {}; pos = {}; eq = {}; fails = []; largest = Fr(0); largest_big = Fr(0); pairs = 0; pairs_pos = 0
    for it in range(ndec):
        L = rng.choice([15, 15, 21, 75, 105, 45, 105])
        small = rng.random() < 0.7
        n1, n2 = rng.choice(layers_small if small else layers_big)
        n0max = min(16 - n1 - n2, 8 if L != 105 else 10)
        D, kind = gen(rng, L, n1, n2, n0max)
        if len(D) > 16: continue
        key = (n1, n2); cnt[key] = cnt.get(key, 0) + 1
        t = u3_terms(D, L); u3 = sum(t.values())
        if u3 > 0: pos[key] = pos.get(key, 0) + 1
        if n1 + n2 <= 8:
            largest = max(largest, u3)
            if not u3 < T3S: fails.append(("T3S", L, D, str(u3)))
            for d, x in t.items():
                pairs += 1
                if x > 0:
                    pairs_pos += 1
                    b = e1_bound(d // 3, kcells(D, d))
                    if x > b: fails.append(("e1 weight at %d" % d, L, D, str(x), str(b)))
                    if x == b: eq[key] = eq.get(key, 0) + 1
        else:
            largest_big = max(largest_big, u3)
            if not u3 < T3A: fails.append(("T3A", L, D, str(u3)))
    print("decorations by layers:", dict(sorted(cnt.items())))
    print("with u_3 > 0 by layers:", dict(sorted(pos.items())))
    print("n_1 + n_2 <= 8: pairs (decoration, d = 3m):", pairs, "with a positive share:", pairs_pos, "; equal to e1's weight by layers:", dict(sorted(eq.items())))
    print("largest u_3, n_1 + n_2 <= 8: %s = %.7f (T3S = %.9f); larger layers: %s = %.7f (T3A = %.9f)" % (largest, float(largest), float(T3S), largest_big, float(largest_big), float(T3A)))
    print("FAILURES:", len(fails))
    for f in fails[:20]: print("  ", f)

if __name__ == "__main__":
    main()
