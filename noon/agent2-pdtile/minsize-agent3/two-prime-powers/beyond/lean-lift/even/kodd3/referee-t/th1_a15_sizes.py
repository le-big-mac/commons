# The author's line for Z_15 (sizes 5 to 8 only) recomputed, and the same by size for all sizes.  Referee's own program.
import itertools
from collections import Counter
import th1_lib as L
ps = (3, 5); pts = L.all_points(ps)
full = Counter(); eq = Counter(); ex = {}
for k in range(1, 16):
    for O in itertools.combinations(pts, k):
        r = L.rank(O, ps); A = L.A_by_ranks(O, ps, r)
        if A == ps:
            full[k] += 1
            if r == 5: eq[k] += 1
            else: ex.setdefault(k, Counter())[r - 5] += 1
print("Z_15, by size: subsets with A(O) = both primes:", dict(full))
print("  equality sets by size:", dict(eq))
print("  rank excess by size:", {k: dict(sorted(v.items())) for k, v in ex.items()})
s = range(5, 9)
tot = Counter()
for k in s:
    tot.update(ex.get(k, {}))
print(f"  sizes 5 to 8 only: A(O) = both primes in {sum(full[k] for k in s)}; equality in {sum(eq[k] for k in s)}; rank excess {dict(sorted(tot.items()))}")
