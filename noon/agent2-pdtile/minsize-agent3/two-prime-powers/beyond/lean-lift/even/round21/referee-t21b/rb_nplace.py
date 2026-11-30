# number of pairs (structure without a U-piece of one element, placement of S_3, S_5, S_7 by piece index, with room)
from itertools import product
M = 21
SZ = {3: 2, 5: 4, 7: 6}
def parts(total, least, largest=None):
    if largest is None: largest = total
    if total == 0:
        yield (); return
    for x in range(min(total, largest), least - 1, -1):
        for rest in parts(total - x, least, x): yield (x,) + rest
def parts_exact(total, count, least, largest=None):
    if largest is None: largest = total
    if count == 0:
        if total == 0: yield ()
        return
    for x in range(min(total, largest), least - 1, -1):
        for rest in parts_exact(total - x, count - 1, least, x): yield (x,) + rest
for q in (11, 13, 17, 19):
    n = 0; ns = 0
    for k in range(0, q + 1):
        r = q - k
        for tT in range(2 * r, M - k + 1):
            for T in parts_exact(tT, r, 2):
                for U in parts(M - k - tT, 2):
                    ns += 1
                    sizes = list(T) + list(U)
                    for pl in product([None] + list(range(len(sizes))), repeat=3):
                        used = {}
                        for p, c in zip((3, 5, 7), pl):
                            if c is not None: used[c] = used.get(c, 0) + SZ[p]
                        if all(used[c] <= sizes[c] for c in used): n += 1
    print("q = %d: structures without a U-piece of one element: %d; with placements by piece index: %d" % (q, ns, n))
