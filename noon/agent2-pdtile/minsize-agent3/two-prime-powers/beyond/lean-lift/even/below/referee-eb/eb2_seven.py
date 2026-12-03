# referee eb, second look: seven elements on Z_21, exact counts (is b(7) = 28 met?); uses the functions of eb_small.py
import sys, time, re
from itertools import combinations_with_replacement
src = open('eb_small.py').read()
src = src[:src.index('t0 = time.time()')]
exec(src)
n, m = 21, 7
red = reductions(n)
t0 = time.time(); mx = -1; arg = None; cnt = 0; hits = 0
for rest in combinations_with_replacement(range(n), m - 1):
    mult = {0: 1}
    for a in rest:
        mult[a] = mult.get(a, 0) + 1
    cnt += 1
    bc = bad_count(n, mult, red)
    if bc > mx:
        mx, arg = bc, (0,) + rest
    if bc == 28:
        hits += 1
print('n = 21 m = 7: multisets with 0: %d; most bad signings %d; given b(7) = 28; at %s; multisets with exactly 28: %d; seconds %.0f' % (cnt, mx, arg, hits, time.time() - t0))
print('RESULT: eb2_seven done')
