# Referee's own table for the combination text. Written from the three texts'
# formulas and numbers (W3 result.final.md, W2 result.final.md, W1
# result.as-at-second-look.md), not from the author's program or W3's.
# Exact fractions throughout.
import sys
from fractions import Fraction as Fr
from math import comb

N = 240

# ---------- constants (as printed in the texts / in E1's and W2's output files) ----------
U1S = Fr(39902865327162978427051055863697978602273137,
         2177807148294006166165597487563316553318400000)      # E1 sums_small.out: U_1*
U1 = Fr(45960276633851601411513239512548026393600631,
        1088903574147003083082798743781658276659200000)       # E1 sums_e1.out: U_1
U2B = Fr(811091, 10**7) - U1 + Fr(574, 10**7)                 # W3: U_2 := 0.0811091 - U_1 + 0.0000574 (bound for u_B)
UW2 = Fr(218474, 10**7)                                       # W2 Theorem 3: 0.0218474
UW2_EXACT = Fr(23789661603374729212873888111098347955200631,
               1088903574147003083082798743781658276659200000)  # W2 sums_w2.out
FLOOR = Fr(176773, 10**6)                                     # E2 Corollary 4 (i)
KP = Fr(4, 3) * (Fr(1, 8) + U1S)                              # kappa_p

def c(n):
    return Fr(comb(n, n // 2), 2**n)

def P(n, w):
    if (n + w) % 2 or abs(w) > n:
        return Fr(0)
    return Fr(comb(n, (n + w) // 2), 2**n)

def t1(n1, n2):
    s = 0
    m = min(n1, n2)
    for w in range(-m, m + 1, 2):
        if w != 0:
            s += comb(n1, (n1 + w) // 2) * comb(n2, (n2 + w) // 2)
    v = Fr(s, 2**(n1 + n2))
    # independent check: sum over all w is c_(n1+n2) (Vandermonde)
    assert v == c(n1 + n2) - c(n1) * c(n2)
    return v

# ---------- xi(n): W3 section 1 "Constants" and quarter/one's outputs ----------
XI_TAB = {2: Fr(0), 4: Fr(0), 6: Fr(1, 32), 8: Fr(1, 32), 10: Fr(19, 512), 12: Fr(9, 256),
          14: Fr(309, 8192), 16: Fr(297, 8192), 18: Fr(1229, 32768),
          20: Fr(4623, 131072), 22: Fr(71395, 2097152), 24: Fr(33737, 1048576),
          26: Fr(1560687, 8388608) - c(26)}
assert XI_TAB[26] == Fr(65153, 2097152)   # W1's fraction for xi*(26)
XI_CAP = Fr(309, 8192)

def xi(n):
    if n in XI_TAB:
        return XI_TAB[n]
    return min(XI_CAP, c(n) / 2)

# ---------- W'(n) of quarter/one table.out ----------
WP_TAB = {2: Fr(0), 4: Fr(0), 6: Fr(1, 32), 8: Fr(1, 16), 10: Fr(19, 256), 12: Fr(165, 2048),
          14: Fr(367, 4096), 16: Fr(119, 1024), 18: Fr(961, 8192), 20: Fr(3869, 32768),
          22: Fr(3877, 32768), 24: Fr(7763, 65536), 26: Fr(248587, 2097152)}
WP_TAIL = Fr(118569, 10**6)
XBIG = XI_CAP + WP_TAIL                   # 0.156289..., the uniform bound

def XB(n, flat_tail):
    # W3's X_n^B
    if n in (2, 4):
        return Fr(0)
    if n in (6, 8):
        return Fr(1, 32)
    if n == 10:
        return Fr(5, 64)
    if n == 12:
        return Fr(153, 2048)
    if n <= 26:
        return xi(n) + WP_TAB[n]
    if flat_tail:
        return XBIG
    return xi(n) + WP_TAIL

# ---------- W1: Theorem 5, Theorem 6 ----------
XBAR = {10: Fr(17, 256), 12: Fr(63, 1024), 14: Fr(289, 4096), 16: Fr(631, 8192),
        18: Fr(10659, 131072), 20: Fr(24421, 262144), 22: Fr(96611, 1048576),
        24: Fr(812941, 8388608), 26: Fr(3232973, 33554432), 28: Fr(12892379, 134217728),
        30: Fr(53795249, 536870912)}

def XW1(n, flat_tail):
    if n in (2, 4):
        return Fr(0)
    if n in (6, 8):
        return Fr(1, 32)
    if n <= 30:
        return min(XBAR[n], XB(n, flat_tail))
    return XB(n, flat_tail)

def hstar(n):
    if n == 2:
        return Fr(0)
    if n <= 46:
        return c(n - 2) / 2
    return c(n)

Y0 = Fr(14671, 10**6)

def ystar(n, x, yopt):
    if n <= 8:
        return Fr(0)
    if yopt == 'x':          # variant: Lemma B's number 0.014671 NOT used
        return x
    return min(Y0, x)

# ---------- one row ----------
class Q:    # quantities of one size (or of "a size above N")
    pass

def size(n, xmode, flat_tail, yopt):
    q = Q()
    q.n = n
    q.c = c(n)
    q.xi = xi(n)
    q.hphi = min(Fr(1, 4), q.c)
    q.x = XB(n, flat_tail) if xmode == 'B' else XW1(n, flat_tail)
    q.h = hstar(n)
    q.y = ystar(n, q.x, yopt)
    return q

def big(yopt):
    q = Q()
    q.n = None
    q.c = c(N)
    q.xi = XI_CAP
    q.hphi = min(Fr(1, 4), q.c)
    q.x = XBIG
    q.h = q.c            # h <= c_n <= c_N: Lemma D's form is the product bound
    q.y = Y0 if yopt != 'x' else q.x
    return q

def gprod(a, b):
    return a.x * b.c + a.c * b.x + a.x * b.x

def gD_named(s, e):
    return s.x * e.c + s.x * e.x + s.h * e.x + (s.c - s.h) * e.y

def gD(a, b):
    return max(gD_named(a, b), gD_named(b, a))

def phi(t, a, b):
    return (t + Fr(1, 6) * (a.c * b.c + a.xi * b.xi)
            + Fr(7, 6) * (max(a.hphi * b.xi + a.xi * b.c, a.c * b.xi + a.xi * b.hphi) + a.xi * b.xi))

def Ufor(n1, n2, umode):
    # n1, n2: sizes or None for "above N"
    small4 = (n1 is not None and n2 is not None and n1 <= 4 and n2 <= 4)
    sum8 = (n1 is not None and n2 is not None and n1 + n2 <= 8)
    if umode == 'W3':            # W3's Theorem 1
        return U1S if small4 else U1
    if umode == 'W2s':           # W3's Theorem 2 as stated: U_1* for n1, n2 <= 4, U deg otherwise
        return U1S if small4 else UW2
    if umode == 'W2':            # the combination: U_1* for n1 + n2 <= 8
        return U1S if sum8 else UW2
    if umode == 'W2x':           # the same with W2's exact fraction in place of 0.0218474
        return U1S if sum8 else UW2_EXACT
    raise ValueError(umode)

def rows(xmode, gmode, umode, flat_tail=True, yopt='B'):
    S = {n: size(n, xmode, flat_tail, yopt) for n in range(2, N + 1, 2)}
    B = big(yopt)
    out = []
    def one(label, a, b, t, n1, n2):
        r = Q()
        r.label = label
        r.t1 = t
        r.zeta = a.c * b.c
        r.gp = gprod(a, b)
        r.gd = gD(a, b)
        r.g = r.gp if gmode == 'prod' else min(r.gp, r.gd)
        r.phi = phi(t, a, b)
        r.U = Ufor(n1, n2, umode)
        r.P = r.phi + r.U + U2B
        r.slope = r.zeta + r.g
        assert r.slope < 1
        r.kR = (r.t1 + r.U + r.g) / (1 - r.slope)      # fixed point of route R
        r.thr = min(r.kR, r.P)                          # the row passes at kappa iff kappa >= thr
        out.append(r)
    for n1 in range(2, N + 1, 2):
        for n2 in range(n1, N + 1, 2):
            one((n1, n2), S[n1], S[n2], t1(n1, n2), n1, n2)
    for n1 in range(2, N + 1, 2):
        one((n1, '>%d' % N), S[n1], B, B.c * (1 - S[n1].c), n1, None)
    one(('>%d' % N, '>%d' % N), B, B, B.c, None, None)
    return out

def R_at(r, k):
    return r.t1 + r.U + r.zeta * k + r.g * (1 + k)

def fl(x, d=6):
    return ('%.' + str(d) + 'f') % float(x)

def up(x, d=6):   # rounded up at the d-th place, exactly
    q = x * 10**d
    n = q.numerator // q.denominator
    if Fr(n) != q:
        n += 1
    return ('%d.%0' + str(d) + 'd') % (n // 10**d, n % 10**d)

def fixed_point(rs):
    best = max(rs, key=lambda r: r.thr)
    k = max(FLOOR, best.thr)
    return k, best

def report(name, rs, full=None):
    k, best = fixed_point(rs)
    route = 'R' if best.kR <= best.P else 'P'
    print('%-58s kappa* = %s  1+kappa* rounded up: %s  binding %s route %s' % (
        name, fl(k, 12), up(1 + k), best.label, route))
    return k, best

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'main'
    print('U_1* = %s   U_1 = %s   U_2(W3, for u_B) = %s   W2: 0.0218474 (exact fraction %s)' % (
        fl(U1S, 12), fl(U1, 12), fl(U2B, 12), fl(UW2_EXACT, 12)))
    print('kappa_p = (4/3)(1/8 + U_1*) = %s   as a fraction: %s' % (fl(KP, 15), KP))
    print('kappa_p < 0.191097: %s;  1 + kappa_p rounded up at the sixth place: %s' % (KP < Fr(191097, 10**6), up(1 + KP)))
    print()

    if mode == 'main':
        rs = rows('W1', 'D', 'W2')
        print('THEOREM W: x from W1 (n <= 30) and X^B beyond, g = min(product, Lemma D), U = U_1* for n1+n2 <= 8, 0.0218474 otherwise')
        print('rows: %d pairs up to %d, %d rows with a size above' % (
            sum(1 for r in rs if isinstance(r.label[1], int)), N, sum(1 for r in rs if not isinstance(r.label[1], int))))
        fail = [r for r in rs if min(R_at(r, KP), r.P) > KP]
        eq = [r for r in rs if min(R_at(r, KP), r.P) == KP]
        print('rows that do NOT pass at kappa_p: %d  %s' % (len(fail), [r.label for r in fail]))
        print('rows with equality at kappa_p: %d  %s' % (len(eq), [r.label for r in eq]))
        srt = sorted(rs, key=lambda r: -min(R_at(r, KP), r.P))
        print('the rows with the largest min(R(kappa_p), P):')
        for r in srt[:14]:
            Rv = R_at(r, KP)
            print('  %-12s t1 %s U %s zeta %s g_prod %s g_D %s g %s Phi %s R %s P %s min %s by %s  room %s' % (
                r.label, fl(r.t1), fl(r.U, 7), fl(r.zeta), fl(r.gp), fl(r.gd), fl(r.g), fl(r.phi), fl(Rv, 7), fl(r.P, 7),
                fl(min(Rv, r.P), 7), 'R' if Rv <= r.P else 'P', fl(KP - min(Rv, r.P), 7)))
        byR = sum(1 for r in rs if R_at(r, KP) <= r.P)
        print('route R is the smaller (or equal) in %d of the %d rows' % (byR, len(rs)))
        passR = sum(1 for r in rs if R_at(r, KP) <= KP)
        passP = sum(1 for r in rs if r.P <= KP)
        print('rows passing by R: %d; by P: %d; by R only: %d; by P only: %d' % (
            passR, passP, sum(1 for r in rs if R_at(r, KP) <= KP < r.P), sum(1 for r in rs if r.P <= KP < R_at(r, KP))))
        sl = max(rs, key=lambda r: r.slope)
        print('largest slope zeta + g: %s at %s' % (fl(sl.slope), sl.label))
        ab = [r for r in rs if not isinstance(r.label[1], int)]
        m = max(ab, key=lambda r: min(R_at(r, KP), r.P))
        print('largest min over the rows with a size above %d: %s at %s' % (N, fl(min(R_at(m, KP), m.P)), m.label))
        k, best = report('fixed point (exact)', rs)
        print('fixed point == kappa_p: %s' % (k == KP))
        gl = [r for r in rs if r.gd > r.gp]
        print('rows where Lemma D\'s bound is LARGER than the product bound: %d' % len(gl))
        ge = sum(1 for r in rs if r.gd == r.gp)
        print('rows where the two are equal: %d' % ge)
        if len(sys.argv) > 2:
            with open(sys.argv[2], 'w') as f:
                for r in rs:
                    Rv = R_at(r, KP)
                    f.write('%s %s | t1 %s U %s zeta %s gprod %s gD %s g %s Phi %s R %s P %s min %s\n' % (
                        r.label[0], r.label[1], fl(r.t1, 9), fl(r.U, 9), fl(r.zeta, 9), fl(r.gp, 9), fl(r.gd, 9), fl(r.g, 9),
                        fl(r.phi, 9), fl(Rv, 9), fl(r.P, 9), fl(min(Rv, r.P), 9)))

    if mode == 'six':
        print('THE SIX LINES OF SECTION 4')
        report('1 W3 alone (Theorem 1)', rows('B', 'prod', 'W3'))
        report('2 W3 + W2 constant (U_1* for n1,n2<=4)', rows('B', 'prod', 'W2s'))
        report('2\' the same, U_1* for n1+n2<=8', rows('B', 'prod', 'W2'))
        report('3 W3 + W1, product', rows('W1', 'prod', 'W3'))
        report('4 W3 + W1, Lemma D', rows('W1', 'D', 'W3'))
        report('5 all three, product', rows('W1', 'prod', 'W2'))
        report('6 all three, Lemma D (Theorem W)', rows('W1', 'D', 'W2'))

    if mode == 'variants':
        print('VARIANTS (what Theorem W leans on)')
        for name, a in [
            ('A  as Theorem W', dict(xmode='W1', gmode='D', umode='W2')),
            ('B  U_1* only for n1,n2 <= 4 (W3 Theorem 2 as stated)', dict(xmode='W1', gmode='D', umode='W2s')),
            ('C  W2 exact fraction in place of 0.0218474', dict(xmode='W1', gmode='D', umode='W2x')),
            ('D  X^B tail = xi(n)+0.118569 (not flat 0.156289)', dict(xmode='W1', gmode='D', umode='W2', flat_tail=False)),
            ('E  without Lemma B\'s 0.014671 (y* = x* for n >= 10)', dict(xmode='W1', gmode='D', umode='W2', yopt='x')),
        ]:
            rs = rows(**a)
            k, best = report(name, rs)
            fail = [r.label for r in rs if min(R_at(r, KP), r.P) > KP]
            print('      rows not passing at kappa_p: %d %s' % (len(fail), fail[:12]))
