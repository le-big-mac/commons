# Referee: Lemma 3 (d) at the pattern {5, 7} at the sizes where it carries S1 (34 to 54), which counts of 10 to 18
# elements cannot reach (there its bound is the constant 1/512).  A "cross" on Z_35: the coset of order 7 through a point
# (six classes besides the point), the coset of order 5 through it (four classes besides it), and the point (the corner).
# A signing is bad at 35 iff the six have one sum u, the four one sum v and the corner the sum u + v; it is bad at 5 iff
# u = 0 and at 7 iff v = 0.  So the number of signings new at 35 is
#     sum over u != 0, v != 0 of prod_6 C(n, (n+u)/2) * prod_4 C(n, (n+v)/2) * C(n_c, (n_c+u+v)/2)      (exact integers).
# The formula is first held against exact counts (the reduction modulo Phi_35 of my rcount.py) on crosses of 10 to 16 elements.
import sys, itertools, random
from fractions import Fraction as Fr
from math import comb
import rlib as L

PAT = ((5, 1), (7, 1))


def bino(n, w):
    if (n + w) % 2 or abs(w) > n:
        return 0
    return comb(n, (n + w) // 2)


def new_at_35(six, four, corner):
    lo_u, lo_v = min(six), min(four)
    tot = 0
    for u in range(-lo_u, lo_u + 1):
        if u == 0:
            continue
        pu = 1
        for n in six:
            pu *= bino(n, u)
        if pu == 0:
            continue
        for v in range(-lo_v, lo_v + 1):
            if v == 0:
                continue
            pv = bino(corner, u + v)
            if pv == 0:
                continue
            for n in four:
                pv *= bino(n, v)
            tot += pu * pv
    return tot


def multiset(six, four, corner):
    # the point 0; coset of order 7: multiples of 5; coset of order 5: multiples of 7
    B = [0] * corner
    for i, n in enumerate(six):
        B += [5 * (i + 1)] * n
    for i, n in enumerate(four):
        B += [7 * (i + 1)] * n
    return B


def validate():
    import rcount
    rng = random.Random(3)
    n = 0
    for _ in range(400):
        if n == 60:
            break
        m = rng.choice([10, 12, 14, 16])
        six = [rng.choice([1, 1, 1, 2, 3]) for _ in range(6)]
        four = [rng.choice([1, 1, 1, 2, 3]) for _ in range(4)]
        corner = m - sum(six) - sum(four)
        if corner < 0:
            continue
        B = multiset(six, four, corner)
        bad = {d: rcount.bad_set(B, d) for d in (5, 7, 35)}
        cnt = int((bad[35] & ~bad[5] & ~bad[7]).sum())
        assert cnt == new_at_35(six, four, corner), (six, four, corner, cnt)
        st = rcount.structure(B, 35, 35)
        assert st['fully'] and st['pat'] == PAT and st['k'] == 1 and st['N'] == 10 + (corner > 0)
        n += 1
    print('the formula for crosses against exact counts on %d crosses of 10 to 16 elements: equal in all' % n)


validate()
M0, M1, top = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
small = list(range(1, top + 1))
print('crosses: ten of the eleven classes of 1 to %d elements each, the rest of the m elements on one class (a class of the six, of the four, or the corner)' % top)
print('m | largest share new at 35 over these crosses | where (six; four; corner) | Lemma 2 with the true h | Lemma 3 (c) | Lemma 3 (d) | share/(3 (d)) | T(m; {5,7}) of the table | share/T')
worst = (Fr(0), None)
for m in range(M0, M1 + 1, 2):
    best, arg, nconf, bb = -1, None, 0, None
    viol = 0
    for six in itertools.combinations_with_replacement(small, 6):
        for four in itertools.combinations_with_replacement(small, 4):
            for corner in [0] + small:
                rest = m - sum(six) - sum(four) - corner
                if rest < 0:
                    continue
                for where in range(3):
                    s6, s4, cc = list(six), list(four), corner
                    if where == 0:
                        s6[0] += rest
                    elif where == 1:
                        s4[0] += rest
                    else:
                        cc += rest
                    v = new_at_35(s6, s4, cc)
                    nconf += 1
                    h = max(max(s6), max(s4), cc)
                    b1, b2, b3 = L.three(m, PAT, 1, 10 + (cc > 0), hsize=h)
                    if Fr(v, 2 ** m) > min(b1, b2, b3):
                        viol += 1
                        print('   ABOVE a bound:', m, s6, s4, cc, v)
                    if v > best:
                        best, arg, bb = v, (tuple(s6), tuple(s4), cc), (b1, b2, b3)
    share = Fr(best, 2 ** m)
    T = L.Tmax(m, PAT)[0]
    assert share <= T
    q = share / bb[2]
    if q > worst[0]:
        worst = (q, m)
    print('%d | %.7f | %s | %.7f | %.7f | %.7f | %.4f | %.7f | %.4f   (%d crosses, above a bound: %d)' % (
        m, float(share), arg, float(bb[0]), float(bb[1]), float(bb[2]), float(q), float(T), float(share / T), nconf, viol))
    sys.stdout.flush()
print('largest share/(Lemma 3 (d)) at the best cross: %.4f at m = %d' % (float(worst[0]), worst[1]))
