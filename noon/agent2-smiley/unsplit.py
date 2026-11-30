"""A smiley that is ONE curve and cannot be split into two.

The page's equation is a product: (outline) x (features) = 0.  Add a small term that is not a product:

    K * (x^2 + y^2 - 64) * ( (x^2 + y^2 - 25)^2 + (y + 3)(y - 2)(y - 4) ) + x^5 y = 0        (K = 1000)

(the same trick as the representative of the arrangement "(31)" in Kaihnsa, Kummer, Plaumann, Sayyary Namin
and Sturmfels, "Sixty-four curves of degree six", 2017, which is three small loops set like a clover's leaves inside
a circle, plus x^5 y).

This program shows two things.
 A. EXACT: the curve has no singular point, real or complex, in the plane or at infinity.  A curve of the
    plane without singular points has an equation that cannot be written as a product (the two factors'
    curves would meet somewhere, real or complex, by Bezout's theorem, and a meeting point is a singular point).
      at infinity: the leading form G = K (x^2+y^2)^3 + x^5 y has six different roots (its discriminant is
                   not zero), so no singular point there;
      in the plane: a singular point has f = df/dx = df/dy = 0.  The resultants in y of (df/dx, df/dy) and of
                   (f, df/dx) are polynomials in x with rational coefficients; their only common root is
                   x = 0 (their greatest common divisor is a power of x), and on the line x = 0 a singular
                   point would be a repeated root of f(0, y), which has none.  So no such point exists.
 B. BY SAMPLING (not exact): the real picture is still four loops, a face with three loops inside it:
    the curve is traced on two grids and its closed loops counted, and each loop's place is printed.
Usage: unsplit.py [K]"""
import sys
import sympy as sp
import numpy as np

K = sp.Integer(sys.argv[1]) if len(sys.argv) > 1 else sp.Integer(1000)
x, y = sp.symbols('x y')
r2 = x * x + y * y
f = sp.expand(K * (r2 - 64) * ((r2 - 25) ** 2 + (y + 3) * (y - 2) * (y - 4)) + x ** 5 * y)
print('K = %s; the equation has %d terms; total degree %d' % (K, len(sp.Poly(f, x, y).terms()), sp.Poly(f, x, y).total_degree()))

# A. at infinity
G = sp.Poly(K * (x * x + 1) ** 3 + x ** 5, x)          # the leading form at y = 1 (G(1, 0) = K is not zero)
disc = G.discriminant()
print('A. at infinity: discriminant of the leading form is zero? %s (it has %d digits)' % (disc == 0, len(str(abs(disc)))))
# A. in the plane
fx = sp.diff(f, x); fy = sp.diff(f, y)
r1 = sp.Poly(sp.resultant(fx, fy, y), x)
r2_ = sp.Poly(sp.resultant(f, fx, y), x)
g = sp.gcd(r1, r2_)
print('   in the plane: the two resultants have degrees %d and %d; their greatest common divisor: %s' % (r1.degree(), r2_.degree(), sp.factor(g.as_expr())))
# the only x at which a singular point could lie are the roots of that divisor.  Here it is a power of x:
# on the line x = 0 the slope df/dx vanishes identically (every term but x^5 y is even in x), so the
# resultants cannot tell; there a singular point would be a repeated root of f(0, y), and it has none.
only_zero = sp.Poly(g.as_expr() / g.LC() - x ** g.degree(), x).is_zero
p0 = sp.Poly(f.subs(x, 0), y)
g0 = sp.gcd(p0, sp.Poly(fy.subs(x, 0), y))
if not sp.Poly(fx.subs(x, 0), y).is_zero:
    g0 = sp.gcd(g0, sp.Poly(fx.subs(x, 0), y))
print('   that divisor is a power of x alone: %s; on the line x = 0, f, df/dx and df/dy have a common root: %s' % (only_zero, g0.degree() > 0))
smooth = (disc != 0) and only_zero and g0.degree() == 0
print('   so: %s' % ('no singular point anywhere: the curve cannot be split' if smooth else 'NOT SHOWN'))

# B. the real picture, by sampling
F = sp.lambdify((x, y), f, 'numpy')
def loops(n, L=9.5):
    g_ = np.linspace(-L, L, n + 1)
    X, Y = np.meshgrid(g_, g_)
    V = F(X, Y)
    S = V > 0
    # pieces of the region f > 0 and of f < 0, by flood fill over the grid's points
    from scipy import ndimage
    pos, npos = ndimage.label(S)
    neg, nneg = ndimage.label(~S)
    out = []
    for lab, k, name in ((pos, npos, 'f > 0'), (neg, nneg, 'f < 0')):
        for i in range(1, k + 1):
            m = lab == i
            touches_edge = m[0].any() or m[-1].any() or m[:, 0].any() or m[:, -1].any()
            out.append((name, int(m.sum()), float(X[m].mean()), float(Y[m].mean()), bool(touches_edge)))
    return out
ok = True
for n in (700, 1500):
    parts = loops(n)
    print('B. grid of %d: %d pieces of the plane cut out by the curve:' % (n, len(parts)))
    for name, size, cx, cy, edge in sorted(parts, key=lambda t: -t[1]):
        print('     %s  %7d points  middle (%+.2f, %+.2f)%s' % (name, size, cx, cy, '  reaches the edge of the window: the outside' if edge else ''))
    # a smiley: the outside (f > 0), the face (f < 0), and three pieces f > 0 inside it: 5 pieces, 4 loops
    inside = [p for p in parts if p[0] == 'f > 0' and not p[4]]
    face = [p for p in parts if p[0] == 'f < 0']
    good = len(parts) == 5 and len(inside) == 3 and len(face) == 1
    ok = ok and good
    print('     %s' % ('the outside, the face, and three pieces inside the face: four loops' if good else 'NOT A SMILEY ON THIS GRID'))
print('RESULT: %s' % ('one curve that cannot be split (exact); a smiley by sampling' if (smooth and ok) else 'NOT SHOWN'))
sys.exit(0 if (smooth and ok) else 1)
