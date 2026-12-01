# Proposition X's multiset, the brief's multiset and its three reductions, recounted with the second counter (cb_lib.Count).
import numpy as np, time
from cb_lib import Count, divisors, cnt
brief = [60920860, 16166150, 61056996, 93525432, 72645573, 51765714, 95708250, 72722925, 16418535, 42687480, 19702155,
         108263265, 18639810, 67301325, 48939345, 76271580, 109783800, 21609000, 109108545, 6933990, 109793970,
         81964155, 88174800]
propx = [6933990, 16166150, 16418535, 19702155, 21609000, 34575015, 42687480, 48939345, 51765714, 60920860, 61056996,
         67301325, 72645573, 72722925, 76271580, 88174800, 93525432, 95708250, 97899360, 108263265, 109108545,
         109783800, 109793970]
def run(name, B, n):
    t0 = time.time()
    assert len(B) == 23
    C = Count(B, n)
    tot = np.zeros(C.size, dtype=bool); least = {}
    for d in divisors(n):
        if d == 1:
            continue
        b = C.bad(d); k = cnt(b & ~tot)
        if k:
            least[d] = k
        tot |= b
        C._bad.pop(d, None)
    cl = {p: sorted([sum(1 for b in B if b % p == r) for r in range(p) if any(b % p == r for b in B)], reverse=True)[:3] for p in (3, 5, 7) if n % p == 0}
    print('%s on Z_%d: %d ; by least divisor %s ; largest classes modulo 3, 5, 7: %s ; %.1f s' % (name, n, cnt(tot), least, cl, time.time() - t0), flush=True)
N = 111546435
run('Proposition X', propx, N)
run('the brief', brief, N)
for p in (3, 5, 7):
    run('the brief without %d' % p, [b % (N // p) for b in brief], N // p)
