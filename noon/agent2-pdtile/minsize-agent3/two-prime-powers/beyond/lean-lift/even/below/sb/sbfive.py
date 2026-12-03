# The pattern 5 at a given m (author sb): exact five-class numbers and the bound of Lemma 4.
from fractions import Fraction
from math import comb
from sblib import c, omega, three_bounds, ceil_div


def parts5(total, k, mx):
    if k == 1:
        if 1 <= total <= mx:
            yield (total,)
        return
    for a in range(min(mx, total - (k - 1)), 0, -1):
        if a * k < total:
            break
        for rest in parts5(total - a, k - 1, a):
            yield (a,) + rest


F5TAB, GHAT = {}, {}


def fill_tables(maxz):
    """F5(z): the largest number of signings with five equal class sums other than 0, over the lists of five even class
    sizes >= 2 that add up to z.  GHAT(z): the largest c_h * sum_{w != 0} prod_{y=1..4} P_{n_y}(w) over h >= n_1 >= ... >= n_4,
    all even and >= 2, h + n_1 + ... + n_4 = z (as a fraction)."""
    for z in range(10, maxz + 1, 2):
        bestF, argF, bestG, argG = 0, None, 0, None
        for pt in parts5(z // 2, 5, z // 2):
            ns = [2 * a for a in pt]
            totF, totG = 0, 0
            w = 2
            while w <= ns[-1]:
                pr = 1
                for n in ns[1:]:
                    pr *= comb(n, (n + w) // 2)
                totG += 2 * pr
                totF += 2 * pr * comb(ns[0], (ns[0] + w) // 2)
                w += 2
            totG *= comb(ns[0], ns[0] // 2)
            if totF > bestF:
                bestF, argF = totF, tuple(ns)
            if totG > bestG:
                bestG, argG = totG, tuple(ns)
        F5TAB[z] = (bestF, argF)
        GHAT[z] = (Fraction(bestG, 2 ** z), argG)


def F5(m):
    return F5TAB[m]


P5 = ((5, 1),)


def old_k(m, k):
    """the three general bounds for the pattern 5 with k cells: the largest over N of their least"""
    best = Fraction(0)
    for N in range(k - 1 + 5, 5 * k + 1):
        best = max(best, min(three_bounds(m, P5, k, N)))
    return best


def new_k(m, k):
    """Lemma 4 (b) for the pattern 5 with k >= 2 cells: max(case A/B, case C)."""
    E1 = k + 5
    phiA = Fraction(1, 2 ** E1) * c(max(1, ceil_div(4 * m, 5) - 2 * E1))
    phiC = c(max(1, ceil_div(m, 5 * k))) * (k - 1) * Fraction(257, 131072) / 2 ** (k - 2)
    c0 = Fraction(0)
    for z in range(10, m - 2 * (k - 1) + 1, 2):
        v = GHAT[z][0] * Fraction(1, 2 ** (k - 2)) * c(max(1, ceil_div(4 * (m - z), 5) - 2 * (k - 2)))
        c0 = max(c0, v)
    return max(phiA, c0 + phiC), phiA, c0, phiC


def T5star(m):
    """pattern 5 at this m: exact F5 for one cell; for k >= 2 the least of the general bounds and Lemma 4 (b)"""
    best, where = Fraction(F5(m)[0], 2 ** m), (1, 'F5')
    k = 2
    while True:
        if omega(P5, k) / 2 <= best:
            break
        nk = new_k(m, k)
        v = min(old_k(m, k), nk[0])
        if k == 2 and m in F2TAB:
            v = min(v, F2TAB[m][0])
        if v > best:
            best, where = v, (k, 'A' if nk[0] == nk[1] else 'C', float(nk[1]), float(nk[2]), float(nk[3]), float(old_k(m, k)))
        k += 1
    return best, where


# ---- two cells, exactly (Lemma 4 (c)), in integers: 2^t * A and 2^t * B of a cell of t elements are integers.
# (The first version of this part, in floating point with an allowance of 1e-9, is kept in sbtwo.py, which tests Lemma 4 (b).)
F2TAB = {}
_ND = {}


def _Ci(n, u):
    """the number of signings of n signs with sum u"""
    if (n + u) % 2 or abs(u) > n:
        return 0
    return comb(n, (n + u) // 2)


def _parts_le5(total, k, mx):
    if total == 0:
        yield ()
        return
    if k == 0:
        return
    for a in range(min(mx, total), 0, -1):
        for rest in _parts_le5(total - a, k - 1, a):
            yield (a,) + rest


def _cell_tables(t):
    """for the cells of t elements: the nondominated pairs (A, B) (A largest, B least) among the cells with five classes,
    and the cell without five classes that has the largest A = B; integers, A = 2^t * (share flat), B = 2^t * (share all 0)."""
    full = []
    best_nf = None
    for pt in _parts_le5(t, 5, t):
        b = 1
        for n in pt:
            b *= _Ci(n, 0)
        if len(pt) == 5:
            a = 0
            for u in range(-pt[-1], pt[-1] + 1):
                pr = 1
                for n in pt:
                    pr *= _Ci(n, u)
                    if pr == 0:
                        break
                a += pr
            full.append((a, b, pt))
        else:
            if best_nf is None or b > best_nf[0]:
                best_nf = (b, b, pt)
    # nondominated: sort by A descending, keep those whose B is below every B seen before
    full.sort(key=lambda z: (-z[0], z[1]))
    nd, least_b = [], None
    for a, b, pt in full:
        if least_b is None or b < least_b:
            nd.append((a, b, pt))
            least_b = b
    return nd, best_nf


def fill_two(maxm):
    """F2TAB[m] = (F2(m) as an exact fraction, the two lists): the largest value of A1*A2 - B1*B2 over all lists of class
    sizes of two cells with m elements together, at most five classes each, at least one cell with five.
    Why the nondominated pairs are enough: for a fixed other cell the value does not decrease when A grows or B falls;
    a cell without five classes has A = B, and the value A*(A2 - B2) grows with A (A2 >= B2)."""
    for t in range(1, maxm):
        if t not in _ND:
            _ND[t] = _cell_tables(t)
    for m in range(10, maxm + 1, 2):
        best, arg = -1, None
        for t in range(1, m):
            nd1, nf1 = _ND[t]
            nd2, nf2 = _ND[m - t]
            cand2 = list(nd2) + ([nf2] if nf2 is not None else [])
            for a1, b1, l1 in nd1:               # the first cell has five classes; the second is any
                for a2, b2, l2 in cand2:
                    v = a1 * a2 - b1 * b2
                    if v > best:
                        best, arg = v, (l1, l2)
        F2TAB[m] = (Fraction(best, 2 ** m), arg)
