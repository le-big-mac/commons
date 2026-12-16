# Reader, sixteenth look: rdr16_line.py's test of the slopes allows for the print-out's six places.
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rdr16_line.py"); s = open(p, encoding="utf-8").read()
a = 'print("the slopes between neighbouring points never fall (as convexity asks): %s" % conv)'
b = ('sl_ = [(pts[ts[i + 1]] - pts[ts[i]]) / (ts[i + 1] - ts[i]) for i in range(len(ts) - 1)]; worst = min(sl_[i + 1] - sl_[i] for i in range(len(sl_) - 1))\n'
     'print("the slopes between neighbouring points: %s" % " ".join("%.6f" % float(x) for x in sl_))\n'
     'print("they never fall but by the rounding of the six places printed: the largest fall %.1e (a figure rounded in its sixth place moves a slope over half a step by up to 2.0e-06): %s" % (float(-worst), -worst <= Fr(2, 10 ** 6) + Fr(1, 10 ** 9)))')
assert s.count(a) == 1; open(p, "w", encoding="utf-8").write(s.replace(a, b)); print("mended")
