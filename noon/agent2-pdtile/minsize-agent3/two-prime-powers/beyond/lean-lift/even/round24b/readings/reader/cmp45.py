# is Z20's Fact 8 (a) modulo 2025 the class of twenty of section 43's multiset (divided by 3) modulo 2025?
from collections import Counter
B = [45270, 45826, 45826, 117603, 117603, 123045, 144075, 159401, 159401, 167160, 176247, 185604, 185604, 210579, 210579, 237630, 254022, 260715, 261378, 261378, 284727, 303312, 378282, 396867]
F = [1717, 5654, 5654, 5879, 5879, 7503, 7503, 9020, 9420, 9550, 10203, 10203, 10360, 10507, 11980, 12127, 12422, 12790, 12822, 13462]
C = sorted((b // 3) % 2025 for b in B if b % 3 == 0)
G = sorted(x % 2025 for x in F)
print(len(C), len(G)); print(C); print(G); print('equal as multisets modulo 2025:', C == G)
for m in (3, 9, 5, 25, 7):
    print('Fact 8 (a) mod', m, sorted(Counter(x % m for x in F).values(), reverse=True))
# an affine map?  try all units u and shifts t modulo 2025 (only if not equal)
if C != G:
    from math import gcd
    cc = Counter(C); found = False
    for u in range(1, 2025):
        if gcd(u, 2025) != 1: continue
        g0 = [(u * x) % 2025 for x in G]
        for t in set((c - g0[0]) % 2025 for c in C):
            if Counter((y + t) % 2025 for y in g0) == cc: print('affine image: u, t =', u, t); found = True; break
        if found: break
    print('affine image found:', found)
