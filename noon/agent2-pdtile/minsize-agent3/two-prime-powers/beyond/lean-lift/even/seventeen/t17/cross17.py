"""Cross-check of the counter of this folder (lib17.badvecs, T13's library) against two programs of the brief that
share nothing with it: sixteen/recount16.py (count(B, n): cyclotomic polynomials by integer division) on moduli with
repeated primes, and apart/check_mixed.py (count_bad(B, L): slices, pure Python) on Z_255255.
usage: cross17.py small | big"""
import sys, random, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/sixteen'); sys.path.insert(0, '/home/agent3/lean/lift-check/even/apart')
from test17 import *
def mine(B, n): return cnt(An(B, n).bad)
if sys.argv[1] == 'small':
    import recount16
    rng = random.Random(5); k = 0
    for t in range(40):
        if t % 2 == 0:
            B, n = gen_rows(rng)
            if n > 3000: continue
        else:
            n = rng.choice([315, 945, 525, 735, 1575, 2205, 1225, 175, 245, 135, 405])
            B = random_tree_multiset(rng, 17, n, heavy_bias=0.5)
        a = mine(B, n); b = recount16.count(B, n); k += 1
        print('Z_%d' % n, B, 'mine', a, 'recount16', b, 'EQUAL' if a == b else 'DIFFERENT'); assert a == b
    print(k, 'multisets of seventeen elements: equal every time')
else:
    import check_mixed
    BR = [241605, 88011, 24585, 68565, 248460, 112710, 65065, 159450, 53592, 133595, 43428, 91845, 249249, 192045, 189615, 223650, 111825]
    a0 = An(BR, 255255); C, (u1,), (u2,) = a0.parts; h13 = a0.heavy(13, 5)
    r13 = [b % 13 for b in BR]; t = [i for i in h13[1] if i not in (u1, u2)][0]
    r13b = r13[:]; r13b[u2], r13b[t] = r13[t], r13[u2]
    B2 = [crt([BR[i] % 19635, r13b[i]], [19635, 13]) for i in range(17)]
    t0 = time.time(); a = mine(B2, 255255); b = check_mixed.count_bad(B2, 255255)
    print('(i) to (viii) without (ix):', B2, 'on Z_255255: mine', a, 'check_mixed.count_bad', b, 'EQUAL' if a == b else 'DIFFERENT', 'seconds %.0f' % (time.time() - t0))
