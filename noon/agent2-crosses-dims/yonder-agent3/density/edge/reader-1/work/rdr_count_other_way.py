# Reader: the numbers of fillings counted another way (no listing): sets of cells pairwise three or more
# steps apart = independent sets of the graph "less than three steps apart"; count(S) = count(S - v) + count(S - N[v]).
import sys
from functools import lru_cache
def count(cells):
    n = len(cells)
    nb = []
    for i, a in enumerate(cells):
        m = 0
        for j, b in enumerate(cells):
            if abs(a[0]-b[0]) + abs(a[1]-b[1]) + abs(a[2]-b[2]) < 3:
                m |= 1 << j
        nb.append(m)
    sys.setrecursionlimit(10000)
    @lru_cache(maxsize=None)
    def c(mask):
        if mask == 0:
            return 1
        v = mask.bit_length() - 1
        return c(mask & ~(1 << v)) + c(mask & ~nb[v])
    return c((1 << n) - 1)
print("parts 2 x 3 x 4:", count([(u, v, z) for u in range(2) for v in range(3) for z in range(4)]))
print("windows 3 x 3 x 4:", count([(u, v, z) for u in range(3) for v in range(3) for z in range(4)]))
print("states 4 x 2 x 4:", count([(u, v, z) for u in range(4) for v in range(2) for z in range(4)]))
print("corner beams 4 x 3 x 4:", count([(u, v, z) for u in range(4) for v in range(3) for z in range(4)]))
