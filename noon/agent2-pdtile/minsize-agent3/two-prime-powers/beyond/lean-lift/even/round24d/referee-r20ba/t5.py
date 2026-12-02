"""family test: Statements 1, 3, 4, 5 (for A, A'), 6 asserted on built multisets.  usage: t2.py SEED SECONDS CONFIG"""
import sys, time
import numpy as np
import refcount as rc, refframe as rf, build, extra
softfails = []

seed, secs, conf = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
rng = np.random.default_rng(seed)
t0 = time.time()
cf = {
    # name: (k3, j0, a5, i5, b7, mode11 choices, mode7 choices, mode25 choices)
    'small': dict(k3=1, j0=1, a5=1, i5=1, b7=1, m11=[None], m7=['rand', 'rec', 'rec2', 'recsplit', 'rec62', 'li'], m25=['rand']),
    'e11': dict(k3=1, j0=1, a5=1, i5=1, b7=1, m11=['rec', 'rec', 'rand'], m7=['rec', 'rec', 'rec2', 'recsplit', 'rand'], m25=['rand']),
    'j2': dict(k3=2, j0=2, a5=1, i5=1, b7=1, m11=[None], m7=['rand', 'rec', 'rec2', 'recsplit', 'li'], m25=['rand']),
    'k2': dict(k3=2, j0=1, a5=1, i5=1, b7=1, m11=[None], m7=['rand', 'rec', 'rec2', 'recsplit', 'li'], m25=['rand']),
    'i2': dict(k3=1, j0=1, a5=2, i5=2, b7=1, m11=[None], m7=['rand', 'rec', 'rec2', 'recsplit', 'li'], m25=['rand']),
    'a2': dict(k3=1, j0=1, a5=2, i5=1, b7=1, m11=[None], m7=['rand', 'rec', 'recsplit', 'li'], m25=['rand', 'host', 'same']),
    'b2': dict(k3=1, j0=1, a5=1, i5=1, b7=2, m11=[None], m7=['rand', 'rec', 'rec2', 'recsplit'], m25=['rand']),
}[conf]
places = ['alpha', 'beta', "beta'", 'gamma', 'delta1', 'delta2', 'delta2']
count = 0
best = {}
while time.time() - t0 < secs:
    pl = places[count % len(places)]
    m7 = cf['m7'][int(rng.integers(len(cf['m7'])))]
    m11 = cf['m11'][int(rng.integers(len(cf['m11'])))]
    m25 = cf['m25'][int(rng.integers(len(cf['m25'])))]
    eq = bool(rng.integers(5) > 0)
    pc = bool(rng.integers(2))
    C, P, Pp, n = build.make(rng, pl, k3=cf['k3'], j0=cf['j0'], a5=cf['a5'], i5=cf['i5'], mode7=m7, b7=cf['b7'], mode11=m11, mode25=m25, eqpair=eq, pairsC=pc)
    r = rf.analyse(C, P, Pp, n, lev5=cf['i5'])
    assert r['placement'] == pl, (r['placement'], pl)
    assert r['j0'] == cf['j0']
    count += 1
    fl = extra.soft(r, cf['i5'])
    if fl: softfails.append((count, fl)); print('SOFT FAIL', fl, flush=True)
    print('n=%d m7=%s m11=%s m25=%s eq=%s | %s | B=%s' % (n, m7, m11, m25, eq, rf.line(r), C + P + Pp), flush=True)
    b = best.setdefault(pl, dict(n=0, S=0, tw=0, S5=0, S1=0, NmA=0, out=0))
    b['n'] += 1; b['S'] = max(b['S'], r['S']); b['tw'] = max(b['tw'], r['twiceA'], r['twiceAp']); b['S5'] = max(b['S5'], r['S5'])
    b['S1'] = max(b['S1'], r.get('S1A', 0), r.get('S1Ap', 0)); b['NmA'] = max(b['NmA'], r.get('NminusAA', 0), r.get('NminusAAp', 0)); b['out'] = max(b['out'], r['out'])
for pl, b in best.items():
    print('SUMMARY %s: multisets %d, largest |S| %d, largest |S_1| %d, largest |S_5| %d, most values of eta twice %d, largest |N\'(A) minus A(A)| %d, largest Bad minus F_0 %d' % (
        pl, b['n'], b['S'], b['S1'], b['S5'], b['tw'], b['NmA'], b['out']))
print('soft checks x1, x2, x3 (not in the text): %d multisets with a failure %s' % (len(softfails), softfails[:5]))
print('ALL ASSERTIONS HELD on %d multisets (config %s, seed %d); %.0f s' % (count, conf, seed, time.time() - t0))
