"""T14, after the reports (the first referee's change 4).  The best multiset of each modulus in srch2-nprime.out (hash counts
of the annealing for N prime), recounted exactly: N prime by t14lib.analyse."""
import re
from t14lib import analyse
for l in open('/home/agent3/lean/lift-check/even/fifteen/t14/srch2-nprime.out'):
    mm = re.match(r'\s+Z_(\d+): (\d+)\s+\[(.*)\]', l)
    if mm:
        n, h, B = int(mm.group(1)), int(mm.group(2)), [int(x) for x in mm.group(3).split(',')]
        a = analyse(B, n); print("Z_%d %s: N' by hash %d, exact %d: %s" % (n, B, h, a['Np'], 'EQUAL' if h == a['Np'] else 'DIFFERENT'))
