"""terms_mult (equal residues grouped) against terms (plain list of signings): random decorations with repeats"""
import random
from kb import terms, terms_mult, divisors
rnd = random.Random(6); n = 0; pos = 0
for L in (15, 35, 45, 75, 105, 175, 245, 225):
    for _ in range(120):
        r = rnd.randrange(2, 12)
        k = rnd.choice([1, 1, 3, 5, 7, 15])
        D = [(rnd.randrange(L) * rnd.choice([1, k])) % L for _ in range(r)]
        if rnd.random() < 0.7: D = (D[: r // 3] * 3 + D[r // 3:])[:13]
        es = [d for d in divisors(L) if d > 1]
        a = terms(L, D); b = terms_mult(D, es)
        assert all(a[e] == b[e] for e in es), (L, D)
        n += len(es); pos += sum(1 for e in es if a[e][0] > 0)
print('terms_mult agrees with the plain listing on', n, 'pairs (decoration, divisor), a new value possible in', pos)
