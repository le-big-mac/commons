"""Second look: the clauses added to Statement 6 ASSERTED (not counted softly) on built multisets of the list:
(i+) eta, eta' one-to-one on S minus S_5, into A(A), A(A'), |S minus S_5| <= min(|A(A)|, |A(A')|) <= 514, and in
(beta'), (gamma), (delta1) no value twice and |S| <= 514; (alpha+), (beta+) S_1 = S_5 as sets for A and A';
(delta2+) |S| <= 1684, 1134, 1146.  Also Statement 7+ (a) for A and A'.  usage: t13.py SEED SECONDS"""
import sys, time
import numpy as np
import refcount as rc, refframe as rf, build, extra

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = np.random.default_rng(seed)
t0 = time.time()
CFG = [dict(k3=1, j0=1, a5=1, i5=1, b7=1, m11=['rec', 'rec', 'rand'], m7=['rec', 'rec', 'rec2', 'recsplit', 'rand'], m25=['rand']),
       dict(k3=1, j0=1, a5=2, i5=1, b7=1, m11=[None], m7=['rand', 'rec', 'recsplit', 'li'], m25=['rand', 'host', 'same']),
       dict(k3=1, j0=1, a5=2, i5=2, b7=1, m11=[None], m7=['rand', 'rec', 'rec2', 'recsplit', 'li'], m25=['rand']),
       dict(k3=2, j0=2, a5=1, i5=1, b7=1, m11=[None], m7=['rand', 'rec', 'rec2', 'recsplit', 'li'], m25=['rand'])]
places = ['alpha', 'beta', "beta'", 'gamma', 'delta1', 'delta2', 'delta2']
D2 = {(5, 5, 4, 4, 4): 1684, (6, 5, 4, 4, 3): 1134, (6, 6, 4, 3, 3): 1146}
cnt = 0
by = {}
while time.time() - t0 < secs:
    cf = CFG[cnt % 4]
    pl = places[(cnt // 4) % len(places)]
    pick = lambda L: L[int(rng.integers(len(L)))]
    C, P, Pp, n = build.make(rng, pl, k3=cf['k3'], j0=cf['j0'], a5=cf['a5'], i5=cf['i5'], mode7=pick(cf['m7']), b7=cf['b7'], mode11=pick(cf['m11']),
                             mode25=pick(cf['m25']), eqpair=bool(rng.integers(5) > 0), pairsC=bool(rng.integers(2)))
    r = rf.analyse(C, P, Pp, n, lev5=cf['i5'])
    fl = extra.soft(r, cf['i5'])
    assert not fl, (fl, C, P, Pp, n)
    if pl == 'delta2':
        assert r['S'] <= D2[r['uA']], ('delta2+ fails', r['S'], r['uA'])
    for name in ('A', 'Ap'):
        s = r['_']['sets'][name]
        g = np.zeros(1 << 22, bool)
        for e in s['bad']:
            if e > 1 and e % 5 and e % 7:
                g |= s['bad'][e]
        assert int((g & ~s['F0']).sum()) <= 2
    cnt += 1
    b = by.setdefault(pl, [0, 0]); b[0] += 1; b[1] = max(b[1], r['S'])
    print('n=%d | %s | B=%s' % (n, rf.line(r), C + P + Pp), flush=True)
print('by placement (multisets, largest |S|):', by)
print('ALL ASSERTIONS HELD on %d multisets of the list (the clauses (i+), (alpha+), (beta+), (delta2+) and Statement 7+ (a)); %.0f s' % (cnt, time.time() - t0))
