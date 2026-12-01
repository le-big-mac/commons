# NUM-B: my counter (nb_rows_test.py's bad_at) on the brief's multiset reduced modulo 15015 and modulo 1155;
# the author's outputs say 947004 for the reduction modulo 15015 (srch-split.out).
import sys, time
import numpy as np
src = open('nb_rows_test.py').read()
src = src[:src.rindex('main()')]
g = {}
exec(src, g)
BRIEF = [60920860, 16166150, 61056996, 93525432, 72645573, 51765714, 95708250, 72722925, 16418535, 42687480, 19702155, 108263265,
         18639810, 67301325, 48939345, 76271580, 109783800, 21609000, 109108545, 6933990, 109793970, 81964155, 88174800]
for n in (105, 1155, 15015):
    t0 = time.time()
    B = [b % n for b in BRIEF]
    tot = np.zeros((2048, 2048), dtype=bool)
    least = {}
    for d in g['divisors'](n):
        bd = g['bad_at'](B, d)
        new = int((bd & ~tot).sum()) * 2
        if new:
            least[d] = new
        tot |= bd
    print('the brief\'s multiset reduced modulo', n, ':', 2 * int(tot.sum()), 'bad signings; by least divisor', least, '; seconds', round(time.time() - t0, 1), flush=True)
