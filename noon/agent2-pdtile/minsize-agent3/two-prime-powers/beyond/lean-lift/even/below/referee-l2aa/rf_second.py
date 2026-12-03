# Referee's run 2: (a) the cover of the sizes above 600 at the sizes given; (b) the exact row of every
# family against F(m), and F(m+2) <= F(m), F(m) <= F(first size), at the sizes given.
# usage: rf_second.py cover m1 m2 ...   |   rf_second.py rows m1 m2 ...
import sys, time
from fractions import Fraction as Fr
from rf_lib import *

t0 = time.time()
mode = sys.argv[1]
sizes = [int(a) for a in sys.argv[2:]]


def splits(m):
    yield (m,)
    for c in range(1, m // 2 + 1):
        yield (m - c, c)
    for z in range(1, m // 3 + 1):
        for y in range(z, (m - z) // 2 + 1):
            yield (m - y - z, y, z)


def labels(cl):
    """every sentence of the text's cover (part 3.2, with the kinds of 3.4 and the cases of 3.5) that applies."""
    m = sum(cl)
    L = []
    odd = sum(1 for r in cl if r % 2)
    # R's cover: none or two odd classes (m even), one or three (m odd)
    assert odd in ((0, 2) if m % 2 == 0 else (1, 3)), cl
    if len(cl) == 1 or (len(cl) == 2 and cl[1] == 1):
        L.append('H1/J1')
    if len(cl) == 3 and 1 in cl:
        L.append('H5/J5')
    small = sum(cl[1:])
    heavy = small <= 200
    no1 = 1 not in cl
    if len(cl) == 2 and no1:
        a, c = cl
        if m % 2 == 0:
            if heavy and c % 2 == 0 and 2 <= c <= 200: L.append('F2')
            if heavy and c % 2 == 1 and 3 <= c <= 199: L.append('F3')
            if a % 2 == 0 and c % 2 == 0 and c >= 202: L.append('H2')
            if a % 2 == 1 and c % 2 == 1 and c >= 201: L.append('H3')
        else:
            if heavy and c % 2 == 0 and 2 <= c <= 200: L.append('G2e')
            if heavy and c % 2 == 1 and 3 <= c <= 199: L.append('G2o')
            if c >= 201: L.append('J2')
    if len(cl) == 3 and no1:
        x, y, z = cl
        par = tuple(r % 2 for r in cl)
        if m % 2 == 0:
            if par == (0, 0, 0):
                if y + z <= 200: L.append('F4')
                if y + z >= 202: L.append('H4')
            else:
                if par == (0, 1, 1) and y + z <= 200 and z >= 3: L.append('F6a')
                if par[0] == 1 and y + z <= 199: L.append('F6b')
                # H6: one even class, two odd classes, not heavy
                if not heavy: L.append('H6')
        else:
            if par == (1, 1, 1):
                if y + z <= 200 and z >= 3: L.append('G3')
                if y + z >= 202: L.append('J3')
            else:
                if par == (1, 0, 0) and y + z <= 200: L.append('G4a')
                if par[0] == 0 and y + z <= 199: L.append('G4b')
                if not heavy: L.append('J4')
    return L, heavy, no1


if mode == 'cover':
    FE = {}; FO = {}
    for kind, fam in fam_even(): FE.setdefault(kind, []).append(fam)
    for kind, fam in fam_odd(): FO.setdefault(kind, []).append(fam)
    for m in sizes:
        cnt = {}; n = 0; heavyrows = {}
        nh_min_union = None; nh_min_large = None
        for cl in splits(m):
            n += 1
            L, heavy, no1 = labels(cl)
            assert len(L) == 1, (cl, L)
            cnt[L[0]] = cnt.get(L[0], 0) + 1
            if heavy and no1 and len(cl) > 1:
                heavyrows[cl] = L[0]
            if (not heavy) and no1:
                un = min(cl[0] + cl[1], cl[0] + cl[-1], cl[1] + cl[-1]) if len(cl) == 3 else None
                if un is not None:
                    nh_min_union = un if nh_min_union is None else min(nh_min_union, un)
                nh_min_large = cl[0] if nh_min_large is None else min(nh_min_large, cl[0])
        F = FE if m % 2 == 0 else FO
        famrows = {}
        for kind, fams in F.items():
            for fam in fams:
                r = fam_row(fam, m)
                assert r not in famrows, (r, kind)
                famrows[r] = kind
        assert famrows == heavyrows, (len(famrows), len(heavyrows))
        fam_n = len(famrows)
        p3_n = n - fam_n
        print('m = %d: %d first splits, each under exactly one sentence; %d family rows = the heavy rows without a class of one element (sets equal, kinds equal); %d others; by sentence: %s; rows not heavy without a class of one: least union of two of three classes %s, least largest class %s'
              % (m, n, fam_n, p3_n, sorted(cnt.items()), nh_min_union, nh_min_large))
    print('cover done', round(time.time() - t0, 1), 's')

if mode == 'rows':
    N = Nums()
    fe = fam_even(); fo = fam_odd()
    for m in sizes:
        Mm = M(m)
        worst = None; big = None; nfail = 0
        if m % 2 == 0:
            first = 602
            for kind, fam in fe:
                row = fam_row(fam, m)
                num = row_even(N, row)
                f = F_even(kind, fam, m)
                f2 = F_even(kind, fam, m + 2)
                f0 = F_even(kind, fam, first)
                assert num * f.denominator <= f.numerator * Mm, ('row above F', m, kind, fam)
                assert f2 <= f <= f0, ('F rises', m, kind, fam)
                assert 4 * num <= Mm
                q = Fr(num, Mm)
                if big is None or q > big[0]: big = (q, row, kind, f)
                gap = f - q
                if worst is None or gap < worst[0]: worst = (gap, row, kind)
            print('m = %d: 10000 families: row <= F(m), F(m+2) <= F(m) <= F(602): asserted; largest exact heavy row %s at %s (%s; its F %s); least F - row %s at %s (%s); %.1f s'
                  % (m, dec(big[0]), big[1], big[2], dec(big[3]), dec(worst[0], 9), worst[1], worst[2], time.time() - t0))
        else:
            first = 601
            bigo = None
            for kind, fam in fo:
                row = fam_row(fam, m)
                num, o6 = row_odd(N, row)
                f, g = F_odd(kind, fam, m)
                f2, g2 = F_odd(kind, fam, m + 2)
                f0, g0 = F_odd(kind, fam, first)
                assert num * f.denominator <= f.numerator * Mm, ('row above F', m, kind, fam)
                assert o6 * g.denominator <= g.numerator * Mm, ('(O6) above F', m, kind, fam)
                assert f2 <= f <= f0 and g2 <= g <= g0, ('F rises', m, kind, fam)
                assert 4 * num <= 3 * Mm and 20 * o6 <= 11 * Mm
                q = Fr(num, Mm); qo = Fr(o6, Mm)
                if big is None or q > big[0]: big = (q, row, kind, f)
                if bigo is None or qo > bigo[0]: bigo = (qo, row, kind, g)
                gap = min(f - q, g - qo)
                if worst is None or gap < worst[0]: worst = (gap, row, kind)
            print('m = %d: 10000 families: number <= F(m), (O6) <= F_O6(m), F(m+2) <= F(m) <= F(601), both: asserted; largest exact heavy number %s at %s (%s; F %s); largest exact (O6) %s at %s (%s; F %s); least F - row %s at %s (%s); %.1f s'
                  % (m, dec(big[0]), big[1], big[2], dec(big[3]), dec(bigo[0]), bigo[1], bigo[2], dec(bigo[3]), dec(worst[0], 9), worst[1], worst[2], time.time() - t0))
        sys.stdout.flush()
