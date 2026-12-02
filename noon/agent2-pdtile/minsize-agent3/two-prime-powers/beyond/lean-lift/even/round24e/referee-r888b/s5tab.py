# Referee's own table for Remark X (X2): the largest S5(k) over the ways k of each heavy list, by the formula
# written from the statement (differences d, dp over everything that the sizes allow, not only 0 and +-2).
from lib888 import s5_formula, lst, add, LARGE

N24 = [((6, 6, 4, 4, 4), 30928), ((8, 4, 4, 4, 4), 30784), ((10, 4, 4, 4, 2), 29800), ((6, 6, 6, 4, 2), 29056), ((8, 6, 4, 4, 2), 28936),
       ((12, 4, 4, 2, 2), 28552), ((10, 6, 4, 2, 2), 28216), ((14, 4, 2, 2, 2), 27616), ((16, 2, 2, 2, 2), 26984), ((8, 6, 6, 2, 2), 27256),
       ((8, 8, 4, 2, 2), 27144), ((12, 6, 2, 2, 2), 27096), ((10, 8, 2, 2, 2), 26696)]
WITHOUT_P24 = {(12, 4, 4, 2, 2): 28584, (14, 4, 2, 2, 2): 27904, (16, 2, 2, 2, 2): 27368, (12, 6, 2, 2, 2): 27126}

def rows(total, caps):
    if len(caps) == 1:
        if total <= caps[0]:
            yield (total,)
        return
    for x in range(min(total, caps[0]) + 1):
        for rest in rows(total - x, caps[1:]):
            yield (x,) + rest

allways = 0
out = []
for L, nb in N24:
    best = (-1, None)
    n = 0
    nz = 0
    for k1 in rows(8, L):
        r1 = tuple(a - b for a, b in zip(L, k1))
        for k2 in rows(8, r1):
            k3 = tuple(a - b for a, b in zip(r1, k2))
            n += 1
            v, used = s5_formula(k1, k2, k3, full=True)
            anyl = any(lst(add(a, b)) in LARGE for a, b in ((k1, k2), (k1, k3), (k2, k3)))
            assert anyl or v == 0, (k1, k2, k3, v)
            assert all(abs(d) in (0, 2) and abs(dp) in (0, 2) for d, dp in used)
            if v:
                nz += 1
            if v > best[0]:
                best = (v, (k1, k2, k3))
    allways += n
    out.append((L, nb, n, nz, best))
    print(L, "| N24 (b)", nb, "| ways", n, "| ways with S5 > 0", nz, "| largest S5", best[0], "at", best[1], "| N24 (b) + largest S5", nb + best[0],
          ("| without N24's Proposition P24: %d + %d = %d" % (WITHOUT_P24[L], best[0], WITHOUT_P24[L] + best[0])) if L in WITHOUT_P24 else "", flush=True)
print("ways in all:", allways)
print("largest S5 by list:", [b[0] for (_, _, _, _, b) in out])
print("sums:", [nb + b[0] for (_, nb, _, _, b) in out])
print("asserted for every way: S5 = 0 unless a union has a large list; only differences 0 and +-2 give signings")
