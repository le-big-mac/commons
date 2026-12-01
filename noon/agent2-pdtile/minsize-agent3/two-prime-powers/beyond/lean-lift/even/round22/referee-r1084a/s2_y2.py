# Statement Y, the other structures with N_5 not empty (T12's Lemma N12: 6, 4, 4 signings): W_Y <= 1260 asserted; twelve elements on Z_25 and Z_175
import sys, time, random
import numpy as np
from rf_lib import *
from s2_tests import nsign
rnd = random.Random(int(sys.argv[1])); secs = float(sys.argv[2]); t0 = time.time()
res = {}; fails = 0
while time.time() - t0 < secs:
    q = rnd.choice((25, 25, 175)); kind = rnd.choice(('S1', 'S2', 'S3'))
    g = rnd.sample(range(5), 3); perm = rnd.sample(range(5), 5); perm2 = rnd.sample(range(5), 5)
    if kind == 'S1': r25 = [g[0] + 5 * perm[t] for t in (0, 0, 0, 1, 2, 3, 4)] + [g[1] + 5 * t for t in range(5)]
    elif kind == 'S2': r25 = [g[0] + 5 * t for t in (0, 0, 1, 1, 2, 2, 3, 3, 4, 4)] + [g[1] + 5 * perm[0]] * 2
    else: r25 = [g[0] + 5 * t for t in range(5)] + [g[1] + 5 * t for t in range(5)] + [g[2] + 5 * perm[0]] * 2
    rnd.shuffle(r25)
    B = [crt([(r, 25), (rnd.choice((0, 0, 0, rnd.randrange(7))), 7)]) if q == 175 else r for r in r25]
    S = signs(12); s = S.sum(axis=1); N = np.zeros(4096, bool)
    for e in divisors(q): N |= bad_mask(B, e)
    Np = N & (s != 0); tau = -S[:, 8:].sum(axis=1)
    W = sum(nsign(10, int(t)) for t in tau[Np]); nn = int(Np.sum())
    ten = bool(np.all(np.abs(s[Np]) == 10)) if nn else True
    st = res.setdefault(kind, dict(multisets=0, sizes=set(), maxW=0)); st['multisets'] += 1; st['sizes'].add(nn); st['maxW'] = max(st['maxW'], W)
    if nn > 6 or W > 1260 or not ten:
        fails += 1; print("FAIL", kind, q, B, nn, W, ten, flush=True)
for k in sorted(res): print(k, {a: (sorted(b) if isinstance(b, set) else b) for a, b in res[k].items()})
print("failures:", fails, "; S1 = the groups (3,1,1,1,1) and (1,1,1,1,1); S2 = a group (2,2,2,2,2) and one subclass of two of another group; S3 = two groups (1,1,1,1,1) and one subclass of two of a third")
