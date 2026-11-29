# Validation 2: planted small decorations; structural P(N+) against definitional P(N_d) (copy B's engine, all signings
# through the sums at the distinct residues), and Lemma J (i), (ii) on each.
import sys, random, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/kpairs/referee-p2/copyB')
from fractions import Fraction
import jeng, engB
from plant import planted_cell
rnd = random.Random(int(sys.argv[1])); tlim = float(sys.argv[2]); t0 = time.time()
stats = {}; worst = {}
while time.time() - t0 < tlim:
    p, a, q, b = rnd.choice([(5, 1, 7, 1), (7, 1, 5, 1), (5, 2, 7, 1), (5, 1, 7, 2), (7, 1, 5, 2), (7, 2, 5, 1)])
    d0 = p ** (a - 1) * q ** (b - 1)
    ncell = rnd.choice([1, 2, 2, 3]) if d0 > 1 else 1
    cells = {0: planted_cell(rnd, p, q, True, rich=0.02)}
    for c in rnd.sample(range(1, d0), ncell - 1) if d0 > 1 else []:
        cells[c] = planted_cell(rnd, p, q, False, rich=0.02)
    P, k, ac, ns, r = jeng.evaluate(cells, p, a, q, b)
    D, d = jeng.decoration(cells, p, a, q, b)
    states = 1
    for e in set(D): states *= D.count(e) + 1
    if states > 1_500_000 or r > 26: continue
    res = engB.analyse(D, d); Nd = res['N'][d]
    assert engB.NS(D, d, p, a) == ns
    # Lemma J (i): share of signings with v_(p^a) existing with the parity of r
    silent = res['Epar'][p ** a] == 0
    key = ('k=%d' % min(k, 3), 'NS' if ns else 'not NS', 'allconst' if ac else 'not allconst', 'N+>0' if P > 0 else 'N+=0',
           'N_d=N+' if Nd == P else ('N_d<N+' if Nd < P else 'N_d>N+ ENGINE ERROR'), 'silent' if silent else 'not silent')
    stats[key] = stats.get(key, 0) + 1
    if Nd > P: print("ENGINE ERROR", (p, a, q, b), D, P, Nd, flush=True)
    if (not ns) and not silent: print("LEMMA J (i) FAILS", (p, a, q, b), D, flush=True)
    if ns:
        w, w2 = jeng.bound(p, q, k, ac)
        if Nd > w or (w2 and Nd > w2): print("REFUTATION", (p, a, q, b), D, Nd, w, w2, flush=True)
        if P > w or (w2 and P > w2): print("PROOF EVENT ABOVE BOUND", (p, a, q, b), D, P, w, w2, flush=True)
        kk = ('k=%d' % min(k, 3), 'allconst' if ac else 'not allconst')
        rr = Nd / (w2 if w2 else w)
        if rr > worst.get(kk, (0,))[0]: worst[kk] = (rr, (p, a, q, b), D, Nd)
for key in sorted(stats): print(key, stats[key])
print("total", sum(stats.values()))
for kk in sorted(worst): print("largest ratio", kk, float(worst[kk][0]), worst[kk][1:])
