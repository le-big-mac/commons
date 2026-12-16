# Reader, eighth look: own check of a file for long windows, written from the words of Lemma 3 (section 7 of the
# sixth addendum) and from the brief's description of the files, before opening mine-checkers/.
#
# Lemma 3: a long window W is a block of 4 x 4 x 3 cells of the cube (short side along the axis a, corner w); it
# holds four blocks of 3 x 3 x 3 cells (corner w + o, o = 0 or 1 along each of the two long axes).  Whole numbers
# u(W, c, P) for every long window W, each of its four blocks c and each of the 930 arrangements P of a block, with
#   (1) for every block c of the cube and every arrangement P of it: the sum of u(W, c, P) over the long windows W
#       that hold c is 0 or less.
# A centre at the cell p is charged K/(3 h) in every long window that holds p, h = the number of long windows lying
# the same way that hold p.   V_W(F) = (sum of the charges of the centres of F in W) - (sum over the four blocks c of
# W of u(W, c, F in c)).   Then K |C| <= sum over W of the largest V_W(F) over the arrangements F of W.
#
# The file: box [m, m, m]; K; u = list of [a, w, four lists of 930 numbers]; the four lists belong to the blocks with
# corner w + (o1, o2) along the two long axes in the order (0,0), (0,1), (1,0), (1,1), the lower axis first; the 930
# numbers to the arrangements of a block sorted as whole numbers with the bit 9x + 3y + z for the cell (x, y, z).
#
# usage: python -I -B rdr8_long.py FILE [FILE ...]
import json, sys, time, itertools, os
import numpy as np


def arrangements_masks(cells):
    """all sets of the given cells pairwise three or more steps apart, as whole numbers (bit k for cells[k])"""
    n = len(cells)
    close = [0] * n
    for i in range(n):
        for j in range(n):
            if i != j and sum(abs(cells[i][k] - cells[j][k]) for k in range(3)) <= 2:
                close[i] |= 1 << j
    found = [0]
    for i in range(n):
        ci = close[i]
        found += [s | (1 << i) for s in found if not (s & ci)]
    return found


BLOCK_CELLS = [(x, y, z) for x in range(3) for y in range(3) for z in range(3)]     # bit 9x + 3y + z
BLOCK_ARR = sorted(arrangements_masks(BLOCK_CELLS))                                 # the 930, as whole numbers, sorted
BLOCK_POS = {mk: k for k, mk in enumerate(BLOCK_ARR)}


def long_axes(a):
    return [b for b in range(3) if b != a]


def way(a):
    """for the long windows with the short side along a: their cells (relative), their arrangements as a 0/1 matrix,
    and for each arrangement and each of the four blocks the place of its part among the 930"""
    b1, b2 = long_axes(a)
    size = [4, 4, 4]; size[a] = 3
    cells = list(itertools.product(range(size[0]), range(size[1]), range(size[2])))
    masks = arrangements_masks(cells)
    offs = []
    for o1 in (0, 1):
        for o2 in (0, 1):
            o = [0, 0, 0]; o[b1] = o1; o[b2] = o2
            offs.append(tuple(o))
    # the bit a cell of the long window gives to each block (or nothing)
    bit = []
    for o in offs:
        row = []
        for c in cells:
            d = (c[0] - o[0], c[1] - o[1], c[2] - o[2])
            row.append(1 << (9 * d[0] + 3 * d[1] + d[2]) if all(0 <= v <= 2 for v in d) else 0)
        bit.append(row)
    n = len(masks)
    M = np.zeros((n, len(cells)), dtype=np.int64)
    part = np.zeros((4, n), dtype=np.int64)
    for k, mk in enumerate(masks):
        idx = [i for i in range(len(cells)) if mk >> i & 1]
        M[k, idx] = 1
        for j in range(4):
            part[j, k] = BLOCK_POS[sum(bit[j][i] for i in idx)]
    return cells, offs, M, part


WAYS = None
def ways():
    global WAYS
    if WAYS is None:
        WAYS = [way(a) for a in range(3)]
    return WAYS


def read(path):
    J = json.load(open(path))
    box, K = J["box"], J["K"]
    assert isinstance(box, list) and len(box) == 3 and all(type(v) is int for v in box) and box[0] == box[1] == box[2] and box[0] >= 4, "the box is not a cube of side 4 or more"
    assert type(K) is int and K > 0, "K"
    m = box[0]
    U = {}
    for item in J["u"]:
        assert isinstance(item, list) and len(item) == 3, "an item is not [a, w, four lists]"
        a, w, lists = item
        assert type(a) is int and a in (0, 1, 2), "axis"
        assert isinstance(w, list) and len(w) == 3 and all(type(v) is int for v in w), "corner"
        w = tuple(w)
        assert isinstance(lists, list) and len(lists) == 4, "not four lists"
        for l in lists:
            assert isinstance(l, list) and len(l) == len(BLOCK_ARR) and all(type(v) is int for v in l), "a list is not 930 whole numbers"
            assert all(abs(v) < 2 ** 53 for v in l), "a number too large for this program"
        assert (a, w) not in U, "a long window stands twice"
        U[(a, w)] = np.array(lists, dtype=np.int64)
    want = set()
    for a in range(3):
        rng = [range(m - 3)] * 3
        rng[a] = range(m - 2)
        for w in itertools.product(*rng):
            want.add((a, w))
    assert set(U) == want, "the long windows of the file are not those of the cube: %d missing, %d too many" % (len(want - set(U)), len(set(U) - want))
    return m, K, U, J.get("total")


def holders(m, a, c):
    """the long windows of the way a that hold the block with corner c, each with the block's place among its four"""
    out = []
    offs = ways()[a][1]
    for j, o in enumerate(offs):
        w = (c[0] - o[0], c[1] - o[1], c[2] - o[2])
        ok = True
        for b in range(3):
            top = m - 3 if b == a else m - 4
            if not (0 <= w[b] <= top): ok = False
        if ok: out.append((w, j))
    return out


def test_1(m, U):
    """condition (1): the number of (block, arrangement) at which the sum is above 0, and the largest sum"""
    bad = 0; largest = None
    for c in itertools.product(range(m - 2), repeat=3):
        tot = np.zeros(len(BLOCK_ARR), dtype=np.int64)
        nh = 0
        for a in range(3):
            for w, j in holders(m, a, c):
                tot += U[(a, w)][j]; nh += 1
        assert nh >= 1
        bad += int((tot > 0).sum())
        mx = int(tot.max())
        if largest is None or mx > largest: largest = mx
    return bad, largest


def count_along(m, length, x):
    """how many positions q (0 <= q <= m - length) have q <= x <= q + length - 1"""
    return sum(1 for q in range(m - length + 1) if q <= x <= q + length - 1)


def charges(m, K, a, w):
    cells = ways()[a][0]
    ch = []
    for c in cells:
        h = 1
        for b in range(3):
            h *= count_along(m, 3 if b == a else 4, w[b] + c[b])
        assert h >= 1 and K % (3 * h) == 0, "K is no multiple of 3 h"
        ch.append(K // (3 * h))
    return np.array(ch, dtype=np.int64)


def values(m, K, U, a, w):
    cells, offs, M, part = ways()[a]
    v = M @ charges(m, K, a, w)
    u = U[(a, w)]
    for j in range(4):
        v = v - u[j][part[j]]
    return v


def ceiling(path):
    m, K, U, total_file = read(path)
    bad, largest = test_1(m, U)
    assert bad == 0, "(1) fails at %d places (the largest sum %d)" % (bad, largest)
    total = 0
    for (a, w) in sorted(U):
        total += int(values(m, K, U, a, w).max())
    return m, K, len(U), total, total_file, largest


if __name__ == "__main__":
    t0 = time.time()
    W = ways()
    print("arrangements of a block: %d; of a long window, short side along 0, 1, 2: %s; %.0f s" % (len(BLOCK_ARR), [w[2].shape[0] for w in W], time.time() - t0), flush=True)
    for p in sys.argv[1:]:
        t0 = time.time()
        try:
            m, K, nW, total, total_file, largest = ceiling(p)
        except AssertionError as e:
            print("%-14s REFUSED: %s" % (os.path.basename(p), e), flush=True); continue
        print("%-14s cube of side %d, K = %d, long windows %d; (1) holds at every block and arrangement (the largest sum %d); the sum of the largest values is %d (the file says %s: %s); so at most %d centres (%.4f); %.0f s" % (
            os.path.basename(p), m, K, nW, largest, total, total_file, "the same" if total == total_file else "NOT THE SAME", total // K, total / K, time.time() - t0), flush=True)
