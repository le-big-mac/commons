"""Role R1644, after the referees' reports: the arithmetic of the added statements (arith1644.py is not changed).
 (a) W(list of 7; laying): the product over the seven classes of 7 that bounds |R| in the main placement when B is one
     full group at 7 with seven even sizes (referee r1644b's 2.2 and change 3); the largest W of each of the seven lists
     over EVERY laying of Y and Z, and where; a brute-force check of W on sampled layings (all signings of C, Y, Z by
     their class sums are too many: the check enumerates the signs of Y and Z and the sums of the classes of C)
 (b) the four lines of Theorem R1644 (ii) without N24's Propositions T24 and P24 (referee r1644b's change 1)
 (c) the largest sum without T20's Remark R1 (referee r1644a's (i)): 932 and 2076 in the place of 762 and 1906
 (d) Lemma S (a) without its term 2 (referee r1644b's 2.3): no placement has one union (4,4,4,4,4) beside a union
     that is not of H20; the column "both unions heavy" without the term
 (e) K(a) = 0 for the two lists (16,1,1,1,1), (11,6,1,1,1) (referee r1644a's change 1)
 (f) the cases of the statement on the row's largest count, as arithmetic
usage: after1644.py"""
import itertools
from math import comb
import arith1644 as ar

def bn(n, k2):
    return ar.binom(n, k2)

def W_laying(t7, y7, z7):
    """pairs (eta, eps|Z): eta with seven equal sums 2u on the classes A n g (u = +-1), sigma(Z n g) = sigma(Y n g) for every g, not all 0"""
    tot = 0
    for u in (1, -1):
        p = 1; p0 = 1
        for tg, yg, zg in zip(t7, y7, z7):
            cg = tg - yg - zg
            s = 0
            for rho in range(-4, 5):
                s += bn(yg, rho) * bn(cg, 2 * u + rho) * bn(zg, rho)
            p *= s; p0 *= bn(yg, 0) * bn(cg, 2 * u) * bn(zg, 0)
        tot += p - p0
    return tot

def W_brute(t7, y7, z7):
    """the same number by enumerating the signs of Y and of Z and, for C, the class sums with their numbers of signings"""
    ypos = [g for g in range(7) for _ in range(y7[g])]; zpos = [g for g in range(7) for _ in range(z7[g])]
    tot = 0
    for u in (1, -1):
        for ys in itertools.product((1, -1), repeat=4):
            rho = [0] * 7
            for g, sgn in zip(ypos, ys): rho[g] += sgn
            if not any(rho): continue
            nc = 1
            for g in range(7):
                cg = t7[g] - y7[g] - z7[g]
                nc *= bn(cg, 2 * u + rho[g])       # sigma(C n g) - sigma(Y n g) = 2u
            if nc == 0: continue
            nz = 0
            for zs in itertools.product((1, -1), repeat=4):
                r2 = [0] * 7
                for g, sgn in zip(zpos, zs): r2[g] += sgn
                if r2 == rho: nz += 1
            tot += nc * nz
    return tot

def layings(t7):
    vec = [v for v in itertools.product(range(5), repeat=7) if sum(v) == 4]
    for y7 in vec:
        if any(a > b for a, b in zip(y7, t7)): continue
        for z7 in vec:
            if all(a + b <= c for a, b, c in zip(y7, z7, t7)): yield y7, z7

LISTS7 = [(4,4,4,4,4,2,2), (6,4,4,4,2,2,2), (6,6,4,2,2,2,2), (8,4,4,2,2,2,2), (8,6,2,2,2,2,2), (10,4,2,2,2,2,2), (12,2,2,2,2,2,2)]
A7 = {(4,4,4,4,4,2,2): 2048, (6,4,4,4,2,2,2): 1920, (6,6,4,2,2,2,2): 1800, (8,4,4,2,2,2,2): 1792, (8,6,2,2,2,2,2): 1680, (10,4,2,2,2,2,2): 1680, (12,2,2,2,2,2,2): 1584}
if __name__ == '__main__':
    import random
    rnd = random.Random(5)
    # (a)
    print('(a) the largest W of each list of 7 over every laying of Y and Z (main placement):')
    wmax = {}
    for t7 in LISTS7:
        # the number of signings with seven equal sums +-2 on B itself, against N24's |A_7(B)|
        assert 2 * eval('*'.join(str(comb(t, t // 2 + 1)) for t in t7)) == A7[t7]
        best = (-1, None); n = 0; pos = 0; sample = []
        for y7, z7 in layings(t7):
            n += 1
            w = W_laying(t7, y7, z7)
            if w > 0: pos += 1
            if w > best[0]: best = (w, (y7, z7))
            if w > 0 or rnd.random() < 0.003: sample.append((y7, z7, w))
        for y7, z7, w in sample:
            assert W_brute(t7, y7, z7) == w, (t7, y7, z7)
        wmax[t7] = best[0]
        nmax = sum(1 for y7, z7 in layings(t7) if W_laying(t7, y7, z7) == best[0])
        up = len(set(itertools.permutations(t7)))
        print('   %s: largest W = %d at y = %s, z = %s (%d layings, %d with W > 0; all of these and %d others checked by enumeration; %d layings have the largest W)' % (str(t7).replace(' ', ''), best[0], best[1][0], best[1][1], n, pos, len(sample) - pos, nmax))
    assert [wmax[t] for t in LISTS7] == [128, 256, 256, 512, 480, 264, 232], wmax
    # (f) the cases
    print('(f) the cases of |R| + |A(B)| in the main placement:')
    assert 6 * 26 == 156 and 156 + 2056 == 2212 and 1024 + 252 + 76 + 6 + 2 == 1360 and 512 + 1360 == 1872 and 512 + 1688 == 2200
    four = [(128, 2056), (256, 1928), (256, 1808), (512, 1800)]
    assert [a + b for a, b in four] == [2184, 2184, 2064, 2312]
    assert wmax[LISTS7[5]] + 2016 == 2280 and wmax[LISTS7[6]] + 2016 == 2248
    assert 382096 + 79488 + 8194 + 28728 == 498506 and 498506 + 2312 == 500818 and 2704156 + 500818 == 3204974
    print('   kinds 11, 13: 156 + 2056 = 2212; not one of the seven lists: 512 + 1360 = 1872; (8,6,2^5): 512 + 1688 = 2200; the four lists: 128 + 2056, 256 + 1928, 256 + 1808, 512 + 1800 = 2184, 2184, 2064, 2312; (10,4,2^5): 264 + 2016 = 2280; (12,2^6): 232 + 2016 = 2248; 498506 + 2312 = 500818')
    # (b), (c), (d)
    N24b = dict(ar.N24); N24b.update({(12,4,4,2,2): 28584, (14,4,2,2,2): 27904, (16,2,2,2,2): 27368, (12,6,2,2,2): 27126})
    def nb0(a):
        return min(2076, ar.K(a) + 932 + 120)
    rows = {}; rows_b = {}; worst_c = (0, None); col = {}; bad2 = 0; nboth = 0
    for s in ar.lists:
        m = 0; mb = 0
        for y in ar.VEC:
            if any(yt > st for yt, st in zip(y, s)): continue
            for z in ar.VEC:
                if any(yt + zt > st for yt, zt, st in zip(y, z, s)): continue
                c = tuple(st - yt - zt for st, yt, zt in zip(s, y, z)); zc = 2208 if ar.Hc(c) else 2226
                a = tuple(st - zt for st, zt in zip(s, z)); a2 = tuple(st - yt for st, yt in zip(s, y))
                b, kind = ar.sbound(s, y, z)
                m = max(m, ar.E + 36 * zc + b + ar.N24[s]); mb = max(mb, ar.E + 36 * zc + b + N24b[s])
                if kind == 'both':
                    nboth += 1
                    b0 = b - ar.extra2(a, a2)
                    col[s] = max(col.get(s, 0), b0)
                    if (set(a) == {4}) != (set(a2) == {4}):
                        other = a2 if set(a) == {4} else a
                        if not ar.inH20(other): bad2 += 1
                else:
                    cands = []
                    if not ar.heavy20(s, z): cands.append(6 * nb0(a))
                    if not ar.heavy20(s, y): cands.append(6 * nb0(a2))
                    t = ar.E + 36 * zc + min(cands) + ar.N24[s]
                    if t > worst_c[0]: worst_c = (t, (s, y, z))
        rows[s] = m; rows_b[s] = mb
    assert rows[(8,4,4,4,4)] == 501074 and max(v for k, v in rows.items() if k != (8,4,4,4,4)) == 500764
    four_lists = [(12,4,4,2,2), (14,4,2,2,2), (16,2,2,2,2), (12,6,2,2,2)]
    print('(b) without N24\'s Propositions T24 and P24 (28584, 27904, 27368, 27126 for the four lists): the four lines read ' + ', '.join('%s %d' % (str(s).replace(' ', ''), rows_b[s]) for s in four_lists) + '; the largest sum outside (8,4,4,4,4) is then %d' % max(v for k, v in rows_b.items() if k != (8,4,4,4,4)))
    assert [rows_b[s] for s in four_lists] == [497836, 497876, 498156, 500794] and max(v for k, v in rows_b.items() if k != (8,4,4,4,4)) == 500794 and rows_b[(8,4,4,4,4)] == 501074
    print('(c) without T20\'s Remark R1 (|N_7| <= 932 of Lemma C20 (7) and 2076 of Lemma N20 (c) in the place of 762 and 1906): the largest sum of a placement with a union that is not heavy is %d (%d below 501954), list %s, y = %s, z = %s' % (worst_c[0], ar.TARGET - worst_c[0], str(worst_c[1][0]).replace(' ', ''), worst_c[1][1], worst_c[1][2]))
    assert worst_c[0] == 501784
    print('(d) placements with y and z both even and proper: %d; with one union (4,4,4,4,4) beside a union that is not of H20: %d; the column "both unions heavy" without the term 2: %s' % (nboth, bad2, ', '.join(str(col[s]) for s in ar.lists)))
    assert bad2 == 0 and nboth == 574 and [col[s] for s in ar.lists] == [4608, 8706, 4736, 4352, 8192, 4496, 5280, 5376, 7712, 7680, 5484, 5592, 8640]
    # (e)
    for a in ((16,1,1,1,1), (11,6,1,1,1)):
        assert ar.K1(a) == 0 and ar.K2(a) == 0 and ar.K(a) == 0
    print('(e) K_1 = K_2 = 0 for (16,1,1,1,1) and (11,6,1,1,1)')
    # (g) one level of 7 for twenty-four elements, by Tool 1: full groups (seven sizes of one parity each) with common sums, R other elements
    def parts7(m, parity):
        """partitions of m into exactly seven positive parts of the given parity, as non-increasing tuples"""
        out = []
        def rec(left, k, cap, cur):
            if k == 0:
                if left == 0: out.append(tuple(cur))
                return
            for v in range(min(cap, left - (k - 1)), 0, -1):
                if v % 2 == parity: rec(left - v, k - 1, v, cur + [v])
        rec(m, 7, m, [])
        return out
    groups = [(g, par) for m in range(7, 25) for par in (0, 1) for g in parts7(m, par)]
    def cnt_struct(gs):
        """signings outside F_0 with seven equal sums in each full group, sum 0 on the R other elements (at most Z(R) ways)"""
        R = 24 - sum(sum(g) for g in gs)
        if R < 0: return None
        tot = 0
        ranges = [range(-min(g), min(g) + 1) for g in gs]
        for ss in itertools.product(*ranges):
            if sum(ss) == 0: continue
            p = 1
            for g, sg in zip(gs, ss):
                for r in g: p *= bn(r, sg)
            tot += p
        return tot * ar.Zr(R)
    table = []
    for i, (g1, _) in enumerate(groups):
        c = cnt_struct([g1])
        if c: table.append((c, (g1,), 24 - sum(g1)))
        for g2, _ in groups[i:]:
            if sum(g1) + sum(g2) > 24: continue
            c = cnt_struct([g1, g2])
            if c: table.append((c, (g1, g2), 24 - sum(g1) - sum(g2)))
            for g3, _ in groups:
                if sum(g1) + sum(g2) + sum(g3) <= 24 and g3 <= g2:
                    c = cnt_struct([g1, g2, g3])
                    if c: table.append((c, (g1, g2, g3), 24 - sum(g1) - sum(g2) - sum(g3)))
    table.sort(reverse=True)
    print('(g) one level of 7 of twenty-four elements, Tool 1 (seven equal sums in every full group, sum 0 on the others, not sum 0 in all): the largest numbers: ' + '; '.join('%d at %s%s' % (c, '+'.join(str(g).replace(' ', '') for g in gs), (' and %d others' % R) if R else '') for c, gs, R in table[:9]))
    assert [c for c, gs, R in table[:8]] == [2048, 1920, 1800, 1792, 1680, 1680, 1584, 1024]
    assert set(gs[0] for c, gs, R in table[:7]) == set(LISTS7) and all(len(gs) == 1 and R == 0 for c, gs, R in table[:7])
    print('after1644.py: every assertion passed')
