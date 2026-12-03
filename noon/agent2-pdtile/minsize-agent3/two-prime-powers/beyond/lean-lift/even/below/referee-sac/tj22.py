# the transfer at 20 and 22 elements: n_35 against 2^m*T_J where NSB(5,1) holds (fresh multisets)
import time, random
from fractions import Fraction as Fr
from mycount import *
T = Terms('mynum-10-200.json')
src = open('fam.py').read()
part = src[src.index('# relation generator'):src.index('B = float')]
rnd = random.Random(77)
exec(part)
def doubled35():
    m = rnd.choice([20, 22]); pl = relation_places(5, 7, m // 2)
    if pl is None: return None
    ms = {crt(i, x, 5, 7): 2 * a for (i, x), a in pl.items()}
    cur = sum(ms.values())
    while cur < m:
        b = rnd.choice(sorted(ms)) if rnd.random() < 0.6 else rnd.randrange(35)
        ms[b] = ms.get(b, 0) + 2; cur += 2
    return 35, ms
g5 = gen_ns(5, 7)
seen = set(); stat = {}; tot = 0; t0 = time.time()
while time.time() - t0 < 45:
    x = doubled35() if rnd.random() < 0.6 else g5()
    if x is None: continue
    n, ms = x
    for ms2 in (ms, perturb(perturb(ms, n), n) if rnd.random() < 0.3 else None):
        if ms2 is None: continue
        res = sorted(ms2); mu = [ms2[b] for b in res]; m = sum(mu)
        key = (tuple(res), tuple(mu)); st = 1
        for z in mu: st *= z + 1
        if key in seen or m not in (20, 22) or st > 2 ** 21: continue
        seen.add(key); tot += 1
        Np, out = counts(35, res, mu)
        assert Np <= T.np_star(m)
        nd = out[35][1]
        if nd == 0: continue
        info = structure(35, res, mu, 35)
        name, num, den = T.term(m, info)
        assert nd * den <= num
        if info['NSB'][5]:
            s = stat.setdefault(m, [0, Fr(0), None]); s[0] += 1
            r = Fr(nd * den, num)
            if r > s[1]: s[1] = r; s[2] = (res, mu, nd)
print('multisets of 20 and 22 elements on Z_35 counted:', tot)
for m in sorted(stat): print('m = %d: divisors 35 with a signing and NSB(5,1): %d ; largest n_35/(2^m T_J) = %.4f at' % (m, stat[m][0], float(stat[m][1])), stat[m][2])
