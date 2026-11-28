# lb_all.py -- Theorem U6 for every set P with {3,5,7} <= P <= {3,...,23}: rigidity at every prime, the pairs left by U4,
# and for every nonempty graph on those pairs  W_ind(G) - LB(G) < family  (Proposition U5).  Exact fractions.
import itertools, time
from fractions import Fraction
from ushare import K_other, family_types
from lb import f, W_all, exp_loss, bound
t0 = time.time(); allok = True; tot_graphs = 0
for extra in itertools.chain.from_iterable(itertools.combinations([11, 13, 17, 19, 23], k) for k in range(6)):
    primes = [3, 5, 7] + list(extra)
    fam = K_other(primes, family_types(primes)); Wa = W_all(primes); loss = Wa - fam
    a = Fraction(1)
    for p in primes[1:]: a *= 1 + f(p)
    SQ = Fraction(1, 2) + a - 1 - sum(f(p) * f(q) for p, q in itertools.combinations(primes[1:], 2)) / 2
    rigid = SQ - fam < f(primes[-1]) / 4
    und = [(p, q) for p, q in itertools.combinations(primes, 2) if f(p) * f(q) * W_all([r for r in primes if r not in (p, q)]) <= loss]
    worst = None; nfail = 0
    for mask in range(1, 1 << len(und)):
        edges = {und[i] for i in range(len(und)) if mask >> i & 1}
        best = None
        for order in (0, 1):
            Wind, LB = bound(primes, edges, order)
            m = fam - (Wind - LB)
            if best is None or m > best: best = m
            if m > 0: break
        if best <= 0: nfail += 1
        if worst is None or best < worst[0]: worst = (best, sorted(edges))
    ng = (1 << len(und)) - 1; tot_graphs += ng
    ok = rigid and nfail == 0 and SQ >= fam and fam >= Fraction(337, 512)
    allok &= ok
    print("%-28s K_fam = %.13f  SQ - K_fam = %.4e < f_max/4 = %.4e: %s | pairs left by U4: %d, graphs: %d, not excluded by U5: %d, smallest margin %s | %s"
          % (primes, float(fam), float(SQ - fam), float(f(primes[-1]) / 4), rigid, len(und), ng, nfail,
             ("%.4e at %s" % (float(worst[0]), worst[1])) if worst else "-", "OK" if ok else "NOT PROVED"), flush=True)
print("sets:", 32, "; graphs checked in all:", tot_graphs, "; every set OK:", allok, "; seconds %.1f" % (time.time() - t0))
