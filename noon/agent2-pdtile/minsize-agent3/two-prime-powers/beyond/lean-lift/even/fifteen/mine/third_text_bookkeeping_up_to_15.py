# The run of section 31 (twelve/mine/third_text_bookkeeping_up_to_13.py) once more, with the two values of section 32
# put in too (fourteen: 2023/8192, fifteen: 2327/16384), and each result beside the lowest ceiling that the picture's
# program found in the records (ceilings.json of the picture's fourth version; give its path as the argument).  The loop is mine; psi, c, E3 are the third
# text's (its bounds.py).  For 16 to 21 elements.
import sys, json, re
sys.path.insert(0, '/home/agent3/lean/lift-check/even/quarter/three')
from fractions import Fraction as F
import bounds
from bounds import c, E3, BB
EXACT = {3: F(1, 4), 4: F(3, 8), 5: F(1, 4), 6: F(11, 32), 7: F(7, 32), 8: F(39, 128), 9: F(3, 16), 10: F(73, 256), 11: F(43, 256),
         12: F(539, 2048), 13: F(315, 2048), 14: F(2023, 8192), 15: F(2327, 16384)}
M = 21
bounds.build3(M)
BB.clear(); BB.update({1: F(0), 2: F(1, 2)}); bounds.PSIARG.clear()
out = {}
for m in range(3, M + 1):
    if m in EXACT: BB[m] = EXACT[m]; continue
    primes = bounds.primes_from5(m)
    tot = c(m) + E3[m] + sum(((m - 1) // (q - 1)) * bounds.psi(q, m) for q in primes)   # Theorem 6's count of levels
    BB[m] = tot; out[m] = tot
ceil = json.load(open(sys.argv[1]))
lower = 0
for m, v in out.items():
    val, frac, src = ceil[str(m)][:3]
    best = F(frac) if re.fullmatch(r'\d+/\d+', str(frac)) else None
    shown = ('%s = %.6f' % (best, float(best))) if best is not None else ('%.6f' % val)
    print("%d: the accounting with the exact values up to 15 gives %s = %.6f; the picture's ceiling: %s (%s)" % (m, v, float(v), shown, src))
    if float(v) < val: lower += 1
print("sizes from 16 to 21 where the accounting is below the picture's ceiling:", lower)
