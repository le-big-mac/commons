# Referee n1b, point 5: exact counts (every signing, every divisor of d) of n_d(B) on multisets of 10 to 18 elements
# with one, two, three cells at powers of 5 and 7, against Lemma N3's bound 2^m 2^-(k-1) max(Q_e(M), Q_o(M)).
# Badness at e is tested by reducing the polynomial of class sums modulo the cyclotomic polynomial of e (integers).
import sys, time, random
import numpy as np
from fractions import Fraction as F
from math import comb
import rn1lib as L

t0 = time.time()
random.seed(20261203)


def divisors(n):
    return [e for e in range(1, n + 1) if n % e == 0]


def pmul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def pdiv_exact(num, den):
    num = num[:]
    q = [0] * (len(num) - len(den) + 1)
    assert den[-1] == 1
    for i in range(len(q) - 1, -1, -1):
        c = num[i + len(den) - 1]
        q[i] = c
        for j, y in enumerate(den):
            num[i + j] -= c * y
    assert not any(num)
    return q


CYC = {}


def cyc(e):
    if e not in CYC:
        num = [-1] + [0] * (e - 1) + [1]
        den = [1]
        for f in divisors(e):
            if f < e:
                den = pmul(den, cyc(f))
        CYC[e] = pdiv_exact(num, den)
    return CYC[e]


RED = {}


def red(e):
    """rows r = 0..e-1: the coefficients of x^r modulo the cyclotomic polynomial of e"""
    if e not in RED:
        ph = cyc(e)
        deg = len(ph) - 1
        rows = []
        cur = [1] + [0] * (deg - 1) if deg >= 1 else []
        for r in range(e):
            rows.append(cur[:])
            nxt = [0] + cur
            c = nxt[deg]
            nxt = [nxt[i] - c * ph[i] for i in range(deg)]
            cur = nxt
        RED[e] = np.array(rows, dtype=np.float64).reshape(e, deg)
    return RED[e]


def count(d, classes):
    """classes: dict residue mod d -> number of elements. Returns (n_d, {e: number of signings bad at e})"""
    res = sorted(classes)
    m = sum(classes.values())
    half = 1 << (m - 1)
    idx = np.arange(half, dtype=np.uint32)
    U = np.empty((half, len(res)), dtype=np.float64)
    pos = 0
    for j, r in enumerate(res):
        c = classes[r]
        mask = 0
        fixed = 0
        for b in range(pos, pos + c):
            if b < m - 1:
                mask |= 1 << b
            else:
                fixed = 1
        pos += c
        U[:, j] = 2.0 * (np.bitwise_count(idx & np.uint32(mask)) + fixed) - c
    bad = {}
    for e in divisors(d):
        Rm = red(e)
        if e == 1:
            # Phi_1 = x - 1: remainder is the value at 1
            v = U.sum(axis=1)
            bad[e] = v == 0
        else:
            Msub = np.array([Rm[r % e] for r in res])
            V = U @ Msub
            bad[e] = ~V.any(axis=1)
    keep = bad[d].copy()
    for e in divisors(d):
        if e < d:
            keep &= ~bad[e]
    return 2 * int(keep.sum()), {e: 2 * int(bad[e].sum()) for e in bad}


def parts_le(total, maxcnt, mn):
    """nondecreasing lists of 1..maxcnt numbers >= mn of the parity of mn with sum total"""
    def rec(rem, cnt, lo):
        if cnt == 1:
            if rem >= lo and (rem - lo) % 2 == 0:
                yield (rem,)
            return
        x = lo
        while x * cnt <= rem:
            for rest in rec(rem - x, cnt - 1, x):
                yield (x,) + rest
            x += 2
    for cnt in range(1, maxcnt + 1):
        yield from rec(total, cnt, mn)


def cell_AB(lst, p):
    """2^R a and 2^R b of a cell with the sizes lst (any positive sizes, at most p of them)"""
    if len(lst) < p:
        if any(n % 2 for n in lst):
            return 0, 0
        v = 1
        for n in lst:
            v *= comb(n, n // 2)
        return v, v
    par = lst[0] % 2
    if any(n % 2 != par for n in lst):
        return 0, 0
    a = 0
    for u in range(-min(lst), min(lst) + 1):
        if (u - par) % 2:
            continue
        pr = 1
        for n in lst:
            pr *= comb(n, (n + u) // 2)
        a += pr
    b = 0
    if par == 0:
        b = 1
        for n in lst:
            b *= comb(n, n // 2)
    return a, b


TAB = {p: L.load(p) for p in (5, 7)}


def bound_cmp(p, nd, k, m):
    """(nd <= bound exactly, nd / bound as a float, bound is 0)"""
    t = TAB[p]
    w = t["w"]
    M = m - 2 * (k - 1)
    if M < 2 * p - 2 or (k == 1 and M < 2 * p):
        return nd == 0, 0.0, True
    qe = t["Qe"][M][0] << w
    qo = t["Qo"][M][0] if k >= 2 else 0
    bw = max(qe, qo) << (w * (k - 1))
    lhs = (nd ** w) << w
    return lhs <= bw, L.root_up(F(lhs, bw), w, 12) / 10 ** 12, False


STAT = {}
TOP = {}


def run_one(p, d, cells, where, label):
    """cells: list of size lists; where: list of the residues modulo d/p of the cells"""
    k = len(cells)
    classes = {}
    for c, lst in zip(where, cells):
        ys = list(range(p))
        for y, n in zip(ys, lst):
            classes[c + (d // p) * y] = n
    m = sum(classes.values())
    nd, bad = count(d, classes)
    A = B = 1
    for lst in cells:
        a, b = cell_AB(lst, p)
        A *= a
        B *= b
    assert bad[d] == A, ("all cells flat", cells, bad[d], A)        # the cell description, against the count
    assert nd <= A - B, ("Lemma A3 (ii)", cells, nd, A - B)
    ok, ratio, zero = bound_cmp(p, nd, k, m)
    key = (label, p, d, k)
    s = STAT.setdefault(key, dict(n=0, pos=0, above=0, maxr=0.0, eqA3=0, zero_claim=0, bymsize={}))
    s["n"] += 1
    s["bymsize"][m] = s["bymsize"].get(m, 0) + 1
    if nd > 0:
        s["pos"] += 1
        if nd == A - B:
            s["eqA3"] += 1
    if zero:
        s["zero_claim"] += 1
    if not ok:
        s["above"] += 1
        print("ABOVE THE BOUND:", p, d, cells, where, nd)
    if ratio > s["maxr"]:
        s["maxr"] = ratio
    tk = (p, k)
    TOP.setdefault(tk, []).append((ratio, m, nd, A - B, tuple(cells), d))
    TOP[tk] = sorted(TOP[tk], reverse=True)[:4]
    return nd


def cell_types(p, Rmax):
    """all size lists of a cell that can be flat: all even (1 to p classes), or p odd classes"""
    T = []
    for R in range(2, Rmax + 1):
        if R % 2 == 0:
            for lst in parts_le(R, p, 2):
                T.append((R, lst))
        else:
            for lst in parts_le(R, p, 1):
                if len(lst) == p:
                    T.append((R, lst))
    return T


def lists_k(p, m, k, need_full=True):
    T = cell_types(p, m - 2 * (k - 1))
    out = []

    def rec(i0, left, kk, cur):
        if kk == 0:
            if left == 0 and (not need_full or any(len(x) == p for x in cur)):
                out.append(list(cur))
            return
        for i in range(i0, len(T)):
            R, lst = T[i]
            if R > left - 2 * (kk - 1):
                continue
            cur.append(lst)
            rec(i, left - R, kk - 1, cur)
            cur.pop()

    rec(0, m, k, [])
    return out


LIMIT = float(sys.argv[1]) if len(sys.argv) > 1 else 780.0
# (1) every list of class sizes whose cells can all be flat and with a full cell: p = 5 on Z_25 (cells = classes modulo 5),
#     p = 7 on Z_49 ; one cell also on Z_p
stopped = False
for p, d, sizes in ((5, 25, (10, 12, 14, 16, 18)), (7, 49, (14, 16, 18))):
    for m in sizes:
        for k in (1, 2, 3):
            LL = lists_k(p, m, k)
            for cells in LL:
                if time.time() - t0 > LIMIT:
                    stopped = True
                    break
                run_one(p, d, cells, list(range(k)), "all lists with a full cell")
                if k == 1:
                    run_one(p, p, cells, [0], "all lists with a full cell")
            print("p = %d, m = %d, k = %d: %d lists counted%s; seconds %.1f" % (p, m, k, len(LL), " (STOPPED EARLY)" if stopped else "", time.time() - t0))
            sys.stdout.flush()
# (2) cells at other places of Z_125 (two cells in one class modulo 5, or in two), d = 125
for m in (10, 12, 14):
    for k in (2, 3):
        LL = lists_k(5, m, k)
        random.shuffle(LL)
        for cells in LL[:12]:
            if time.time() - t0 > LIMIT:
                break
            for where in ([0, 5, 10], [0, 1, 2], [0, 5, 1], [3, 8, 24]):
                run_one(5, 125, cells, where[:k], "Z_125, cells at several places")
print("Z_125 done; seconds %.1f" % (time.time() - t0))
# (3) random size lists, any parities (most have no signing bad at d)
for p, d in ((5, 25), (7, 49)):
    for trial in range(150):
        if time.time() - t0 > LIMIT:
            break
        m = random.choice([10, 12, 14, 16] if p == 5 else [14, 16])
        k = random.choice([1, 2, 3])
        # random composition of m into k cells of at least 1, each cell into 1..p classes
        while True:
            cuts = sorted(random.sample(range(1, m), k - 1))
            Rs = [b - a for a, b in zip([0] + cuts, cuts + [m])]
            cells = []
            for R in Rs:
                j = random.randint(1, min(p, R))
                c2 = sorted(random.sample(range(1, R), j - 1))
                cells.append(tuple(sorted(b - a for a, b in zip([0] + c2, c2 + [R]))))
            break
        run_one(p, d, cells, list(range(k)), "random lists, any parities")
print("random lists done; seconds %.1f" % (time.time() - t0))
print()
tot = dict(n=0, pos=0, above=0)
for key in sorted(STAT):
    s = STAT[key]
    for x in tot:
        tot[x] += s[x]
    print("%-32s p = %d, d = %3d, k = %d: %5d multisets (by size %s), %5d with a signing counted in n_d, above the bound: %d, largest n_d/bound %.6f ; n_d = 2^m(prod a - prod b) in %d of those with a signing ; bound 0 by the last line of Lemma N3 in %d" % (
        key[0], key[1], key[2], key[3], s["n"], dict(sorted(s["bymsize"].items())), s["pos"], s["above"], s["maxr"], s["eqA3"], s["zero_claim"]))
print("in all: %d multisets counted, %d with a signing in n_d, %d above the bound" % (tot["n"], tot["pos"], tot["above"]))
print()
print("the largest ratios n_d / bound, for each p and number of cells: (ratio, m, n_d, 2^m(prod a - prod b), lists, d)")
for tk in sorted(TOP):
    for z in TOP[tk]:
        print("p = %d, k = %d: %.6f  m = %d  n_d = %d  2^m(prod a - prod b) = %d  %s  d = %d" % (tk[0], tk[1], z[0], z[1], z[2], z[3], z[4], z[5]))
print("seconds: %.1f" % (time.time() - t0))
