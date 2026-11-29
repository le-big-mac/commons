"""1. the brief's multiset; 2. my counter against a direct evaluation in complex floating point on small random multisets."""
import numpy as np, cmath, random, itertools
from refcount import Eng, divisors, analyse
B = [12090, 6930, 8010, 12015, 9156, 8442, 9730, 1008, 8250, 4914, 8160, 9240, 10010, 14805, 12375]; n = 15015
eng = Eng(15)
split, N, II, III, tot, ok, bv = analyse(eng, B, n)
print('brief multiset: split', split, 'N', N, 'II', II, 'III', III, 'total', tot, 'below-split check', ok)
print('by divisor (signings bad at d, both signs):', {d: 2 * int(v.sum()) for d, v in bv.items() if v.any()})
rnd = random.Random(5); cases = 0; diffs = 0; nonempty = 0
for trial in range(400):
    m = rnd.choice([4, 5, 6, 7, 8, 9]); n = rnd.choice([9, 15, 21, 27, 35, 45, 63, 75, 105, 135, 175, 225, 315])
    if rnd.random() < 0.5: B = [rnd.randrange(n) for _ in range(m)]
    else:
        base = [rnd.randrange(n) for _ in range(3)]; B = [(rnd.choice(base) + rnd.choice([0, 0, n // 3, n // 5 if n % 5 == 0 else 0, n // 7 if n % 7 == 0 else 0, 2 * n // 3])) % n for _ in range(m)]
    e = Eng(m, seed=trial)
    for d in divisors(n):
        mine = e.badvec(B, d, n); z = cmath.exp(2j * cmath.pi / d); vals = np.array([z ** (b % d) for b in B])
        direct = np.abs(e.E @ vals) < 1e-9
        cases += 1; diffs += int((mine != direct).any()); nonempty += int(mine.any())
print('pairs (multiset, divisor) compared with floating point:', cases, 'with a bad signing:', nonempty, 'different:', diffs)
