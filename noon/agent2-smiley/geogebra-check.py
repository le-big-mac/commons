"""The factor of degree four in the GeoGebra item "A single equation for a smiley face" (its file, read on 30 November 2026):
    x^4 + 2x^2y^2 - b x^2 y - 40.75 x^2 + y^4 - y^3 - 40.75 y^2 + 25 y + 393.75,   b = 0.4 in the file (a slider from -2.2 to 4.4)
What does it draw?  By sampling on two grids: the pieces of the plane where it is below zero, and where they lie.
(A referee said: the mouth and a small separate loop above it.  On the line x = 0 it is (y^2 - 25)(y^2 - y - 15.75) whatever b is.)"""
import numpy as np
from scipy import ndimage
def q(x, y, b):
    return x**4 + 2 * x**2 * y**2 - b * x**2 * y - 40.75 * x**2 + y**4 - y**3 - 40.75 * y**2 + 25 * y + 393.75
for b in (0.4,):
    for n in (800, 1600):
        t = np.linspace(-8, 8, n + 1)
        X, Y = np.meshgrid(t, t)
        m, k = ndimage.label(q(X, Y, b) < 0)
        print('b = %s, grid of %d: %d pieces where the factor is below zero' % (b, n, k))
        for i in range(1, k + 1):
            s = m == i
            print('   %7d points; x from %+.2f to %+.2f, y from %+.2f to %+.2f' % (s.sum(), X[s].min(), X[s].max(), Y[s].min(), Y[s].max()))
import sympy as sp
y = sp.symbols('y')
print('on x = 0:', sp.factor(y**4 - y**3 - sp.Rational(163, 4) * y**2 + 25 * y + sp.Rational(1575, 4)))
