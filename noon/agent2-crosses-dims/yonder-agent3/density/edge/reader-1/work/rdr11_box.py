# Reader, eleventh look: the bookkeeping of Lemma 6 tried by brute force on single boxes, apart from the lemma's count.
# For one box every long window gets its numbers by the proof's rule (its class from its place, the far sides as
# mirror images: g(W, j, P) = U(a, w, j^S, P^S)); every window's largest value and every block's largest rest are
# reckoned and added up window by window and block by block (the charges from the box itself); the total is held
# against the polynomial of rdr11_long.py at the box.  Then arrangements are put through:
#     K |C| = the sum of the blocks' charges = the sum of the windows' values and the blocks' rests,
#     every window at or below its largest value, every block at or below its largest rest.
# A window's largest value depends on its numbers alone; it is reckoned once for each (way, class, set of far axes)
# and used again where the same numbers come back (the same reckoning, not the lemma's claim that it is T(a, w)).
#
# usage: python -I -B rdr11_box.py FILE.json ARRS.json m,n,h [m,n,h ...]
#   ARRS.json: {"m,n,h": [[name, [cells]], ...]} arrangements to put through (made by rdr11_arrs.py); "-" for none
import json, sys, os, time, itertools
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rdr11_long as L

NA = L.NA
MEMO = {}          # (a, w, S) -> (the four lists g(., j, .), the largest value)
ROW = {}           # a -> {the arrangement of a long window as a whole number over its cells: its place among the 90,372}


def rows(a):
    if a not in ROW:
        cells, parts, M = L.way(a)
        wt = np.array([1 << i for i in range(len(cells))], dtype=np.int64)
        ROW[a] = {int(v): k for k, v in enumerate(M @ wt)}
    return ROW[a]


def numbers_of(D, U, a, w, S):
    key = (a, w, S)
    if key not in MEMO:
        perm = list(range(NA))
        for i in S: perm = [L.PERM[i][k] for k in perm]            # P -> P^S
        g = []
        for j in range(4):
            jS = j
            for i in S: jS = L.mirror_j(a, jS, i)
            u = U[(a, w, jS)]
            g.append([u[perm[k]] for k in range(NA)])
        MEMO[key] = (g, L.largest_window(a, g[0], g[1], g[2], g[3]))
    return MEMO[key]


def run(D, K, U, poly, box, arrs):
    t0 = time.time()
    N = box; I = D + 1
    assert all(v >= 3 for v in N)
    wins = []                                  # (a, p, w, S)
    acc = {}                                   # block corner -> the 930 sums of g(W, j, .) over the (W, j) that hold it
    total_w = 0
    holders = {}
    for a in range(3):
        e = [L.side(a, i) for i in range(3)]
        for p in itertools.product(*[range(N[i] - e[i] + 1) for i in range(3)]):
            w = []; S = []
            for i in range(3):
                near = p[i] <= D; far = N[i] - e[i] - p[i] <= D
                assert not (near and far), "a window both near and far"
                if near: w.append(p[i])
                elif far: w.append(N[i] - e[i] - p[i]); S.append(i)
                else: w.append(I)
            w = tuple(w); S = tuple(S)
            g, best = numbers_of(D, U, a, w, S)
            total_w += best
            wins.append((a, p, w, S))
            for j in range(4):
                o = L.corner_of(a, j); q = (p[0] + o[0], p[1] + o[1], p[2] + o[2])
                if q not in acc: acc[q] = [0] * NA; holders[q] = 0
                A = acc[q]; gj = g[j]
                for k in range(NA): A[k] += gj[k]
                holders[q] += 1
    blocks = list(itertools.product(*[range(N[i] - 2) for i in range(3)]))
    assert set(acc) == set(blocks), "a block that no window holds"
    # the charges from the box itself: a cell lies in b blocks
    bcount = [[sum(1 for q in range(N[i] - 2) if q <= x <= q + 2) for x in range(N[i])] for i in range(3)]
    def charge_list(q):
        sh = {}
        for c in L.CELLS:
            b = bcount[0][q[0] + c[0]] * bcount[1][q[1] + c[1]] * bcount[2][q[2] + c[2]]
            assert K % b == 0
            sh[c] = K // b
        return [sum(sh[c] for c in L.CELLS if m >> (9 * c[0] + 3 * c[1] + c[2]) & 1) for m in L.ARR]
    rest = {}; total_b = 0; CH = {}
    for q in blocks:
        ch = charge_list(q); CH[q] = ch
        A = acc[q]
        r = max(ch[k] - A[k] for k in range(NA))
        rest[q] = r; total_b += r
    total = total_w + total_b
    pv = L.value(poly, N)
    print("box %s: %d long windows (%d different sets of numbers), %d blocks (held by %d to %d windows); the windows' largest values and the blocks' largest rests add up to K times %s; the polynomial says K times %s: %s; so at most %d centres; %.0f s" % (
        "x".join(map(str, N)), len(wins), len({(a, w, S) for a, p, w, S in wins}), len(blocks), min(holders.values()), max(holders.values()), L.cut(Fr(total, K), 6), L.cut(Fr(pv, K), 6),
        "THE SAME" if total == pv else "NOT THE SAME (the box's own total less the polynomial: K times %s)" % L.cut(Fr(total - pv, K), 6), total // K, time.time() - t0), flush=True)
    ok_all = total == pv
    # arrangements
    nbad = 0; over = 0; sizes = []
    for name, cells in arrs:
        C = set(tuple(c) for c in cells)
        assert len(C) == len(cells) and all(0 <= c[i] < N[i] for c in C for i in range(3)), name
        assert all(abs(c[0] - d[0]) + abs(c[1] - d[1]) + abs(c[2] - d[2]) >= 3 for c, d in itertools.combinations(sorted(C), 2)), "not an arrangement: " + name
        sum_ch = 0; sum_rest = 0; sum_win = 0; win_ok = True; blk_ok = True
        for q in blocks:
            m = 0
            for c in L.CELLS:
                if (q[0] + c[0], q[1] + c[1], q[2] + c[2]) in C: m |= 1 << (9 * c[0] + 3 * c[1] + c[2])
            k = L.POS[m]
            sum_ch += CH[q][k]
            r = CH[q][k] - acc[q][k]
            sum_rest += r
            if r > rest[q]: blk_ok = False
        for a, p, w, S in wins:
            cells_a, parts, M = L.way(a)
            m = 0
            for i, c in enumerate(cells_a):
                if (p[0] + c[0], p[1] + c[1], p[2] + c[2]) in C: m |= 1 << i
            row = rows(a)[m]
            g, best = MEMO[(a, w, S)]
            v = sum(g[j][parts[j][row]] for j in range(4))
            sum_win += v
            if v > best: win_ok = False
        good = sum_ch == K * len(C) and sum_rest + sum_win == K * len(C) and win_ok and blk_ok
        if not good:
            nbad += 1
            print("    FAILS: %s (%d centres): charges K times |C|: %s; values and rests K times |C|: %s; every window at or below its largest: %s; every block: %s" % (name, len(C), sum_ch == K * len(C), sum_rest + sum_win == K * len(C), win_ok, blk_ok), flush=True)
        if K * len(C) > total: over += 1
        sizes.append(len(C))
    if arrs:
        print("    arrangements put through: %d (from %d to %d centres; a seventh of the cells %.2f); failing: %d; with more centres than the box's total allows: %d; %.0f s" % (
            len(arrs), min(sizes), max(sizes), N[0] * N[1] * N[2] / 7, nbad, over, time.time() - t0), flush=True)
    return ok_all and nbad == 0 and over == 0


if __name__ == "__main__":
    path, arrpath = sys.argv[1], sys.argv[2]
    D, K, U = L.read(path)
    bad = L.test_M(D, U)
    print("%s: D = %d; (M): %s" % (os.path.basename(path), D, "holds" if not bad else "FAILS in %d cases" % len(bad)), flush=True)
    T = L.all_T(D, U); T0 = L.all_T0(D, K, U); poly = L.polynomial(D, K, T, T0)
    ARRS = json.load(open(arrpath)) if arrpath != "-" else {}
    ok = True
    for arg in sys.argv[3:]:
        box = tuple(int(v) for v in arg.split(","))
        ok &= run(D, K, U, poly, box, ARRS.get(arg, []))
    print("every box: the same total as the polynomial and no arrangement failing: %s" % ok)
