# Reader, sixteenth look: what a search along the last step beyond the box could have gained, from the figures of
# the author's look along that line (line-look-11.out) and the convexity of the worth along a line.
# The worth (the cube's ceiling and 700 times the beams' excess) is a sum of largest values of functions that are
# linear in the numbers, with weights that are not negative: convex.  So for f(t) = worth(u + t (u - v)):
#   for t > 0:      f(t) >= f(0) + t * (f(0) - f(a)) / (0 - a)        for any a < 0   (the slope cannot fall),
#   for t < b:      f(t) >= f(b) - (b - t) * (f(c) - f(b)) / (c - b)  for any b < c   (the same from the right).
# usage: python -I -B rdr16_line.py LINE-LOOK.out BOX-12.out
import sys, re
from fractions import Fraction as Fr
t = open(sys.argv[1]).read()
v, u = re.search(r"v \(([^)]+)\): ([\d.]+); u \(([^)]+)\): ([\d.]+)", t).group(2, 4)
pts = {Fr(a): Fr(b) for a, b in re.findall(r"t = +(-?[\d.]+): the cube's ceiling [\d.]+, the beams' excess [\d.e+-]+, together ([\d.]+)", t)}
pts[Fr(0)] = Fr(u); pts[Fr(-1)] = Fr(v)
print("points of the look (t: worth): %s" % ", ".join("%s: %.6f" % (float(k), float(pts[k])) for k in sorted(pts)))
ts = sorted(pts); conv = all((pts[ts[i + 1]] - pts[ts[i]]) / (ts[i + 1] - ts[i]) >= (pts[ts[i]] - pts[ts[i - 1]]) / (ts[i] - ts[i - 1]) for i in range(1, len(ts) - 1))
sl_ = [(pts[ts[i + 1]] - pts[ts[i]]) / (ts[i + 1] - ts[i]) for i in range(len(ts) - 1)]; worst = min(sl_[i + 1] - sl_[i] for i in range(len(sl_) - 1))
print("the slopes between neighbouring points: %s" % " ".join("%.6f" % float(x) for x in sl_))
print("they never fall but by the rounding of the six places printed: the largest fall %.1e (a figure rounded in its sixth place moves a slope over half a step by up to 2.0e-06): %s" % (float(-worst), -worst <= Fr(2, 10 ** 6) + Fr(1, 10 ** 9)))
best = None
for a in [k for k in ts if k < 0]:
    sl = (pts[Fr(0)] - pts[a]) / (0 - a)
    b, c = [k for k in ts if k > 0][:2]; sr = (pts[c] - pts[b]) / (c - b)
    # the least of max(f(0) + sl * t, f(b) - sr * (b - t)) over 0 <= t <= b
    tx = (pts[b] - sr * b - pts[Fr(0)]) / (sl - sr); tx = min(max(tx, Fr(0)), b); low = max(pts[Fr(0)] + sl * tx, pts[b] - sr * (b - tx))
    print("   with the point at t = %s on the left: slope there %.6f a step; on the right the slope from t = %s to %s: %.3f; the worth beyond the wall is at least %.6f (at t = %.4f): a gain of at most %.6f" % (float(a), float(sl), float(b), float(c), float(sr), float(low), float(tx), float(pts[Fr(0)] - low)))
    best = low if best is None else max(best, low)
print("so the best point on the line beyond the wall is worth at least %.6f: a search along the line could have gained at most %.6f" % (float(best), float(pts[Fr(0)] - best)))
b12 = open(sys.argv[2]).read(); g = re.search(r"before the step ([\d.]+): a gain of ([\d.]+)\)", b12); print("the next step in a box (step 12) gained %s; the bound is %.3f of it" % (g.group(2), float(pts[Fr(0)] - best) / float(g.group(2))))
