"""Referee copy B: Statement 3 (d), first half: the neighbours of the product of the two chains on Z_35.
One pair moved to another residue (10 pairs x 34 residues), one element moved (10 x 34).  Exact, by the sums at
the distinct residues (engB, mode 'sums')."""
import time
from fractions import Fraction as Fr
from engB import analyse, NS
prod = [7 * i for i in (1, 2, 3, 4) for _ in range(2)] + [5 * x for x in range(1, 7) for _ in range(2)]
k0 = analyse(prod, 35)['K_same']; print("product:", k0)
t = time.time()
for kind in ('pair moved', 'element moved'):
    n = 0; above = 0; equal = 0; best = None; seen = set(); bestN35 = (Fr(0), None)
    for a in sorted(set(prod)):
        for b in range(35):
            if b == a: continue
            D = list(prod); D.remove(a)
            if kind == 'pair moved': D.remove(a); D += [b, b]
            else: D += [b]
            key = tuple(sorted(D)); assert key not in seen; seen.add(key)
            res = analyse(D, 35); k = res['K_same']; n += 1
            above += k > k0; equal += k == k0
            if best is None or k > best[0]: best = (k, key)
            if NS(D, 35, 5, 1) and res['N'][35] > bestN35[0]: bestN35 = (res['N'][35], key)
    print(f"{kind}: {n} decorations (all different), K_same above the product: {above}, equal: {equal}; largest: {best[0]} = {float(best[0]):.10f} at {best[1]}")
    print(f"   largest share N_35 among those with NS(5,1): {bestN35[0]} at {bestN35[1]}")
print(f"{time.time() - t:.0f} s")
