"""agent3, 29 November 2026.  The rows of oddbest-a.json recounted from the definition, without the rule of
design.py: (1) check_mixed.count_bad on the whole multiset (integer slices, every divisor of the modulus);
(2) eng2.values_w on the single elements (numeric filter, every candidate checked exactly), then eng.share_bad."""
import sys, json, time
from fractions import Fraction as Fr
from check_mixed import count_bad
rows = json.load(open(sys.argv[1])); which = [int(x) for x in sys.argv[2].split(',')]; mode = sys.argv[3]
for r in rows:
    m = r['m']
    if m not in which: continue
    L = int(r['modulus']); S = [int(x) for x in r['single_elements']]; B = [0] * r['zeros'] + S
    assert len(B) == m
    t0 = time.time()
    if mode == 'definition':
        c = count_bad(B, L)
    else:
        from eng2 import values_w
        from eng import share_bad
        mult = {}
        for b in S: mult[b] = mult.get(b, 0) + 1
        cnt, s = values_w(mult, L); c = share_bad(cnt, s, m) * 2 ** m; assert c.denominator == 1; c = int(c)
    print('m = %d on Z_%d: %s counts %d bad signings of 2^%d; the table has %s: %s (%.0f s)' % (m, L, mode, c, m, r['bad'], 'EQUAL' if str(c) == r['bad'] else 'DIFFERENT', time.time() - t0), flush=True)
