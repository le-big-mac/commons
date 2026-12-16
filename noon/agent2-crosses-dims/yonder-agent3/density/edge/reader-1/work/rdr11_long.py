# Reader, eleventh look: own check of a file of numbers of depth D for long windows, written from the words of
# section 2 of the ninth addendum (Lemma 6) and from the brief's description of the file, before mine-checkers/ was
# opened.  Python's whole numbers and fractions only (no floating point, no 64-bit numbers for the file's numbers).
#
# The file: D; K; U = a list of [a, [w_0, w_1, w_2], j, 930 whole numbers]: a the way the long window lies (its short
# side along the axis a); each w_i one of 0, ..., D or D + 1 (standing for I); j which of the window's four blocks
# (j = 2 * (the block's corner along the lower long axis) + (that along the higher)); the 930 numbers belong to the 930
# arrangements of a block, written as whole numbers (bit 9x + 3y + z for the cell (x, y, z)) and sorted.
#
# Section 2:  (M) if w_i = I then U(a, w, j, P) = U(a, w, j', P'), j' and P' mirrored along the axis i (the block's
#                 corner inside the window goes from o_i to e_i(a) - 3 - o_i; a cell c goes to 2 - c_i at the place i);
#   T(a, w) = the largest, over the 90,372 arrangements F of a long window lying the way a, of the sum over j of U(a, w, j, F|j);
#   T0(t), t_i one of 0, ..., D + 1, C (= D + 2): the largest, over the 930 arrangements P of a block, of
#       K * (sum over the centres c of P of 1/(h_0 h_1 h_2)) - the sum of U(a, w, j, P) over all ways a and all j
#       with t_i - o_i >= 0 for every i (C - o_i counts as >= 0), o the corner of the j-th block in a window lying the
#       way a; h_i = 3 if t_i = C, min(t_i + c_i, 2) + 1 otherwise; w_i = t_i - o_i if that is a number D or less,
#       w_i = I otherwise;
#   Lemma 6: K |C| <= sum over a, w of T(a, w) prod_i n_i(a, w) + sum over t of T0(t) prod_i m_i(t),
#       n_i = 2 if w_i is a number, N_i - e_i(a) - 2D - 1 if w_i = I;  m_i = 2 if t_i is a number, N_i - 2D - 6 if t_i = C.
#
# usage: python -I -B rdr11_long.py FILE [FILE ...]
import json, sys, os, time, itertools
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rdr8_long as lg            # the reader's listing of the arrangements of a block and of a long window (eighth look)

ARR = lg.BLOCK_ARR                 # the 930 arrangements of a block as whole numbers, sorted
POS = lg.BLOCK_POS
NA = len(ARR)
CELLS = lg.BLOCK_CELLS


def side(a, i): return 3 if i == a else 4


def mirror_perm(i):
    """for every arrangement of a block (by its place among the 930) the place of its mirror image along the axis i"""
    out = []
    for m in ARR:
        img = 0
        for c in CELLS:
            if m >> (9 * c[0] + 3 * c[1] + c[2]) & 1:
                d = list(c); d[i] = 2 - d[i]
                img |= 1 << (9 * d[0] + 3 * d[1] + d[2])
        out.append(POS[img])
    return out


PERM = [mirror_perm(i) for i in range(3)]


def corner_of(a, j):
    """the corner of the j-th block inside a long window lying the way a"""
    b1, b2 = [i for i in range(3) if i != a]
    o = [0, 0, 0]; o[b1] = j >> 1; o[b2] = j & 1
    return tuple(o)


def mirror_j(a, j, i):
    """j mirrored along the axis i: the corner goes from o_i to e_i(a) - 3 - o_i"""
    o = list(corner_of(a, j)); o[i] = side(a, i) - 3 - o[i]
    b1, b2 = [k for k in range(3) if k != a]
    assert o[a] == 0
    return 2 * o[b1] + o[b2]


WAYS = {}
def way(a):
    """the four lists of the places (among the 930) of F|0, F|1, F|2, F|3 for the 90,372 arrangements F of a long window lying the way a"""
    if a not in WAYS:
        cells, offs, M, part = lg.way(a)
        assert [tuple(o) for o in offs] == [corner_of(a, j) for j in range(4)]
        WAYS[a] = (cells, [part[j].tolist() for j in range(4)], M)
    return WAYS[a]


def read(path):
    J = json.load(open(path))
    D, K = J["D"], J["K"]
    assert type(D) is int and D >= 1, "D"
    assert type(K) is int and K >= 1 and K % 216 == 0, "K must be a whole number, 1 or more, that 216 divides"
    I = D + 1
    U = {}
    assert isinstance(J["U"], list)
    for item in J["U"]:
        assert isinstance(item, list) and len(item) == 4, "an entry is not [a, w, j, numbers]"
        a, w, j, nums = item
        assert type(a) is int and a in (0, 1, 2), "a"
        assert isinstance(w, list) and len(w) == 3 and all(type(v) is int and 0 <= v <= I for v in w), "a class is not three places"
        assert type(j) is int and j in (0, 1, 2, 3), "j"
        assert isinstance(nums, list) and len(nums) == NA and all(type(v) is int for v in nums), "a list is not 930 whole numbers"
        key = (a, tuple(w), j)
        assert key not in U, "a list stands twice: %s" % (key,)
        U[key] = nums
    want = {(a, w, j) for a in range(3) for w in itertools.product(range(I + 1), repeat=3) for j in range(4)}
    assert set(U) == want, "the lists are not those of every way, class and j: %d missing, %d too many" % (len(want - set(U)), len(set(U) - want))
    return D, K, U


def test_M(D, U):
    """the (a, w, i) at which (M) fails, with the number of (j, P) that fail"""
    I = D + 1; bad = []
    for a in range(3):
        for w in itertools.product(range(I + 1), repeat=3):
            for i in range(3):
                if w[i] != I: continue
                n = 0
                for j in range(4):
                    u = U[(a, w, j)]; v = U[(a, w, mirror_j(a, j, i))]; pm = PERM[i]
                    n += sum(1 for k in range(NA) if u[k] != v[pm[k]])
                if n: bad.append((a, w, i, n))
    return bad


def largest_window(a, u0, u1, u2, u3):
    cells, parts, M = way(a)
    return max(u0[i] + u1[j] + u2[k] + u3[l] for i, j, k, l in zip(parts[0], parts[1], parts[2], parts[3]))


def all_T(D, U):
    I = D + 1; T = {}
    for a in range(3):
        for w in itertools.product(range(I + 1), repeat=3):
            T[(a, w)] = largest_window(a, U[(a, w, 0)], U[(a, w, 1)], U[(a, w, 2)], U[(a, w, 3)])
    return T


def all_T0(D, K, U):
    I = D + 1; C = D + 2; T0 = {}
    for t in itertools.product(range(C + 1), repeat=3):
        # K / (h_0 h_1 h_2) for the 27 cells
        share = {}
        for c in CELLS:
            h = 1
            for i in range(3):
                h *= 3 if t[i] == C else min(t[i] + c[i], 2) + 1
            assert K % h == 0
            share[c] = K // h
        lists = []
        for a in range(3):
            for j in range(4):
                o = corner_of(a, j)
                if not all(t[i] == C or t[i] - o[i] >= 0 for i in range(3)): continue
                w = tuple((t[i] - o[i]) if (t[i] != C and t[i] - o[i] <= D) else I for i in range(3))
                lists.append(U[(a, w, j)])
        best = None
        for k, m in enumerate(ARR):
            v = sum(share[c] for c in CELLS if m >> (9 * c[0] + 3 * c[1] + c[2]) & 1)
            for l in lists: v -= l[k]
            if best is None or v > best: best = v
        T0[t] = best
    return T0


def poly_mul(p, axis, const):
    """p times (N_axis + const); p a dict {tuple of axes: number}"""
    out = {}
    for key, v in p.items():
        k2 = tuple(sorted(key + (axis,)))
        out[k2] = out.get(k2, 0) + v
        if const: out[key] = out.get(key, 0) + v * const
    return out


def polynomial(D, K, T, T0):
    """the right-hand side of Lemma 6 as a polynomial in N_0, N_1, N_2: {tuple of axes: coefficient (a whole number)}"""
    I = D + 1; C = D + 2; total = {}
    for (a, w), tv in T.items():
        p = {(): tv}
        for i in range(3):
            if w[i] == I: p = poly_mul(p, i, -side(a, i) - 2 * D - 1)
            else: p = {k: 2 * v for k, v in p.items()}
        for k, v in p.items(): total[k] = total.get(k, 0) + v
    for t, tv in T0.items():
        p = {(): tv}
        for i in range(3):
            if t[i] == C: p = poly_mul(p, i, -2 * D - 6)
            else: p = {k: 2 * v for k, v in p.items()}
        for k, v in p.items(): total[k] = total.get(k, 0) + v
    return {k: total.get(k, 0) for k in [(0, 1, 2), (0, 1), (0, 2), (1, 2), (0,), (1,), (2,), ()]}


def value(poly, box):
    tot = 0
    for key, v in poly.items():
        for i in key: v *= box[i]
        tot += v
    return tot


def check(path):
    D, K, U = read(path)
    bad = test_M(D, U)
    assert not bad, "(M) fails in %d cases (a class, an axis); the first: way %d, class %s, axis %d, at %d of its numbers" % (len(bad), bad[0][0], bad[0][1], bad[0][2], bad[0][3])
    T = all_T(D, U); T0 = all_T0(D, K, U)
    return D, K, U, T, T0, polynomial(D, K, T, T0)


NAME = {(0, 1, 2): "N0 N1 N2", (0, 1): "N0 N1", (0, 2): "N0 N2", (1, 2): "N1 N2", (0,): "N0", (1,): "N1", (2,): "N2", (): "1"}
def cut(q, k):
    s = "-" if q < 0 else ""; q = abs(q)
    return "%s%d.%0*d" % (s, q.numerator // q.denominator, k, (q.numerator * 10 ** k // q.denominator) % 10 ** k)


if __name__ == "__main__":
    for path in sys.argv[1:]:
        t0 = time.time()
        try:
            D, K, U, T, T0, poly = check(path)
        except AssertionError as e:
            print("%s REFUSED: %s" % (os.path.basename(path), e), flush=True); continue
        print("%s: D = %d; K has %d digits and 216 divides it; %d lists; (M) holds in every class with an I; %d values T and %d values T0 reckoned; every side %d or more; %.0f s" % (
            os.path.basename(path), D, len(str(K)), len(U), len(T), len(T0), 2 * D + 6, time.time() - t0), flush=True)
        for key in poly:
            c = Fr(poly[key], K)
            print("    %-9s %s   (cut off: %s)" % (NAME[key], c if c.denominator < 10 ** 12 else "(a fraction of %d digits over %d digits)" % (len(str(c.numerator)), len(str(c.denominator))), cut(c, 9)), flush=True)
        json.dump({"D": D, "K": str(K), "coefficients": {"".join(map(str, k)): "%d/%d" % (Fr(v, K).numerator, Fr(v, K).denominator) for k, v in poly.items()}}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rdr11-" + os.path.basename(path)[:-5] + ".poly.json"), "w"))
