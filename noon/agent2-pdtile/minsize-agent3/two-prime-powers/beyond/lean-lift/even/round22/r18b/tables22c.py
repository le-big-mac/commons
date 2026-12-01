"""R18b, after the reports: the arithmetic of the statements added after the reports (no signings are counted here).
Lh1(u): as Lh(u) of tables22.py, but a class of seven is counted as hosting OR as of type seven, whichever choice
(made for each class of seven) gives more (the first referee's E4: at most one level above i carries signings).
The numbers of Lemma S22+ (II: 128; III: 128 + 2 (Li + Lh1)), of Lemma H22 (b+), (c+), of Theorem R22 (iii+), and
of Theorem R22-U (the arithmetic with the numbers of the text on twenty elements of this round).
Imported by test22c.py and test_lv.py."""
from math import comb
from itertools import product
import tables22 as tb

LISTS = tb.LISTS


def Lh1(u):
    sevens = [t for t, x in enumerate(u) if x == 7]
    best = 0
    for choice in product(('host', 'seven'), repeat=len(sevens)):
        ch = dict(zip(sevens, choice))
        opts = []
        for t, x in enumerate(u):
            o = []
            if x % 2 == 0:
                o.append((0, comb(x, x // 2), False))
            if x == 5:
                o += [(5, 1, True), (-5, 1, True)]
            if x == 7:
                if ch[t] == 'host':
                    o += [(5, 3, True), (-5, 3, True)]
                else:
                    o += [(7, 1, False), (-7, 1, False)]
            opts.append(o)
        tot = 0
        for c in product(*opts):
            if not any(z[2] for z in c):
                continue
            if sum(z[0] for z in c) == 0:
                continue
            tot += tb.prod_(z[1] for z in c)
        best = max(best, tot)
    return best


def split_worst1(s):
    return max(tb.Li(u) + Lh1(u) for u in tb.split_lists(s))


def xc1(s, x):
    if x == 4 and s in ((6, 4, 4, 4, 4), (8, 4, 4, 4, 2), (6, 6, 4, 4, 2)):
        return 0
    return tb.XC


def cases1(s):
    rows = []
    done = set()
    for a, x in enumerate(s):
        if x >= 4 and x not in done:
            done.add(x)
            rows.append(('P u P\' in a class of %d' % x, tb.Q(s, a) + 128, xc1(s, x)))
    rows.append(('P in one class, P\' in another', 128, tb.XC))
    rows.append(('a pair over two classes', 128 + 2 * split_worst1(s), tb.XC))
    return rows


def M1(s):
    return max(sb + 4 * xc for nm, sb, xc in cases1(s))


def TOT1(s):
    return 121244 + M1(s) + tb.NU[s]


def main():
    print('Lh1(u) beside Lh(u) for the lists of sizes with a class of seven or two classes of five:')
    for u in ((5, 5, 4, 4, 2), (6, 5, 5, 2, 2), (7, 5, 4, 2, 2), (7, 7, 2, 2, 2)):
        print('  %s: Li %d, Lh %d, Lh1 %d' % (u, tb.Li(u), tb.Lh(u), Lh1(u)))
    assert Lh1((7, 5, 4, 2, 2)) == 144 and Lh1((7, 7, 2, 2, 2)) == 144 and Lh1((5, 5, 4, 4, 2)) == 144 and Lh1((6, 5, 5, 2, 2)) == 160
    for s in LISTS:
        for u in tb.split_lists(s):
            assert Lh1(u) <= tb.Lh(u)
    three = [128 + 2 * split_worst1(s) for s in LISTS]
    three0 = [128 + 2 * (tb.split_worst(s) - 128) for s in LISTS]
    print('Lemma S22+ (III): 128 + 2 (Li + Lh) for the six lists: %s; with Lh1: %s' % (three0, three))
    assert three0 == [152, 128, 480, 508, 720, 1028] and three == [152, 128, 480, 508, 528, 644]
    print('list | case | |S| at most | x_C at most | |S| + 4 x_C | 121244 + that + N22 (b)')
    for s in LISTS:
        for nm, sb, xc in cases1(s):
            print('%s | %s | %d | %d | %d | %d' % (s, nm, sb, xc, sb + 4 * xc, 121244 + sb + 4 * xc + tb.NU[s]))
        print('%s: |S| + 4 x_C <= %d; Bad minus F_0 <= %d (as returned: %d and %d)' % (s, M1(s), TOT1(s), tb.M(s), tb.TOT(s)))
    assert [M1(s) for s in LISTS] == [2048, 1920, 1928, 1716, 2496, 1600]
    assert [TOT1(s) for s in LISTS] == [131498, 130846, 130886, 130224, 130974, 129630]
    # Lemma H22 (b+): the rows under (6,6,4,4,2) with P u P' a class of four
    assert [8432 + 0, 8400 + 24, 8400 + 22, 8390 + 32] == [8432, 8424, 8422, 8422] and 8 + 2 * 6 * 2 == 32
    # Theorem R22 (ii+), (iv), (iv+) with x_C <= 146
    assert 121244 + 1154 + 4 * 146 + 8206 == 131188 and 10254 - 4 * 146 - 4356 == 5314 and 10254 - 4 * 146 - 3812 == 5858
    assert 121244 + 1154 + 4 * 94 + 8206 == 130980
    # second referee's E3
    assert 1920 + 688 + 7522 == 10130 and 1808 + 688 + 7134 == 9630
    # Theorem R22-U: with the numbers of the text on twenty elements as returned, and with its added statements
    assert 2178 + 688 + 6780 == 9646 and 10254 - 688 - 2180 == 7386
    big = {(10, 4, 4, 2, 2): 7522, (10, 6, 2, 2, 2): 7134, (12, 4, 2, 2, 2): 7242, (14, 2, 2, 2, 2): 7144}
    print('Theorem R22-U, as returned: not heavy: 2178 + 688 + 6780 = %d; a class of ten or more: %s; all at most 10254' % (2178 + 688 + 6780, ', '.join('%s: 2026 + 688 + %d = %d' % (s, v, 2026 + 688 + v) for s, v in big.items())))
    assert all(2026 + 688 + v <= 10254 for v in big.values()) and 2026 + 688 + 7522 == 10236 and 10254 - 10236 == 18
    print('with the added statements (26 for 120, 4614 for 6780): not heavy: 2178 + 688 + 4614 = %d; a class of ten or more: %s' % (2178 + 688 + 4614, ', '.join('%s: 1932 + 688 + %d = %d' % (s, v, 1932 + 688 + v) for s, v in big.items())))
    assert 2178 + 688 + 4614 == 7480 and 1932 + 688 + 7522 == 10142 and 1906 + 120 == 2026 and 1906 + 26 == 1932
    assert 10254 - 7128 == 3126
    print('asserted: the numbers of the statements added after the reports')


if __name__ == '__main__':
    main()
