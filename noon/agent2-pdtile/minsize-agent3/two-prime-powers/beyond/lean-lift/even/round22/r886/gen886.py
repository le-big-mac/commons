"""R886: generators of structured residues for the tests (unions886.py, test886.py).  Nothing here is asserted."""
import random
LISTS = {
 (5, 14): [(4, 4, 2, 2, 2), (6, 2, 2, 2, 2), (10, 1, 1, 1, 1), (5, 5, 2, 2, 0), (8, 2, 2, 2, 0), (6, 4, 2, 2, 0), (5, 3, 3, 2, 1), (3, 3, 3, 3, 2), (6, 5, 1, 1, 1), (7, 4, 1, 1, 1), (4, 4, 4, 2, 0), (9, 2, 1, 1, 1)],
 (5, 16): [(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2), (5, 5, 2, 2, 2), (4, 4, 4, 4, 0), (12, 1, 1, 1, 1), (6, 6, 2, 2, 0), (7, 5, 2, 1, 1), (8, 5, 1, 1, 1), (10, 2, 2, 2, 0), (6, 4, 4, 2, 0), (11, 2, 1, 1, 1), (4, 4, 3, 3, 2)],
 (5, 22): [(6, 4, 4, 4, 4), (14, 2, 2, 2, 2), (12, 4, 2, 2, 2), (10, 6, 2, 2, 2), (8, 8, 2, 2, 2), (10, 4, 4, 2, 2), (8, 6, 4, 2, 2), (6, 6, 6, 2, 2), (8, 4, 4, 4, 2), (6, 6, 4, 4, 2), (18, 1, 1, 1, 1), (5, 5, 4, 4, 4), (8, 6, 6, 2, 0)],
 (7, 14): [(2,) * 7, (8, 1, 1, 1, 1, 1, 1), (5, 4, 1, 1, 1, 1, 1), (6, 3, 1, 1, 1, 1, 1), (4, 4, 2, 2, 2, 0, 0), (4, 2, 2, 2, 2, 2, 0), (3, 3, 2, 2, 2, 1, 1)],
 (7, 16): [(4, 2, 2, 2, 2, 2, 2), (10, 1, 1, 1, 1, 1, 1), (7, 4, 1, 1, 1, 1, 1), (8, 3, 1, 1, 1, 1, 1), (6, 5, 1, 1, 1, 1, 1), (3, 3, 2, 2, 2, 2, 2), (6, 3, 3, 1, 1, 1, 1), (4, 4, 2, 2, 2, 2, 0)],
 (7, 22): [(4, 4, 4, 4, 2, 2, 2), (6, 4, 4, 2, 2, 2, 2), (16, 1, 1, 1, 1, 1, 1), (13, 4, 1, 1, 1, 1, 1), (10, 2, 2, 2, 2, 2, 2), (8, 4, 2, 2, 2, 2, 2), (4, 3, 3, 3, 3, 3, 3)],
 (11, 14): [(4,) + (1,) * 10, (2, 2, 2, 2) + (1,) * 6 + (0,), (3, 2) + (1,) * 9],
 (11, 16): [(6,) + (1,) * 10, (2,) * 5 + (1,) * 6, (4, 3) + (1,) * 9],
 (11, 22): [(2,) * 11, (12,) + (1,) * 10, (4, 2, 2, 2, 2, 2, 2, 2, 2, 1, 1)],
 (13, 14): [(2,) + (1,) * 12], (13, 16): [(4,) + (1,) * 12, (2, 2, 2) + (1,) * 10], (13, 22): [(10,) + (1,) * 12, (2,) * 9 + (1,) * 4],
}
def composition(rng, m, p):
    cuts = sorted(rng.randrange(m + 1) for _ in range(p - 1)); return tuple(b - a for a, b in zip([0] + cuts, cuts + [m]))
def residues(rng, p, k, m, order=None):
    """m residues modulo p^k: a list of class sizes laid at a level L <= k (all elements congruent below it), some classes parted one
    level further up; the positions in the order 'desc' (large classes first), 'asc', or shuffled"""
    q = p ** k
    if rng.random() < 0.12: return [rng.randrange(q) for _ in range(m)]
    sizes = list(rng.choice(LISTS[(p, m)])) if (p, m) in LISTS and rng.random() < 0.8 else list(composition(rng, m, p))
    L = rng.randint(1, k); cl = list(range(p)); rng.shuffle(cl); base = rng.randrange(p ** (L - 1)) if L > 1 else 0
    order = order or rng.choice(['desc', 'asc', 'shuffle'])
    sizes.sort(reverse=(order != 'asc'))
    res = []
    for c, s in zip(cl, sizes):
        sub = None
        if L < k and s >= 2 and rng.random() < 0.5:
            mode = rng.choice(['pairs', 'spread', 'random'])
            if mode == 'spread': sub = [i % p for i in range(s)]
            elif mode == 'pairs': sub = [(i // 2) % p for i in range(s)]
            else: sub = [rng.randrange(p) for _ in range(s)]
        for i in range(s):
            x = base + c * p ** (L - 1) + (sub[i] * p ** L if sub else 0)
            if L + 1 < k and rng.random() < 0.3: x += p ** (L + 1) * rng.randrange(p)
            res.append(x % q)
    if order == 'shuffle': rng.shuffle(res)
    return res
def crt(res):
    n = 1
    for _, q in res: n *= q
    b = 0
    for a, q in res: M = n // q; b += a * M * pow(M, -1, q)
    return b % n
def multiset(rng, pps, m):
    """pps: list of (p, k); returns (n, the m elements by CRT from structured residues for every prime power)"""
    cols = [(residues(rng, p, k, m), p ** k) for p, k in pps]
    return [crt([(col[i], q) for col, q in cols]) for i in range(m)]
