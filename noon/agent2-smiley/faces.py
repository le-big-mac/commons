"""What other faces cost: for each face, the least degree a straight line allows, and an equation of that
degree which draws it.  The bound: a line through chosen points must meet each loop that has one of the
points inside it at two places, and all those places are different; so the degree is at least twice the
number of such loops.  (A lone point of a curve counts as a loop here: the left side does not change sign
round it, so both its slopes vanish there, and along any line through it the equation in one unknown has
that solution twice over.)  The equations: products of the first face's equation and of small circles.

What is checked here, exactly, all for the page's FIRST face (a referee found that the pupil below does not
fit the eye at three other settings of the sliders):

 A. a small circle (the pupil) lies wholly inside an eye, i.e. Q < 0 at every point of it, where
    Q = (x^2+y^2-25)^2 + (y+3)(y-2)(y-4).  The circle is walked by x = cx + r(1-t^2)/(1+t^2),
    y = cy + 2rt/(1+t^2); Q(1+t^2)^4 is then a polynomial in t of degree eight with rational coefficients;
    it has no real root (Sturm's count) and is negative at t = 0 and at the one point the walk leaves out.

 B. dots for eyes: Q' = (x^2+y^2-25)^2 + (y+3)(y-3)^2, the first face's second bracket with (y-3)^2 in
    place of (y-2)(y-4).  For y > -3 both parts are at least zero, and both are zero only where the circle
    meets the level y = 3: at (4, 3) and (-4, 3), two lone points.  For y <= -3 the same steps as verify.py's:
    the points of level slopes with Q' < 0 are counted exactly (one, on the axis), so the region Q' < 0 is one
    piece; every point of level slopes with Q' > 0 has (y+3)(y-3)^2 > 0, so the piece has no hole; and Q' > 0
    on and outside the outline's circle of radius 8."""
import os, sys
import sympy as sp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verify import signs_at_roots

t, x, y, r = sp.symbols('t x y r')
Q = (x * x + y * y - 25) ** 2 + (y + 3) * (y - 2) * (y - 4)

def pupil_inside(cx, cy, rad):
    cx, cy, rad = sp.Rational(cx), sp.Rational(cy), sp.Rational(rad)
    X = cx + rad * (1 - t * t) / (1 + t * t)
    Y = cy + 2 * rad * t / (1 + t * t)
    N = sp.Poly(sp.cancel(sp.together(Q.subs({x: X, y: Y}) * (1 + t * t) ** 4)), t)
    roots = int(N.count_roots())
    at0 = Q.subs({x: cx + rad, y: cy})
    left_out = Q.subs({x: cx - rad, y: cy})
    centre = Q.subs({x: cx, y: cy})
    return N.degree(), roots, at0, left_out, centre

print('A. a pupil: the circle (10x - 39)^2 + (10y - 31)^2 = 1, centre (3.9, 3.1), radius 0.1, in the first face')
deg, roots, at0, left_out, centre = pupil_inside('39/10', '31/10', '1/10')
print('  Q along it: a polynomial of degree %d in t with %d real roots; Q at t = 0: %s; at the point left out: %s; at the centre: %s'
      % (deg, roots, sp.N(at0, 6), sp.N(left_out, 6), sp.N(centre, 6)))
okA = roots == 0 and at0 < 0 and left_out < 0 and centre < 0
print('  %s' % ('Q < 0 all round it: the pupil lies inside the right eye (and its mirror image inside the left)' if okA else 'NOT SHOWN'))
print()

print('B. dots for eyes: Q\' = (x^2+y^2-25)^2 + (y+3)(y-3)^2')
Rx = (y + 3) * (y - 3) ** 2
R = sp.Poly(Rx, y); Rp = R.diff(y)
Qax = sp.Poly((y * y - 25) ** 2 + Rx, y); Aax = sp.Poly(4 * y * (y * y - 25), y) + Rp
ax = signs_at_roots(Aax, Qax); axR = signs_at_roots(Aax, R); axL = signs_at_roots(Aax, sp.Poly(y + 3, y))
neg_axis = [(q, l) for (_, _, q), (_, _, l) in zip(ax, axL) if q < 0]
ci_in = signs_at_roots(Rp, sp.Poly(25 - y * y, y)); ci = signs_at_roots(Rp, R)
neg_circle = [s for (_, _, ins), (_, _, s) in zip(ci_in, ci) if ins > 0 and s < 0]
zero_circle = [(lo, hi) for (lo, hi, ins), (_, _, s) in zip(ci_in, ci) if ins > 0 and s == 0]
print('  points of level slopes on the axis: %d, of them with Q\' = 0: %d, with Q\' < 0: %d (below y = -3: %d); on the circle with Q\' < 0: %d; on the circle with Q\' = 0: at y = %s (the two dots)'
      % (len(ax), sum(1 for _, _, q in ax if q == 0), len(neg_axis), sum(1 for q, l in neg_axis if l < 0), len(neg_circle), ', '.join(str(lo) for lo, hi in zero_circle)))
pos_bad = [1 for (_, _, q), (_, _, rr) in zip(ax, axR) if q > 0 and not rr > 0]
g1 = sp.Poly((r * r - 25) ** 2 + Rx.subs(y, -r), r)
outside = g1.eval(8) > 0 and int(g1.count_roots(8, sp.oo)) == 0
dots_on = [sp.expand(((x * x + y * y - 25) ** 2 + Rx).subs({x: sx * 4, y: 3})) for sx in (1, -1)]
okB = (all(q != 0 for _, _, q in ax) and len(neg_axis) == 1 and neg_axis[0][1] < 0 and not neg_circle and len(zero_circle) == 1 and zero_circle[0][0] == 3 and zero_circle[0][1] == 3
       and not pos_bad and outside and dots_on == [0, 0] and Rp.eval(5) != 0 and Rp.eval(-5) != 0)
print('  points of level slopes with Q\' > 0 and (y+3)(y-3)^2 <= 0: %d; Q\' at (4, 3) and (-4, 3): %s; (r^2-25)^2 + R(-r) at r = 8: %s, real roots beyond: %d'
      % (len(pos_bad), dots_on, g1.eval(8), int(g1.count_roots(8, sp.oo))))
print('  %s' % ('the dots: as it should be: one mouth below y = -3, two lone points at (4, 3) and (-4, 3), all inside the outline' if okB else 'the dots: NOT SHOWN'))
print()
rows = [
    ('an outline and nothing in it', 1, 'x^2 + y^2 - 64'),
    ('an outline with one loop inside', 2, '(x^2 + y^2 - 64)(x^2 + (y - 3)^2 - 1)'),
    ('two eyes and a mouth, no outline', 2, 'the second bracket alone: (x^2 + y^2 - 25)^2 + (y + 3)(y - 2)(y - 4)   [three loops: verify.out, steps 1 to 4]'),
    ('a smiley: two eyes and a mouth', 3, 'the first face\'s equation'),
    ('a smiley with dots for eyes', 3, '(x^2 + y^2 - 64)((x^2 + y^2 - 25)^2 + (y + 3)(y - 3)^2)   [B above]'),
    ('a smiley with a pupil in one eye', 4, 'the first face\'s equation times ((10x - 39)^2 + (10y - 31)^2 - 1)   [A above]'),
    ('a smiley with a pupil in each eye', 5, 'that, times ((10x + 39)^2 + (10y - 31)^2 - 1)'),
]
print('%-36s %-28s %-8s %s' % ('the face', 'loops a line can be made to', 'least', 'an equation of that degree'))
print('%-36s %-28s %-8s' % ('', 'pass inside of', 'degree'))
for name, k, eq in rows:
    print('%-36s %-28d %-8d %s' % (name, k, 2 * k, eq))
print()
print('degrees of the equations as written: 2, 2+2, 4, 2+4, 2+4, 6+2, 8+2')
raise SystemExit(0 if (okA and okB) else 1)
