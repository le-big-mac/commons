"""R20b: the arithmetic of the statements (every number of a statement that comes from a formula is printed and ASSERTED).
usage: tables24b.py"""
from math import comb
from itertools import product

def Cw(r, w):
    return comb(r, (r + w) // 2) if r >= 0 and (r + w) % 2 == 0 and abs(w) <= r else 0

def pure(s):
    return sum(prod_(Cw(r, w) for r in s) for w in range(-24, 25) if w != 0)

def prod_(it):
    p = 1
    for x in it: p *= x
    return p

def Q(s, a):
    return sum(prod_(Cw(s[t], w) for t in range(5) if t != a) * Cw(s[a] - 4, w + tau) for w in range(-24, 25) if w != 0 for tau in (2, -2))

def Li(u):
    """signings with a sum other than 0 whose class sums satisfy (F.2) for every two classes (R18b's Li)"""
    tot = 0
    for sg in product(*[range(-r, r + 1, 2) for r in u]):
        if sum(sg) == 0: continue
        ok = True
        for a in range(5):
            for b in range(a + 1, 5):
                r = u[a] + u[b]; df = abs(sg[a] - sg[b])
                if r % 2 == 0 and r <= 12 and df != 0: ok = False
                if r % 2 == 1 and r <= 9 and df != 7: ok = False
                if r % 2 == 1 and r == 11 and df not in (7, 11): ok = False
        if ok: tot += prod_(Cw(r, w) for r, w in zip(u, sg))
    return tot

def Lh(u):
    """signings with a sum other than 0 made of the three types of (F.1') with at least one hosting class (R18b's Lh)"""
    opts = []
    for r in u:
        o = []                                     # (sum, number of signings, hosting?)
        if r == 5: o += [(5, 1, True), (-5, 1, True)]
        if r == 7: o += [(5, 3, True), (-5, 3, True), (7, 1, False), (-7, 1, False)]
        if r % 2 == 0: o += [(0, Cw(r, 0), False)]
        opts.append(o)
    tot = 0
    for ch in product(*opts):
        if sum(x[0] for x in ch) != 0 and any(x[2] for x in ch): tot += prod_(x[1] for x in ch)
    return tot

if __name__ == '__main__':
    T = 2 * comb(20, 11); F0 = comb(24, 12)
    print('|T| = 2*C(20,11) = %d; sum 0: C(24,12) = %d' % (T, F0)); assert T == 335920 and F0 == 2704156
    s = (6, 6, 4, 4, 4)
    print('five equal sums: (6,6,4,4,4): %d; (6,6,4,4,2): %d; (6,4,4,4,4): %d' % (pure(s), pure((6, 6, 4, 4, 2)), pure((6, 4, 4, 4, 4))))
    assert pure(s) == 28872 and pure((6, 6, 4, 4, 2)) == 7200 and pure((6, 4, 4, 4, 4)) == 7692
    print('Q(s, a) for a class of six: %d; for a class of four: %d' % (Q(s, 0), Q(s, 2))); assert Q(s, 0) == 3852 and Q(s, 2) == 7200
    lists = {'(5,5,4,4,4)': (5, 5, 4, 4, 4), '(6,5,4,4,3)': (6, 5, 4, 4, 3), '(6,6,4,3,3)': (6, 6, 4, 3, 3)}
    exp = {'(5,5,4,4,4)': (178, 432), '(6,5,4,4,3)': (60, 0), '(6,6,4,3,3)': (72, 0)}
    d2 = {}
    for k, u in lists.items():
        li, lh = Li(u), Lh(u); d2[k] = 2 * (514 + li + lh)
        print('A with sizes %s: Li = %d, Lh = %d; |N\'(A)| <= 514 + %d = %d; |S| <= %d' % (k, li, lh, li + lh, 514 + li + lh, d2[k]))
        assert (li, lh) == exp[k]
    assert max(d2.values()) == 2248
    base = T + 30928
    rows = [
        ('(alpha), X_W <= 31848', T + 4 * 31848 + 7714 + 30928, 501954),
        ('(alpha), X_W > 31848, B none of the four full groups of (A7)', T + 4 * 31850 + 7714 + 28872 + 2016, 501922),
        ('(alpha), X_W > 31848, (8,4,4,2,2,2,2): both pairs on one class of four of C', T + 4 * 31850 + 7714 + 28872 + 1792 + 8, 501706),
        ('(alpha), X_W > 31848, (6,4,4,4,2,2,2): both pairs on one class of two of C', T + 4 * 31850 + 7714 + 28872 + 1920 + 8, 501834),
        ('(alpha), X_W > 31848, (6,6,4,2,2,2,2): the pairs on two classes of four', T + 4 * 31850 + 7204 + 28872 + 1800 + 8, 501204),
        ('(alpha), X_W > 31848, (6,4,4,4,2,2,2): the pairs on a class of four and a class of two', T + 4 * 31850 + 7204 + 28872 + 1920 + 8, 501324),
        ('(alpha), X_W > 31848, (4,4,4,4,4,2,2): the pairs on two classes of two', T + 4 * 31850 + 7204 + 28872 + 2048 + 8, 501452),
        ('(beta), every C (Theorem 7: 32872)', base + 4 * 32872 + 4366, 502702),
        ('(beta), C not of 3-split (16,2,2) (Theorem 7: 32346)', base + 4 * 32346 + 4366, 500598),
        ('(beta), C of 3-split (16,2,2), GIVEN Z1 (32428)', base + 4 * 32428 + 4366, 500926),
        ('(beta\'), (gamma)', base + 4 * 32872 + 514, 498850),
        ('(delta), the pairs not congruent modulo 5^i', base + 4 * 32872 + 1028, 499364),
        ('(delta), both pairs over the same two classes', base + 4 * 32872 + 2248, 500584),
    ]
    for name, v, e in rows:
        print('%-90s %d %s' % (name, v, '' if v <= 501954 else '(above 501954: not a bound that closes)')); assert v == e
    print('(beta) closes if X_W <= %d' % ((501954 - base - 4366) // 4)); assert (501954 - base - 4366) // 4 == 32685
    print('28872 + 2056 = %d; 7200 + 514 = %d; 3852 + 514 = %d; 4*31848 = %d; 4*31850 = %d' % (28872 + 2056, 7200 + 514, 3852 + 514, 4 * 31848, 4 * 31850))
    def Q7(ks, r):
        return sum(prod_(Cw(ks[q], w) for q in range(7) if q != r) * Cw(ks[r], w + tau) for w in range(-24, 25) if w != 0 for tau in (2, -2))
    def seven(ks):
        return sum(prod_(Cw(k, w) for k in ks) for w in range(-24, 25) if w != 0)
    c1 = (4, 4, 4, 2, 2, 2, 2)
    print('Q_7: C = (4,4,4,2,2,2,2), the pairs on a class of two: %d; on a class of four: %d; C = (4,4,4,4,2,2) and the pairs a seventh class: %d' % (Q7(c1, 3), Q7(c1, 0), Q7((4, 4, 4, 4, 2, 2, 0), 6)))
    assert Q7(c1, 3) == 256 and Q7(c1, 0) == 224 and Q7((4, 4, 4, 4, 2, 2, 0), 6) == 512
    print('seven equal sums, not 0: (4,4,4,4,2,2,2): %d; (6,4,4,2,2,2,2): %d; (4,4,4,2,2,2,2): %d' % (seven((4, 4, 4, 4, 2, 2, 2)), seven((6, 4, 4, 2, 2, 2, 2)), seven(c1)))
    assert seven((4, 4, 4, 4, 2, 2, 2)) == 512 and seven((6, 4, 4, 2, 2, 2, 2)) == 480 and seven(c1) == 128
    assert max(128 * 6, 128 * 4, 512 * 2, 480 * 2) == 1024 and 252 + 76 + 6 + 2 == 336
    rows2 = [
        ('Statement 9+, row 4: both pairs on one class of two (7200 + 256 + 2 = 7458)', T + 4 * 31850 + 7200 + 256 + 2 + 28872 + 1920 + 8, 501578),
        ('Statement 9+, row 5: both pairs on one class of four (7200 + 224 + 2 = 7426)', T + 4 * 31850 + 7200 + 224 + 2 + 28872 + 1792 + 8, 501418),
        ('Statement 9+, last row: the first list with a pair outside (1024 + 336)', T + 4 * 31850 + 7714 + 28872 + 1024 + 336, 501266),
        ('Statement 9+, last row: a group with classes of odd and even size (64 + 336)', T + 4 * 31850 + 7714 + 28872 + 64 + 336, 500306)]
    for name, v, e in rows2:
        print('%-90s %d' % (name, v)); assert v == e
    print('the largest row with X_W > 31848: %d = 501954 - %d' % (501578, 501954 - 501578)); assert 501954 - 501578 == 376
    print('|S| may be at most %d in the row with (4,4,4,4,4,2,2) for the count to stay at 501954' % (501954 - T - 4 * 31850 - 30928)); assert 501954 - T - 4 * 31850 - 30928 == 7706
    z1 = 22880 + 544 + 8904
    print('Statement 13: 22880 + 544 + 8904 = %d (484 + 34 = %d); (beta) for a class of 3-split (16,2,2), with it: %d' % (z1, 484 + 34, T + 4 * z1 + 4366 + 30928))
    assert z1 == 32328 and 484 + 34 == 518 and T + 4 * z1 + 4366 + 30928 == 500526 and sum(comb(16, (16 + u) // 2) * comb(2, (2 + u) // 2) ** 2 for u in (-2, 2)) == 22880
    # ---- after the reports
    W0 = T + 4 * 31850; W1 = T + 4 * 31848
    rows3 = [
        ('Statement 9 as changed, row 1 (7202)', W0 + 7202 + 28872 + 2056, 501450),
        ('Statement 9 as changed, row 2 (7202)', W0 + 7202 + 28872 + 1928, 501322),
        ('Statement 9 as changed, row 3 (7202)', W0 + 7202 + 28872 + 1808, 501202),
        ('Statement 9 as changed, row 4', W0 + 7714 + 28872 + 1928, 501834),
        ('Statement 9 as changed, row 5', W0 + 7714 + 28872 + 1800, 501706),
        ('Statement 9 as changed, last row (1360)', W0 + 7714 + 28872 + 1360, 501266),
        ('Statement 9+ (b), (c): 336 for 400', W0 + 7714 + 28872 + 336, 500242),
        ('Statement 9++: B none of the four', W1 + 7714 + 28872 + 1360, 501258),
        ('Statement 9++: the pairs on two classes of two', W1 + 7202 + 28872 + 2056, 501442),
        ('Statement 9++: on a class of four and a class of two', W1 + 7202 + 28872 + 1928, 501314),
        ('Statement 9++: on two classes of four', W1 + 7202 + 28872 + 1808, 501194),
        ('Statement 9++: both on one class of two', W1 + 7458 + 28872 + 1928, 501570),
        ('Statement 9++: both on one class of four', W1 + 7426 + 28872 + 1800, 501410),
        ('Statement 9++: a pair over two classes (7200 + 70 + 22 + 2 = 7294)', W1 + 7200 + 70 + 22 + 2 + 30928, 501534),
        ('(delta1) at 514', base + 4 * 32872 + 514, 498850),
        ('(delta2) at 1124 + 560 = 1684', base + 4 * 32872 + 1124 + 560, 500020)]
    print('after the reports:')
    for name, v, e in rows3:
        print('%-90s %d' % (name, v)); assert v == e
    assert max(v for name, v, e in rows3[:6]) == 501834 and 501954 - 501834 == 120 and 7714 + 30928 - (501834 - W0) == 128
    assert 574 + 560 == 1134 and 586 + 560 == 1146 and max(v for name, v, e in rows3[7:14]) == 501570
    print('all assertions hold')
