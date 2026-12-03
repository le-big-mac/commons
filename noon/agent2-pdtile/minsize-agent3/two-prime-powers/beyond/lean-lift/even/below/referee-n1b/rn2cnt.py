# Second look, referee n1b: counts for Remark N10 (2) and (4).
# Counter 1 (as at the first look): every signing, every divisor of d, badness by reduction modulo the cyclotomic polynomial.
# Counter 2: every vector of class sums with its number of signings (the character sums depend on the class sums only),
#            the same badness test; held against counter 1 on the lists of 10 to 16 elements below.
import sys, time, itertools
import numpy as np
from math import comb

t0 = time.time()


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
        cc = num[i + len(den) - 1]
        q[i] = cc
        for j, y in enumerate(den):
            num[i + j] -= cc * y
    assert not any(num)
    return q


CYC, RED = {}, {}


def cyc(e):
    if e not in CYC:
        num = [-1] + [0] * (e - 1) + [1]
        den = [1]
        for f in divisors(e):
            if f < e:
                den = pmul(den, cyc(f))
        CYC[e] = pdiv_exact(num, den)
    return CYC[e]


def red(e):
    if e not in RED:
        ph = cyc(e)
        deg = len(ph) - 1
        rows = []
        cur = [1] + [0] * (deg - 1)
        for r in range(e):
            rows.append(cur[:])
            nxt = [0] + cur
            cc = nxt[deg]
            cur = [nxt[i] - cc * ph[i] for i in range(deg)]
        RED[e] = np.array(rows, dtype=np.float64).reshape(e, deg)
    return RED[e]


def count1(d, classes):
    """every signing: (n_d, number bad at d and not at 1, number bad at d)"""
    res = sorted(classes)
    m = sum(classes.values())
    half = 1 << (m - 1)
    idx = np.arange(half, dtype=np.uint32)
    U = np.empty((half, len(res)), dtype=np.float32)
    pos = 0
    for j, r in enumerate(res):
        cc = classes[r]
        mask = 0
        fixed = 0
        for b in range(pos, pos + cc):
            if b < m - 1:
                mask |= 1 << b
            else:
                fixed = 1
        pos += cc
        U[:, j] = 2.0 * (np.bitwise_count(idx & np.uint32(mask)) + fixed) - cc
    bad = {}
    for e in divisors(d):
        if e == 1:
            bad[e] = U.sum(axis=1) == 0
        else:
            Msub = np.array([red(e)[r % e] for r in res], dtype=np.float32)
            bad[e] = ~(U @ Msub).any(axis=1)
    keep = bad[d].copy()
    for e in divisors(d):
        if e < d:
            keep &= ~bad[e]
    return 2 * int(keep.sum()), 2 * int((bad[d] & ~bad[1]).sum()), 2 * int(bad[d].sum())


def count2(d, classes, chunk=200000):
    """every vector of class sums with its multiplicity: (n_d, number bad at d and not at 1, number bad at d)"""
    res = sorted(classes, key=lambda r: classes[r])          # small classes first (inner)
    sizes = [classes[r] for r in res]
    # inner block: as many classes as fit in the chunk
    V = 1
    nin = 0
    while nin < len(res) and V * (sizes[nin] + 1) <= chunk:
        V *= sizes[nin] + 1
        nin += 1
    grids = np.meshgrid(*[np.arange(s + 1) for s in sizes[:nin]], indexing="ij") if nin else []
    Uin = np.empty((V, nin), dtype=np.float32)
    Win = np.ones(V, dtype=np.int64)
    for j in range(nin):
        ix = grids[j].reshape(-1)
        Uin[:, j] = 2 * ix - sizes[j]
        Win *= np.array([comb(sizes[j], i) for i in range(sizes[j] + 1)], dtype=np.int64)[ix]
    divs = divisors(d)
    Pin, Mout = {}, {}
    for e in divs:
        if e == 1:
            Pin[e] = Uin.sum(axis=1, dtype=np.float64).reshape(-1, 1).astype(np.float32)
            Mout[e] = np.ones((len(res) - nin, 1), dtype=np.float32)
        else:
            M = np.array([red(e)[r % e] for r in res], dtype=np.float32)
            Pin[e] = Uin @ M[:nin]
            Mout[e] = M[nin:]
    nd = nb1 = nb = 0
    outer = [range(s + 1) for s in sizes[nin:]]
    for combo in itertools.product(*outer):
        wout = 1
        uo = np.empty(len(combo), dtype=np.float32)
        for j, i in enumerate(combo):
            wout *= comb(sizes[nin + j], i)
            uo[j] = 2 * i - sizes[nin + j]
        bad = {}
        for e in divs:
            const = uo @ Mout[e] if len(combo) else 0.0
            bad[e] = ~((Pin[e] + const) != 0).any(axis=1)
        keep = bad[d].copy()
        for e in divs:
            if e < d:
                keep &= ~bad[e]
        nd += wout * int(Win[keep].sum())
        nb1 += wout * int(Win[bad[d] & ~bad[1]].sum())
        nb += wout * int(Win[bad[d]].sum())
    return nd, nb1, nb


def cell_A(lst, p):
    """2^R a of a cell, and whether it is full"""
    if len(lst) < p:
        if any(n % 2 for n in lst):
            return 0
        v = 1
        for n in lst:
            v *= comb(n, n // 2)
        return v
    par = lst[0] % 2
    if any(n % 2 != par for n in lst):
        return 0
    a = 0
    for u in range(-min(lst), min(lst) + 1):
        if (u - par) % 2 == 0:
            pr = 1
            for n in lst:
                pr *= comb(n, (n + u) // 2)
            a += pr
    return a


def classes_of(p, d, cells, where):
    cl = {}
    for cpos, lst in zip(where, cells):
        for y, n in enumerate(lst):
            cl[cpos + (d // p) * y] = n
    return cl


def parts_le(total, maxcnt, mn):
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


def cell_types(p, Rmax):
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


def lists_k(p, m, k):
    T = cell_types(p, m - 2 * (k - 1))
    out = []

    def rec(i0, left, kk, cur):
        if kk == 0:
            if left == 0 and any(len(x) == p for x in cur):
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


def kind(cells, p):
    odd = [x for x in cells if sum(x) % 2]
    other_full = [x for x in cells if sum(x) % 2 == 0 and len(x) == p]
    singles = [min(x) == 1 for x in odd]
    return len(odd), all(singles) if odd else None, sum(singles), len(other_full)


LIMIT = 600.0
# ---- (I) every list of the first look's family (a full cell, all cells can be flat) that has cells with an odd number of elements
print("(I) the lists of the first look with odd cells, counter 1 (every signing)")
CAT = {}
chk2 = 0
for p, d, sizes in ((5, 25, (10, 12, 14, 16, 18, 20)), (7, 49, (14, 16, 18, 20))):
    for m in sizes:
        for k in (2, 3, 4):
            for cells in lists_k(p, m, k):
                nodd, allsing, nsing, nfull = kind(cells, p)
                if nodd == 0:
                    continue
                if time.time() - t0 > LIMIT:
                    raise SystemExit("time limit")
                cl = classes_of(p, d, cells, list(range(k)))
                nd, nb1, nb = count1(d, cl)
                A = 1
                for lst in cells:
                    A *= cell_A(lst, p)
                assert nb == A
                if m <= 16:
                    assert count2(d, cl) == (nd, nb1, nb), cells
                    chk2 += 1
                key = (nodd, nsing, nfull)
                s = CAT.setdefault(key, dict(n=0, half=0, nd_eq=0, lo=9.0, hi=0.0, ex=None, exno=None))
                s["n"] += 1
                r = nb1 / A
                if 2 * nb1 == A:
                    s["half"] += 1
                    s["ex"] = s["ex"] or (p, cells, nd, A)
                else:
                    s["exno"] = s["exno"] or (p, cells, nd, nb1, A)
                if nd == nb1:
                    s["nd_eq"] += 1
                s["lo"], s["hi"] = min(s["lo"], r), max(s["hi"], r)
        print("   p = %d, m = %d done; seconds %.1f" % (p, m, time.time() - t0))
        sys.stdout.flush()
print("   counter 2 held against counter 1 at %d lists of up to 16 elements: the same three numbers (asserted)" % chk2)
for key in sorted(CAT):
    s = CAT[key]
    print("   odd cells: %d, of them with a single: %d, further full cells: %d  ->  %3d lists ; bad at d and not at 1 = exactly half of 2^m prod a at %3d of them ; share from %.6f to %.6f ; n_d = that count at %d ; example half: %s ; example not half: %s" % (
        key[0], key[1], key[2], s["n"], s["half"], s["lo"], s["hi"], s["nd_eq"], s["ex"], s["exno"]))
hyp = [k for k in CAT if k[0] == 2 and k[1] == 2 and k[2] == 0]
for k in hyp:
    assert CAT[k]["half"] == CAT[k]["n"]
print("   the identity of Remark N10 (4) at every list of its hypothesis among these: asserted")
sys.stdout.flush()

# ---- (II) the edge of the conditions and larger lists, counter 2
print("(II) the edge of the conditions, counter 2 (every vector of class sums)")
EDGE = [
    ("hypothesis, larger", 5, 25, [(1, 1, 1, 1, 21), (1, 1, 1, 3, 5), (2, 4), (6,)], [0, 1, 2, 3]),
    ("hypothesis, larger", 5, 25, [(1, 3, 3, 5, 7), (1, 1, 3, 3, 9), (2, 2, 2, 2)], [0, 1, 2]),
    ("hypothesis, five cells on Z_25", 5, 25, [(1, 1, 1, 1, 1), (1, 1, 1, 1, 3), (2,), (4,), (2, 2)], [0, 1, 2, 3, 4]),
    ("hypothesis, Z_125, cells in one class modulo 5", 5, 125, [(1, 1, 1, 1, 1), (1, 1, 1, 3, 3), (2,), (2, 2)], [0, 5, 10, 15]),
    ("hypothesis, p = 7", 7, 49, [(1, 1, 1, 1, 1, 1, 3), (1, 1, 1, 1, 3, 3, 5), (2, 2, 4)], [0, 1, 2]),
    ("one odd cell without a single", 5, 25, [(1, 1, 1, 1, 1), (3, 3, 3, 3, 3)], [0, 1]),
    ("one odd cell without a single", 5, 25, [(1, 1, 1, 1, 5), (3, 3, 3, 3, 5), (2,)], [0, 1, 2]),
    ("both odd cells without a single", 5, 25, [(3, 3, 3, 3, 3), (3, 3, 3, 3, 3)], [0, 1]),
    ("both odd cells without a single", 5, 25, [(3, 3, 3, 3, 5), (3, 3, 5, 5, 5)], [0, 1]),
    ("a further full cell (even)", 5, 25, [(1, 1, 1, 1, 1), (1, 1, 1, 1, 1), (2, 2, 2, 2, 2)], [0, 1, 2]),
    ("a further full cell (even)", 5, 25, [(1, 1, 1, 1, 3), (1, 1, 1, 1, 1), (2, 2, 2, 2, 4), (2,)], [0, 1, 2, 3]),
    ("four odd cells, each with a single", 5, 25, [(1, 1, 1, 1, 1)] * 4, [0, 1, 2, 3]),
    ("four odd cells, each with a single", 5, 25, [(1, 1, 1, 1, 1), (1, 1, 1, 1, 1), (1, 1, 1, 1, 3), (1, 1, 1, 3, 3)], [0, 1, 2, 3]),
    ("a cell with a class of odd size that is not full (a_c = 0)", 5, 25, [(1, 1, 1, 1, 1), (1, 1, 1, 1, 1), (3, 1)], [0, 1, 2]),
]
for nm, p, d, cells, where in EDGE:
    cl = classes_of(p, d, cells, where)
    nd, nb1, nb = count2(d, cl)
    A = 1
    for lst in cells:
        A *= cell_A(lst, p)
    assert nb == A
    m = sum(sum(x) for x in cells)
    print("   %-52s p = %d, d = %d, m = %d, %s: bad at d %d = 2^m prod a ; bad at d and not at 1: %d ; n_d: %d ; exactly half: %s (share %.6f)" % (
        nm, p, d, m, cells, nb, nb1, nd, 2 * nb1 == A and A > 0, nb1 / A if A else 0.0))
    sys.stdout.flush()

# ---- (III) the lists that attain Lemma N3's bound as a value: two cells of p singles and k - 2 cells of one class of two
print("(III) two cells of p singles and k - 2 cells of one class of two: the count against 2^m prod a = the bound of Lemma N3")
for p, d, ks in ((5, 25, (2, 3, 4, 5)), (5, 125, (5, 6, 7, 8, 9, 10, 11)), (7, 49, (2, 3, 4, 5, 6, 7)), (7, 343, (7, 8))):
    for k in ks:
        cells = [(1,) * p, (1,) * p] + [(2,)] * (k - 2)
        # the cells at the first k residues modulo d/p
        cl = classes_of(p, d, cells, list(range(k)))
        m = 2 * p + 2 * (k - 2)
        nd, nb1, nb = count2(d, cl)
        value = 2 ** m // (2 ** (2 * (p - 1)) * 2 ** (k - 2))
        assert nb == value and 2 * nd == value and nd == nb1, (p, d, k, nd, nb1, nb, value)
        print("   p = %d, d = %d, k = %2d, m = %2d: all cells flat at %d signings = 2^m prod a ; n_d = %d, exactly half ; seconds %.1f" % (p, d, k, m, nb, nd, time.time() - t0))
        sys.stdout.flush()
print("seconds %.1f" % (time.time() - t0))
