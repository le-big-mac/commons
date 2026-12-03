# Referee, second look.  (1) The author's second family, formed from the words of part 4 of the revised text: combs on
# Z_35 = Z_5 x Z_7 with TWO full rows (cosets of order 5) across one column (the coset of order 7).  Bad at 35 iff each row
# has one sum alpha_y at its four places off the column, its corner alpha_y + beta, every other place of the column beta;
# then bad at 5 iff beta = 0, bad at 7 iff every alpha_y = 0.  Exact integers.  Held first against exact counts (rcount.py).
# (2) ALL crosses (one row) of 10 to M elements: which has the largest share.
import sys, itertools, random
from fractions import Fraction as Fr
from math import comb
import rlib as L

PAT = ((5, 1), (7, 1))


def C(n, u):
    if (n + u) % 2 or abs(u) > n:
        return 0
    return comb(n, (n + u) // 2)


def comb_count(rows, col, corners):
    """rows: lists of four sizes (>= 1); col: the sizes of the column outside the rows (>= 1); corners: sizes >= 0"""
    lob = min(col) if col else 0
    tot = 0
    for beta in range(-lob, lob + 1):
        if beta == 0:
            continue
        pc = 1
        for n in col:
            pc *= C(n, beta)
        if pc == 0:
            continue
        PR, P0 = 1, 1
        for four, cn in zip(rows, corners):
            lo = min(four)
            R = 0
            for a in range(-lo, lo + 1):
                t = C(cn, a + beta)
                if t == 0:
                    continue
                for n in four:
                    t *= C(n, a)
                R += t
            R0 = C(cn, beta)
            for n in four:
                R0 *= C(n, 0)
            PR *= R
            P0 *= R0
        tot += pc * (PR - P0)
    return tot


def elem(a, b):
    return (21 * a + 15 * b) % 35          # = a modulo 5, = b modulo 7


def multiset(rows, col, corners):
    B = []
    j = len(rows)
    for y, (four, cn) in enumerate(zip(rows, corners)):
        for a, n in zip((1, 2, 3, 4), four):
            B += [elem(a, y)] * n
        B += [elem(0, y)] * cn
    for b, n in zip(range(j, 7), col):
        B += [elem(0, b)] * n
    return B


def validate():
    import rcount
    rng = random.Random(5)
    n, withs = 0, 0
    while n < 60:
        j = rng.choice([1, 2, 2])
        m = rng.choice([12, 14, 16, 18]) if j == 1 else rng.choice([14, 16, 18])
        rows = [[rng.choice([1, 1, 2])] * 4 for _ in range(j)]
        col = [rng.choice([1, 1, 2])] * (7 - j)
        corners = [rng.choice([0, 0, 1, 2]) for _ in range(j)]
        rest = m - sum(map(sum, rows)) - sum(col) - sum(corners)
        if rest < 0:
            continue
        w = rng.randrange(3)
        if w == 0:
            rows[0][0] += rest
        elif w == 1:
            col[0] += rest
        else:
            corners[0] += rest
        B = multiset(rows, col, corners)
        assert len(B) == m
        bad = {d: rcount.bad_set(B, d) for d in (5, 7, 35)}
        cnt = int((bad[35] & ~bad[5] & ~bad[7]).sum())
        assert cnt == comb_count(rows, col, corners), (rows, col, corners, cnt, comb_count(rows, col, corners))
        st = rcount.structure(B, 35, 35)
        assert st['fully'] and st['pat'] == PAT and st['k'] == 1
        n += 1
        withs += cnt > 0
    print('the comb formula against exact counts of signings (bad at 35, not at 5, not at 7): equal on %d combs with one or two rows, 12 to 18 elements (%d with a signing)' % (n, withs))


validate()
M0, M1, MX = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
odd4 = list(itertools.combinations_with_replacement((3, 1), 4))
even4 = list(itertools.combinations_with_replacement((4, 2), 4))
rowopts = odd4 + even4
colopts = list(itertools.combinations_with_replacement((3, 1), 5)) + list(itertools.combinations_with_replacement((4, 2), 5))
print('combs with two rows: the eight places of the rows and the five of the column of 1 to 4 elements (one parity in a row, one in the column), corners of 0 to 3, the rest on one or two heavy places')
print('m | combs | with a signing | largest share | where | /Lemma 2 (true h) | /Lemma 3 (c) | /Lemma 3 (d) | largest share/(3 (d)) over the family | rank R and E there')
for m in range(M0, M1 + 1, 2):
    best, arg, nconf, nsig = -1, None, 0, 0
    bestq, argq = Fr(0), None
    for i1, r1 in enumerate(rowopts):
        for r2 in rowopts[i1:]:
            for col in colopts:
                for c1 in range(4):
                    for c2 in range(4):
                        rest = m - sum(r1) - sum(r2) - sum(col) - c1 - c2
                        if rest < 0:
                            continue
                        for where in range(5):
                            R1, R2, CL, cc = list(r1), list(r2), list(col), [c1, c2]
                            if where == 0:
                                R1[0] += rest
                            elif where == 1:
                                CL[0] += rest
                            elif where == 2:
                                cc[0] += rest
                            elif where == 3:
                                if rest % 2:
                                    continue
                                R1[0] += rest // 2
                                CL[0] += rest // 2
                            else:
                                if rest % 2:
                                    continue
                                R1[0] += rest // 2
                                R2[0] += rest // 2
                            v = comb_count([R1, R2], CL, cc)
                            nconf += 1
                            if v == 0:
                                continue
                            nsig += 1
                            N = 13 + (cc[0] > 0) + (cc[1] > 0)
                            h = max(max(R1), max(R2), max(CL), max(cc))
                            b1, b2, b3 = L.three(m, PAT, 1, N, hsize=h)
                            sh = Fr(v, 2 ** m)
                            assert sh <= b1 and sh <= b2 and sh <= b3, ('ABOVE a bound', m, R1, R2, CL, cc)
                            if v > best:
                                best, arg, bb = v, (tuple(R1), tuple(R2), tuple(CL), tuple(cc)), (b1, b2, b3)
                            if sh / b3 > bestq:
                                bestq, argq = sh / b3, (tuple(R1), tuple(R2), tuple(CL), tuple(cc), N)
    sh = Fr(best, 2 ** m)
    Nq = argq[4]
    Eq = max(L.ceildiv(Nq * 24, 35), 9)
    print('%d | %d | %d | %.3e | %s | %.4f | %.4f | %.4f | %.4f at %s | R = %d, E = %d' % (
        m, nconf, nsig, float(sh), arg, float(sh / bb[0]), float(sh / bb[1]), float(sh / bb[2]), float(bestq), argq[:4], Nq - 3, Eq))
    sys.stdout.flush()


# ---- all crosses of m elements
def parts(total, n, mx=None):
    if n == 0:
        if total == 0:
            yield ()
        return
    top = total - (n - 1) if mx is None else min(mx, total - (n - 1))
    for a in range(top, 0, -1):
        if a * n < total:
            break
        for rest in parts(total - a, n - 1, a):
            yield (a,) + rest


print('ALL crosses (six classes on the coset of order 7, four on the coset of order 5, each of at least one element, a corner of 0 or more):')
for m in range(10, MX + 1, 2):
    best, arg, n = -1, None, 0
    for corner in range(0, m - 9):
        for a in range(6, m - corner - 3):
            b = m - corner - a
            for six in parts(a, 6):
                for four in parts(b, 4):
                    v = comb_count([list(four)], list(six), [corner])
                    n += 1
                    if v > best:
                        best, arg = v, (six, four, corner)
    sh = Fr(best, 2 ** m)
    print('   m = %d: %d crosses; the largest share %s at %s; equal to c_(m-9)/256: %s' % (m, n, sh, arg, sh == L.c(m - 9) / 256))
    sys.stdout.flush()
