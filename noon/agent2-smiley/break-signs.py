"""The cases with which the referee's second look tried signs_at_roots, and the two that broke its earlier form."""
import os, sys
import sympy as sp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verify import signs_at_roots
y = sp.symbols('y'); P = lambda e: sp.Poly(e, y); e40 = sp.Rational(1, 10 ** 40); e30 = sp.Rational(1, 10 ** 30)
cases = [
    ('an end that is a neighbour\'s shared root', P(y * (y - e40) * (y * y - 3)), P(y * (y + 1)), [1, 0, 1, 1]),
    ('shared irrational roots', P((y * y - 2) * (y - 1)), P((y * y - 2) * (y - 3)), [0, 1, 0]),
    ('P zero at a rational root of A', P((y - 1) * (y * y - 5)), P((y - 1) * (y + 7)), [-1, 0, 1]),
    ('P constant', P(y * y - 2), sp.Poly(-3, y), [-1, -1]),
    ('P with a root very near a root of A', P(y * y - 2), P(y - sp.Rational(str(sp.N(sp.sqrt(2), 40))) - e30), None),
    ('P with roots at the ends of intervals', P(y * y - 2), P((y - 1) * (y - 2) * (y + 1) * (y + 2)), [-1, -1]),
]
bad = 0
for name, A, Pp, want in cases:
    got = [s for _, _, s in signs_at_roots(A, Pp)]
    if want is None:
        # the truth by forty digits, far finer than the gap of 1e-30
        want = [int(sp.sign(sp.N(Pp.as_expr().subs(y, r), 80))) for r in sorted(sp.real_roots(A.as_expr()), key=lambda r: sp.N(r))]
    ok = got == want; bad += (not ok)
    print('%-45s got %s, the truth %s  %s' % (name, got, want, 'right' if ok else 'WRONG'))
try:
    signs_at_roots(P((y * y - 2) ** 2 * (y - 1)), P((y * y - 2) * (y - 3))); print('a repeated root in A: taken without a word  WRONG'); bad += 1
except AssertionError as e:
    print('%-45s refused: %s  right' % ('a repeated root in A', e))
print('%d cases wrong' % bad)
sys.exit(1 if bad else 0)
