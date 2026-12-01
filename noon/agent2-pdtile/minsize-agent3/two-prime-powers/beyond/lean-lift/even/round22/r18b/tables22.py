"""R18b: the arithmetic of Lemma F22 (F.4), Lemma S22 and Theorem R22 (no signings are counted here).
For each of the six heavy lists s with all sizes at most 8 (twenty-two elements, five even classes):
  pure(s)      the signings with five equal sums other than 0;
  Q(s, a)      the signings eps with eta(eps) in Pure_i(A) and tau != 0 when P u P' lies in the class c_a (|c_a| >= 4);
  for A = B minus one element from each of two classes (sizes u, two of them odd):
     Li(u)     the signings with a sum other than 0 that satisfy the conditions of (F.2) for every two classes with
               r = |U_s| + |U_t| even and at most 12 (equal sums) or odd and at most 11 (difference 7 or 11; 7 if r <= 9);
     Lh(u)     the signings with a sum other than 0 of the three types of (F.1') (hosting: 5 or 7 elements, sum +-5,
               at most 1 resp. 3 signings for each sign; even: sum 0; seven: seven equal signs), at least one class hosting;
  and the numbers of Theorem R22.  Imported by test22b.py for C, Q, Li, Lh, pure and the tables."""
from math import comb
from itertools import product

LISTS = [(6, 4, 4, 4, 4), (8, 4, 4, 4, 2), (6, 6, 4, 4, 2), (6, 6, 6, 2, 2), (8, 6, 4, 2, 2), (8, 8, 2, 2, 2)]
NU = {(6, 4, 4, 4, 4): 8206, (8, 4, 4, 4, 2): 7682, (6, 6, 4, 4, 2): 7714, (6, 6, 6, 2, 2): 7264, (8, 6, 4, 2, 2): 7234, (8, 8, 2, 2, 2): 6786}
PURE22 = {(6, 4, 4, 4, 4): 7692, (8, 4, 4, 4, 2): 7168, (6, 6, 4, 4, 2): 7200, (6, 6, 6, 2, 2): 6750, (8, 6, 4, 2, 2): 6720, (8, 8, 2, 2, 2): 6272}
T20 = {(4, 4, 4, 4, 4): 2050, (6, 4, 4, 4, 2): 1920, (6, 6, 4, 2, 2): 1800, (8, 4, 4, 2, 2): 1792, (8, 6, 2, 2, 2): 1680}
XC = 172


def C(n, k2):
    """number of signings of n elements with sum k2 (0 if impossible)"""
    if n < 0 or (n + k2) % 2 or abs(k2) > n:
        return 0
    return comb(n, (n + k2) // 2)


def prod_(it):
    p = 1
    for x in it:
        p *= x
    return p


def pure(s):
    return sum(prod_(C(x, w) for x in s) for w in range(-8, 9) if w != 0)


def Q(s, a):
    tot = 0
    for w in range(-8, 9):
        if w == 0:
            continue
        for tau in (-2, 2):
            tot += prod_(C(x, w) for t, x in enumerate(s) if t != a) * C(s[a] - 4, w + tau)
    return tot


def Li(u):
    tot = 0
    rngs = [range(-x, x + 1, 2) for x in u]
    for sg in product(*rngs):
        if sum(sg) == 0:
            continue
        ok = True
        for a in range(5):
            for b in range(a + 1, 5):
                r = u[a] + u[b]
                d = abs(sg[a] - sg[b])
                if r % 2 == 0 and r <= 12 and d != 0:
                    ok = False
                if r % 2 == 1 and r <= 11 and not (d == 7 or (d == 11 and r == 11)):
                    ok = False
        if ok:
            tot += prod_(C(x, s_) for x, s_ in zip(u, sg))
    return tot


def Lh(u):
    opts = []
    for x in u:
        o = []
        if x % 2 == 0:
            o.append((0, comb(x, x // 2), False))
        if x == 5:
            o += [(5, 1, True), (-5, 1, True)]
        if x == 7:
            o += [(5, 3, True), (-5, 3, True), (7, 1, False), (-7, 1, False)]
        opts.append(o)
    tot = 0
    for ch in product(*opts):
        if not any(c[2] for c in ch):
            continue
        if sum(c[0] for c in ch) == 0:
            continue
        tot += prod_(c[1] for c in ch)
    return tot


def split_lists(s):
    seen = []
    for a in range(5):
        for b in range(a + 1, 5):
            u = list(s)
            u[a] -= 1
            u[b] -= 1
            if tuple(u) not in seen:
                seen.append(tuple(u))
    return seen


def split_worst(s):
    return max(128 + Li(u) + Lh(u) for u in split_lists(s))


def xc_same_class(s, x):
    """the bound for x_C used when P u P' lies in a class of x elements"""
    if x == 4 and s in ((6, 4, 4, 4, 4), (8, 4, 4, 4, 2)):
        return 0
    if x == 4 and s == (6, 6, 4, 4, 2):
        return 146
    return XC


def cases(s):
    rows = []
    done = set()
    for a, x in enumerate(s):
        if x >= 4 and x not in done:
            done.add(x)
            rows.append(('P u P\' in a class of %d' % x, Q(s, a) + 128, xc_same_class(s, x)))
    rows.append(('P in one class, P\' in another', 256, XC))
    rows.append(('a pair over two classes', 2 * split_worst(s), XC))
    return rows


def M(s):
    return max(sb + 4 * xc for nm, sb, xc in cases(s))


def TOT(s):
    return 121244 + M(s) + NU[s]


def main():
    print('list s | pure(s) | N22 (b) | Q(s, a) for the classes c_a of at least four elements | largest Q + 128')
    for s in LISTS:
        assert pure(s) == PURE22[s], (s, pure(s))
        qs = {}
        for a, x in enumerate(s):
            if x >= 4 and x not in qs:
                qs[x] = Q(s, a)
        print('%s | %d | %d | %s | %d' % (s, pure(s), NU[s], ', '.join('|c_a| = %d: %d' % kv for kv in sorted(qs.items(), reverse=True)), max(qs.values()) + 128))
    for s20, v in T20.items():
        assert pure(s20) == v, (s20, pure(s20))
    assert Q((6, 4, 4, 4, 4), 0) == 1026 and Q((6, 4, 4, 4, 4), 1) == 1920
    assert Q((8, 4, 4, 4, 2), 0) == 896 and Q((8, 4, 4, 4, 2), 1) == 1792
    assert Q((6, 6, 4, 4, 2), 0) == 960 and Q((6, 6, 4, 4, 2), 2) == 1800
    print()
    print('A = B minus one element from each of two classes: sizes u | Li(u) | Lh(u) | 128 + Li + Lh | twice that')
    for s in LISTS:
        for u in split_lists(s):
            li, lh = Li(u), Lh(u)
            print('%s from %s | %d | %d | %d | %d' % (u, s, li, lh, 128 + li + lh, 2 * (128 + li + lh)))
    assert Li((5, 3, 4, 4, 4)) == 10 and Li((6, 3, 3, 4, 4)) == 12 and Lh((5, 3, 4, 4, 4)) == 0 and Lh((6, 3, 3, 4, 4)) == 0
    assert split_worst((6, 4, 4, 4, 4)) == 140 and split_worst((8, 4, 4, 4, 2)) == 128
    assert Li((5, 5, 4, 4, 2)) == 32 and Lh((5, 5, 4, 4, 2)) == 144
    print()
    print('the numbers of Theorem R22: list | case | |S| at most | x_C at most | |S| + 4 x_C | 121244 + that + N22 (b)')
    for s in LISTS:
        for nm, sb, xc in cases(s):
            print('%s | %s | %d | %d | %d | %d' % (s, nm, sb, xc, sb + 4 * xc, 121244 + sb + 4 * xc + NU[s]))
        assert TOT(s) <= 131498, (s, TOT(s))
        print('%s: |S| + 4 x_C <= %d (needed: at most %d); Bad minus F_0 <= %d' % (s, M(s), 10254 - NU[s], TOT(s)))
    assert TOT((6, 4, 4, 4, 4)) == 131498 and TOT((8, 4, 4, 4, 2)) == 130846
    assert 87516 + 4 * 8432 == 121244 and 121244 + 2048 + 8206 == 131498 and 131498 + 705432 == 836930
    assert 121244 + 688 + 4356 + 5210 == 131498 and 121244 + 688 + 128 + 514 == 122574
    assert 2 * comb(18, 10) == 87516 and comb(22, 11) == 705432
    assert 14 * 6 == 84 and 8400 + 84 - 8432 == 52
    print('asserted: 87516 = 2 C(18,10); 121244 = 87516 + 4*8432; 131498 = 121244 + 2048 + 8206; 836930 = 131498 + 705432; 131498 = 121244 + 688 + 4356 + 5210')


if __name__ == '__main__':
    main()
