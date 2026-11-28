"""terms_mitm (meet in the middle) against terms (plain list of signings): random decorations on several moduli"""
import random
from kb import values, terms, terms_mitm, divisors
rnd = random.Random(5); n = 0; pos = 0
for L in (15, 35, 45, 75, 105, 175, 245, 225):
    for _ in range(150):
        r = rnd.randrange(2, 12)
        k = rnd.choice([1, 1, 3, 5, 7, 15])
        D = [(rnd.randrange(L) * rnd.choice([1, k])) % L for _ in range(r)]
        if rnd.random() < 0.5: D = D[: r // 2] * 2 + D[r // 2:]
        es = [d for d in divisors(L) if d > 1]
        a = terms(L, D); b = terms_mitm(D, es)
        assert all(a[e] == b[e] for e in es), (L, D)
        n += len(es); pos += sum(1 for e in es if a[e][0] > 0)
print('agree on', n, 'pairs (decoration, divisor), a new value possible in', pos)
