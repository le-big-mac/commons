# The referee's Statement R on the other forms of N'(X): (a) two full groups (1,1,1,1,1) at level 2 of 5 (least divisor 25);
# (b) the signings of sum +-2 bad at 35 (six elements at (0 mod 5, 1..6 mod 7), four at (1..4 mod 5, 0 mod 7)).
# Y of 3-split (4,2,2) below X, residues 0/1 (or 0/5 modulo 25) at random.  usage: t_minus2.py SEED SECONDS
import sys, time, random
import numpy as np
from rf_lib import *
import t_cases as T
import importlib.util
spec = importlib.util.spec_from_file_location("tm", "t_minus.py")
src = open("t_minus.py").read().split("named = {")[0]
ns = {}; exec(src, ns); pim = ns['pim']
seed = int(sys.argv[1]); secs = float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
cnt = {}; fails = 0; best = {}; bestpart = {}; best12 = {}
while time.time() - t0 < secs:
    form = rng.choice(('two25', 'asym'))
    k = rng.choice((2, 3))
    if form == 'two25':
        q = rng.choice((25, 25, 175)); a, a2 = rng.sample(range(5), 2)
        r25 = [a + 5 * t for t in range(5)] + [a2 + 5 * t for t in range(5)]
        rest = q // 25; rq = [crt([(r, 25), (0, rest)]) if rest > 1 else r for r in r25]
    else:
        q = rng.choice((35, 35, 385)); rest = q // 35
        r35 = [crt([(0, 5), (j, 7)]) for j in range(1, 7)] + [crt([(j, 5), (0, 7)]) for j in range(1, 5)]
        rq = [crt([(r, 35), (0, rest)]) if rest > 1 else r for r in r35]
    rng.shuffle(rq)
    spx = rng.choice([(6, 2, 2)] * 4 + [(4, 4, 2), (8, 2)])
    jx = rng.randrange(2, k + 1) if k >= 2 else 1
    t3 = T.gen_first(spx, jx, k, rng, rng.choice((0.3, 0.7))) if rng.random() < 0.85 else [0] * 10
    X = [crt([(u, 3**k), (r, q)]) for u, r in zip(t3, rq)]
    ps = sorted(factorize(q).items())
    Y = []
    for u in T.gen_first((4, 2, 2), 1, k, rng, 0.95):
        res = []
        for p, e in ps:
            pe = p**e
            res.append((rng.choice((0, 0, 1) if e == 1 else (0, 0, 5, 1)), pe))
        Y.append(crt([(u, 3**k)] + res))
    n = 3**k * q
    ix, iy, p, pm, part, t12 = pim(n, X, Y)
    npx = int(ix['Np'].sum())
    key = (form, npx); cnt[key] = cnt.get(key, 0) + 1
    if npx == 0: continue
    if pm > 2952 or part > 6 or pm > p or (iy['split'] == (4, 2, 2) and (t12 > 12 or pm > 2928 + 12 * npx)):
        fails += 1; print("FAIL", form, n, X, Y, p, pm, part, t12, flush=True)
    best[form] = max(best.get(form, 0), pm); bestpart[form] = max(bestpart.get(form, 0), part); best12[form] = max(best12.get(form, 0), t12)
print("seed %d: pairs by (form, |N'(X)|): %s in %d s; failures %d; largest |Pi^-| met %s; most partners of sum 0 %s; most partners in all %s" % (
    seed, sorted(cnt.items()), time.time() - t0, fails, best, bestpart, best12))
