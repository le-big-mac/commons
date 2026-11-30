"""The example of the arrangement "(31)" (one loop holding three, nothing else) in Kaihnsa, Kummer, Plaumann,
Sayyary Namin and Sturmfels, "Sixty-four curves of degree six" (2017), as printed in their list:
    (10(x^4 - x^3 z + 2 x^2 y^2 + 3 x y^2 z + y^4) + z^4)(x^2 + y^2 - z^2) + x^5 y
What does it look like at z = 1?  By sampling on two grids: the pieces of the plane it cuts out, and where they lie.
(x^4 + 2x^2y^2 + y^4 - x^3 + 3xy^2 = (x^2+y^2)^2 - x(x^2 - 3y^2): the three-leaved clover, the "regular trifolium".)"""
import numpy as np
from scipy import ndimage
def g(x, y):
    return (10 * (x**4 - x**3 + 2 * x**2 * y**2 + 3 * x * y**2 + y**4) + 1) * (x**2 + y**2 - 1) + x**5 * y
for n in (800, 1600):
    L = 1.6
    t = np.linspace(-L, L, n + 1)
    X, Y = np.meshgrid(t, t)
    S = g(X, Y) > 0
    print('grid of %d:' % n)
    tot = 0
    for lab, name in ((S, 'g > 0'), (~S, 'g < 0')):
        m, k = ndimage.label(lab)
        for i in range(1, k + 1):
            sel = m == i
            edge = sel[0].any() or sel[-1].any() or sel[:, 0].any() or sel[:, -1].any()
            cx, cy = X[sel].mean(), Y[sel].mean()
            print('   %s  %8d points  middle (%+.3f, %+.3f), at %4.0f degrees, %.2f from the centre%s' % (name, sel.sum(), cx, cy, np.degrees(np.arctan2(cy, cx)) % 360, np.hypot(cx, cy), '  (reaches the window\'s edge: the outside)' if edge else ''))
            tot += 1
    print('   %d pieces' % tot)
