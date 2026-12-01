"""W18: built multisets with a large |Z(C)| (exact counts)."""
import w18lib, itertools
T18 = [558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381]
def crt(a, qa, b, qb):
    return next(v for v in range(a % qa, qa * qb, qa) if v % qb == b % qb)
r81 = [c % 81 for c in T18]
cls = {}
for i, r in enumerate(r81): cls.setdefault(r % 3, []).append(i)
# (6,6,6) with every class (2,1,1,1,1) modulo 5, the doubled class common: sizes (6,3,3,3,3)
best = None
for pat in itertools.permutations([0, 0, 1, 2, 3, 4]):
    if pat > pat[::-1] and False: continue
    r5 = [None] * 18
    for k, idx in cls.items():
        for j, i in enumerate(idx): r5[i] = pat[j]
    C = [crt(r81[i], 81, r5[i], 5) for i in range(18)]
    r = w18lib.analyse(C, 405)
    if best is None or r['Z'] > best[0]: best = (r['Z'], sorted(C), r)
    if r['Z'] >= 8468: break
print('(6,6,6), sizes modulo 5', w18lib.classes(best[1], 5), 'on Z_405:', best[1], '\n   ', best[2], flush=True)
