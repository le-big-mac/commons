"""Is the picture what it seems?  For the equation

    (x^2 + y^2 - F) * ( (x^2 + y^2 - 25)^2 + c (y - m)(y - a)(y - b) ) = 0

with rational F, c, m, a, b, c > 0, m < a < b, F a square  (the page's first face: F = 64, c = 1, m = -3, a = 2, b = 4)
this program shows, in exact arithmetic, that the solutions are EXACTLY four closed loops: the circle of
radius sqrt(F), and inside it three loops, none inside another, two above the level between mouth and eyes
(one each side of the y-axis) and one below it.

Write C = x^2 + y^2 - 25, R(y) = c (y - m)(y - a)(y - b), Q = C^2 + R.  The steps, each printed with its figures:

 1. every point where both slopes of Q vanish (dQ/dx = 4xC = 0, so x = 0 or C = 0; dQ/dy = 4yC + R'(y) = 0):
       on the axis x = 0:   the real roots of 4y(y^2 - 25) + R'(y);
       on the circle C = 0: the real roots of R'(y) with y^2 < 25, at x = +-sqrt(25 - y^2)
       (a root with y^2 = 25 would be a point of the axis, found there; the program checks that R'(+-5) is not 0).
    The SIGN of Q at each is found exactly: the root is shut in an interval with rational ends that holds no
    root of the polynomial whose sign is wanted, and that polynomial is worked out at one end.  (Until a referee
    said so, the signs were read from forty digits.)  The values printed beside them are for the eye only.
 2. exactly three of them have Q < 0: one on the axis below the level y = y0, and a mirror pair above it.
    Far away Q is large, so every piece of the region Q < 0 is bounded and holds a point where Q is least; there
    both slopes vanish; so there are at most three pieces.
 3. Q > 0 all along the level y = y0 = (m + a)/2 (there Q = C^2 + R(y0) and R(y0) > 0), and all along the
    axis x = 0 above it (no real root of Q(0, y) for y >= y0, counted exactly).  The level parts the mouth's
    point from the eyes' points, and the half-axis above it parts the two eyes' points (they lie off the axis):
    three different pieces, so exactly three, each with one such point and no other point of level slopes.
 4. no point with Q = 0 has both slopes zero (step 1 found none), so the solutions form smooth curves and Q
    changes sign across them: every solution lies on the edge of a piece where Q < 0.  No piece has a hole: a
    hole would be a bounded piece of the region Q > 0, with a point where Q is greatest, which would be a point
    of level slopes with Q > 0; but at every such point R(y) > 0, so Q > 0 along the whole horizontal line
    through it, which runs off to infinity.  A bounded piece of the plane without a hole, whose edge is smooth,
    is bounded by one closed loop (a fact of topology, used and not checked here).
 5. Q > 0 on and outside the circle x^2 + y^2 = F:  on the circle of radius r >= sqrt(F) the least of Q is at
    least (r^2 - 25)^2 + the least of R on [-r, r].  Below m, R is negative and falls as y falls (this needs
    c > 0 and m < a < b), so there its least is R(-r): the polynomial (r^2 - 25)^2 + R(-r) is positive at
    r = sqrt(F) and has no real root beyond (counted exactly).  Above m, R is at least 0 or its value at its
    low turning point, and (F - 25)^2 plus that value is positive (sign found exactly), while (r^2 - 25)^2 only
    grows with r.  So the three loops lie inside the face, and the face's circle is the only other solution.

Usage: verify.py            the page's first face
       verify.py all        every face the page's sliders can make (printed as a table; exit 1 if any fails)"""
import sys
import sympy as sp

y, r = sp.symbols('y r', real=True)

def signs_at_roots(A, P):
    """A, P polynomials in y with rational coefficients, A without repeated roots.  For each real root of A, in
    rising order: (lo, hi, sign): the root lies in [lo, hi] and sign is the sign of P at the root (0 if P is zero
    there).  Exact.  A root that is a rational number comes as a point, lo = hi; any other lies strictly inside
    its interval, whose ends may be roots of its neighbours.  (The referee's second look broke an earlier form of
    this with A = y(y - 10^-40)(y^2 - 3), P = y(y + 1): an end that was a neighbour's root was taken for the root.)"""
    assert all(mult == 1 for _, mult in A.sqf_list()[1]), 'A has a repeated root'
    def inside(Z, lo, hi):
        """how many roots Z has strictly between lo and hi"""
        return int(Z.count_roots(lo, hi)) - (1 if Z.eval(lo) == 0 else 0) - (1 if Z.eval(hi) == 0 else 0)
    out = []
    common = sp.gcd(A, P)
    for (lo, hi), mult in A.intervals():
        if lo == hi:
            v = P.eval(lo)
            out.append((lo, hi, 0 if v == 0 else (1 if v > 0 else -1))); continue
        # the root lies strictly inside (lo, hi) and is A's only root there; it is a root of P exactly when the
        # common divisor of A and P (all of whose roots are roots of A) has a root strictly inside
        if common.degree() > 0 and inside(common, lo, hi) > 0:
            out.append((lo, hi, 0)); continue
        k = 0
        while inside(P, lo, hi) > 0:
            lo, hi = A.refine_root(lo, hi, steps=4); k += 1
            assert k < 4000, 'the root could not be parted from the roots of the other polynomial'
        v = P.eval((lo + hi) / 2)          # P has no root strictly inside, so it keeps one sign there
        assert v != 0
        out.append((lo, hi, 1 if v > 0 else -1))
    return out

def check(F, c, m, a, b, say=True):
    F, c, m, a, b = [sp.Rational(str(v)) for v in (F, c, m, a, b)]
    assert c > 0 and m < a < b, 'the argument needs c > 0 and m < a < b'
    rF = sp.sqrt(F)
    assert rF.is_rational and F > 25, 'the argument is written for F a square above 25'
    out = []
    def p(s):
        out.append(s)
    ok = True
    Rx = c * (y - m) * (y - a) * (y - b)
    R = sp.Poly(Rx, y); Rp = R.diff(y)
    Qax = sp.Poly((y * y - 25) ** 2 + Rx, y)                 # Q on the axis x = 0
    Aax = sp.Poly(4 * y * (y * y - 25), y) + Rp              # dQ/dy on the axis
    y0 = (m + a) / 2
    lvl = sp.Poly(y - y0, y)
    # 1. the points of level slopes, with exact signs
    pts = []                                                  # (kind, y as a float for the eye, sign of Q, sign of R, sign of y - y0, how many points)
    sQ = signs_at_roots(Aax, Qax); sR = signs_at_roots(Aax, R); sL = signs_at_roots(Aax, lvl)
    def eye(A, lo, hi):
        """the root once more, shut in to a ten-thousand-millionth, for the values printed for the eye"""
        if lo == hi: return lo
        lo, hi = A.refine_root(lo, hi, eps=sp.Rational(1, 10 ** 10))
        return (lo + hi) / 2
    for (lo, hi, q), (_, _, rr), (_, _, l) in zip(sQ, sR, sL):
        ym = eye(Aax, lo, hi)
        pts.append(('axis', float(ym), q, rr, l, 1, float(Qax.eval(ym)), float(R.eval(ym))))
    if Rp.eval(5) == 0 or Rp.eval(-5) == 0:
        ok = False; p('   FAIL: a turning point of R at y = 5 or -5')
    inside = signs_at_roots(Rp, sp.Poly(25 - y * y, y)); cR = signs_at_roots(Rp, R); cL = signs_at_roots(Rp, lvl)
    for (lo, hi, ins), (_, _, rr), (_, _, l) in zip(inside, cR, cL):
        if ins > 0:
            ym = eye(Rp, lo, hi)
            pts.append(('circle', float(ym), rr, rr, l, 2, float(R.eval(ym)), float(R.eval(ym))))
    n_pts = sum(t[5] for t in pts)
    p('1. points where both slopes of Q vanish: %d' % n_pts)
    for kind, yv, q, rr, l, k, qv, rv in pts:
        xs = '0' if kind == 'axis' else '+-%.5f' % (25 - yv * yv) ** 0.5
        p('     on the %-6s  x = %-10s y = %+9.5f   Q %s 0 (about %+10.3f)   R(y) %s 0 (about %+9.3f)%s'
          % (kind, xs, yv, '<' if q < 0 else '>' if q > 0 else '=', qv, '<' if rr < 0 else '>' if rr > 0 else '=', rv, '   two points' if k == 2 else ''))
    if any(t[2] == 0 for t in pts):
        ok = False; p('   FAIL: a point of level slopes with Q = 0')
    # 2. three with Q < 0, placed as a mouth and two eyes
    neg = [t for t in pts if t[2] < 0]
    mouth = [t for t in neg if t[0] == 'axis' and t[4] < 0]
    eyes = [t for t in neg if t[0] == 'circle' and t[4] > 0]
    good2 = sum(t[5] for t in neg) == 3 and len(mouth) == 1 and len(eyes) == 1
    p('2. with Q < 0: %d (on the axis below y0 = %s: %d; a mirror pair on the circle above it: %d)  %s'
      % (sum(t[5] for t in neg), y0, len(mouth), 2 * len(eyes), 'as it should be' if good2 else 'FAIL'))
    ok = ok and good2
    # 3. the level y = y0 and the axis above it
    Ry0 = R.eval(y0)
    axis_roots = int(Qax.count_roots(y0, sp.oo))
    good3 = Ry0 > 0 and axis_roots == 0
    p('3. R(y0) = %s > 0: %s;  real roots of Q(0, y) for y >= y0: %d  %s' % (Ry0, Ry0 > 0, axis_roots, 'as it should be' if good3 else 'FAIL'))
    ok = ok and good3
    # 4. no hole
    posp = [t for t in pts if t[2] > 0]
    bad4 = [t for t in posp if not t[3] > 0]
    p('4. points of level slopes with Q > 0: %d; of them with R(y) <= 0: %d  %s' % (sum(t[5] for t in posp), sum(t[5] for t in bad4), 'as it should be' if not bad4 else 'FAIL'))
    ok = ok and not bad4
    # 5. outside the face
    g1 = sp.Poly((r * r - 25) ** 2 + Rx.subs(y, -r), r)
    n1 = int(g1.count_roots(rF, sp.oo)); v1 = g1.eval(rF)
    low = signs_at_roots(Rp, sp.Poly((F - 25) ** 2 + Rx, y))  # (F - 25)^2 + R at the turning points of R: all must be positive
    good5 = n1 == 0 and v1 > 0 and all(s > 0 for _, _, s in low) and (-rF < m)
    p('5. (r^2-25)^2 + R(-r) at r = sqrt(F): %s, real roots beyond: %d;  (F-25)^2 + R at the turning points of R: %s  %s'
      % (v1, n1, ' and '.join('positive' if s > 0 else 'NOT positive' for _, _, s in low), 'as it should be' if good5 else 'FAIL'))
    ok = ok and good5
    if say:
        print('F = %s, c = %s, m = %s, eyes between y = %s and y = %s' % (F, c, m, a, b))
        print('\n'.join(out))
        print('RESULT: %s' % ('the solutions are exactly four loops: a smiley' if ok else 'NOT SHOWN'))
    return ok, out, min(abs(t[6]) for t in pts)

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'all':
        import json, os
        here = os.path.dirname(os.path.abspath(__file__))
        S = json.load(open(os.path.join(here, 'settings.json')))
        bad = 0; n = 0; least = None
        print('every face the page can make: F = %s, eyes between %s and %s' % (S['F'], S['a'], S['b']))
        print('rows: where the grin begins (m); columns: the ink (c)')
        print('   m      ' + ''.join('c=%-7s' % c for c in S['c']))
        for m in S['m']:
            row = []
            for c in S['c']:
                ok, _, small = check(S['F'], c, m, S['a'], S['b'], say=False)
                n += 1; bad += (not ok)
                if least is None or small < least[0]: least = (small, m, c)
                row.append('smiley' if ok else 'FAIL')
            print('  %-6s  ' % m + ''.join('%-9s' % v for v in row), flush=True)
        print('the value of Q nearest to zero at any point of level slopes, over all faces: about %.3f (m = %s, c = %s)' % least)
        print('%d faces, %d not shown to be a smiley' % (n, bad))
        sys.exit(1 if bad else 0)
    ok, _, _ = check(64, 1, -3, 2, 4)
    sys.exit(0 if ok else 1)
