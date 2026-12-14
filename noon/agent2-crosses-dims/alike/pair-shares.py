# pair-shares.py KMIN KMAX HMAX : the shares f(z, w) of the points that have a centre in layer z AND in layer w, in exact fractions.
#
# In a finite graph with K neighbours at every point and a perfect packing in H layers (the equation is the referee's, of its eighth look):
#   p(z) = the share of the points with a centre in layer z:   p(z-1) + (K+1) p(z) + p(z+1) = 1,  p(0) = p(H+1) = 0   (one solution);
#   for layers z, w two apart at least, counting from both ends the joinings between points with a centre in z and points with one in w:
#        f(z, w-1) + f(z, w+1) - f(z-1, w) - f(z+1, w) = p(z) - p(w),     f = 0 when the layers are less than three apart or outside 1..H.
# Marching up the diagonals w - z = 3, 4, 5, ... from the bottom (f(0, .) = 0) this FIXES every f(z, w), whatever the graph.  A share
# cannot be negative, nor greater than p(z) or p(w), and at the top the march must close (f(z, H+1) = 0).  The program prints, for
# each K and H, whether the march closes and the least f, and where it is.
import sys
from fractions import Fraction as F
KMIN = int(sys.argv[1]); KMAX = int(sys.argv[2]); HMAX = int(sys.argv[3])
def layer_shares(k, h):
    u = [F(0), F(0)]; v = [F(0), F(1)]
    for z in range(1, h + 1): u.append(1 - (k + 1) * u[z] - u[z - 1]); v.append(-(k + 1) * v[z] - v[z - 1])
    t = -u[h + 1] / v[h + 1]; return [u[z] + t * v[z] for z in range(h + 2)]
for k in range(KMIN, KMAX + 1):
    line = []
    for h in range(1, HMAX + 1):
        p = layer_shares(k, h); f = {}
        def g(z, w):
            if z > w: z, w = w, z
            if z < 1 or w > h + 1 or w - z < 3: return F(0)
            return f.get((z, w), F(0))
        ok = True
        for d in range(3, h + 2):                       # the diagonal w - z = d, from the equation at (z, w - 1)
            for z in range(1, h + 2 - d):
                w = z + d                                # wanted: f(z, w), from the equation at (z, w-1): f(z,w-2) + f(z,w) - f(z-1,w-1) - f(z+1,w-1) = p(z) - p(w-1)
                val = p[z] - p[w - 1] - g(z, w - 2) + g(z - 1, w - 1) + g(z + 1, w - 1)
                if w <= h: f[(z, w)] = val
                elif val != 0: ok = False                # w = h + 1: the march must close
        worst = min(f.items(), key=lambda kv: kv[1]) if f else None
        over = [zw for zw, val in f.items() if val > min(p[zw[0]], p[zw[1]])]
        line.append('h=%d: %s%s%s' % (h, 'closes' if ok else 'DOES NOT CLOSE', '' if worst is None else ('; least f%s = %s' % (worst[0], worst[1])) + (' NEGATIVE' if worst[1] < 0 else ''), '; f above p at %s' % over[:2] if over else ''))
    print('k = %d:  ' % k + ' | '.join(line), flush=True)
