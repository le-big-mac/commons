# Referee b, for part E (mine): twenty-two elements at the prime 7.
# (1) Tool B's list for twenty-two elements with N22's numbers for the powers of 5 (copied from N22's paragraph
#     "The numbers"): is it 3466, 3432, then 2796?
# (2) Tool 1 at one level of 5, exact: seventeen elements (3432, then?) and fourteen elements (3432, then?).
import itertools
from functools import lru_cache
from lists_b import parts, tool1_structures

N5 = dict(zip(range(2, 17), [0, 3, 1, 10, 3, 35, 10, 127, 35, 466, 126, 1733, 462, 6503, 1716]))
OM = dict(zip(range(1, 16), [0, 2, 0, 6, 2, 20, 6, 70, 20, 254, 70, 932, 252, 3466, 924]))
M = 22

def gfactor(sizes):
    v = 2
    for r in sizes:
        if r >= 2:
            v *= N5[r]
    return v

def groups_with_single(maxsize):
    out = []
    for tot in range(7, maxsize + 1):
        for p in parts(tot, 7):
            if p[-1] == 1:
                out.append(p)
    return out

@lru_cache(None)
def W(R):
    if R == 0:
        return 1
    best = 0
    for u in range(1, R + 1):
        if u in OM:
            best = max(best, OM[u] * W(R - u))
    for g in groups_with_single(R):
        best = max(best, gfactor(g) * W(R - sum(g)))
    return best

rows = []
for g in groups_with_single(M):
    R = M - sum(g)
    rows.append((gfactor(g) * W(R), g, R))
rows.sort(reverse=True)
print("(1) Tool B at 7, twenty-two elements, with N22's numbers:", len(rows), "structures; from the top:")
for v, g, R in rows[:8]:
    print("   ", v, g, "R =", R)
assert [v for v, g, R in rows[:5]] == [3466, 3432, 2796, 2796, 2772]
assert rows[0][1] == (13, 4, 1, 1, 1, 1, 1) and rows[1][1] == (16, 1, 1, 1, 1, 1, 1) and rows[0][2] == 0 and rows[1][2] == 0

for m in (17, 14):
    res = tool1_structures(m)
    res.sort(key=lambda t: -t[0])
    seen = []
    print("(2) Tool 1,", m, "elements at one level of 5:", len(res), "structures; the largest numbers of signings bad at 5^k:")
    for t in res:
        if t[0] not in seen:
            seen.append(t[0])
            if len(seen) > 4:
                break
            print("   ", t[0], "(outside sum 0:", t[1], ") full groups", t[2], "other subclasses", t[3])
    top = [t for t in res if t[0] > 2796]
    print("    structures above 2796:", [(t[0], t[2], t[3]) for t in top])
    if m == 17:
        assert [(t[2], t[3]) for t in top] == [(((13, 1, 1, 1, 1),), ())]
    else:
        assert [(t[2], t[3]) for t in top] == [((), (14,))]
