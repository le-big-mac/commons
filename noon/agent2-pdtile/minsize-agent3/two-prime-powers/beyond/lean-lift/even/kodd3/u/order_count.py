# order_count.py -- which order of the maximal unshared sets lb.py / lb_all.py actually used (written after the referee's report).
# Order 0: by decreasing size, ties by the increasing list of the primes of the set (lexicographic); order 1: by increasing size,
# the same tie-breaking; lb.py and lb_all.py try order 0 first and order 1 only if order 0 does not give a positive margin.
# usage: order_count.py primes [part nparts]   |   order_count.py all32
import sys, itertools, time
from fractions import Fraction
from ushare import K_other, family_types
from lb import f, W_all, bound
def run(primes, part=0, nparts=1):
    fam = K_other(primes, family_types(primes)); Wa = W_all(primes); loss = Wa - fam
    und = [(p, q) for p, q in itertools.combinations(primes, 2) if f(p) * f(q) * W_all([r for r in primes if r not in (p, q)]) <= loss]
    n = 0; first_ok = 0; second_needed = 0; neither = 0
    for mask in range(1, 1 << len(und)):
        if mask % nparts != part: continue
        edges = {und[i] for i in range(len(und)) if mask >> i & 1}
        n += 1
        Wind, LB = bound(primes, edges, 0)
        if fam - (Wind - LB) > 0: first_ok += 1; continue
        Wind, LB = bound(primes, edges, 1)
        if fam - (Wind - LB) > 0: second_needed += 1
        else: neither += 1
    return len(und), n, first_ok, second_needed, neither
t0 = time.time()
if sys.argv[1] == "all32":
    tot = [0, 0, 0, 0]
    for extra in itertools.chain.from_iterable(itertools.combinations([11, 13, 17, 19, 23], k) for k in range(6)):
        r = run([3, 5, 7] + list(extra))
        for i in range(4): tot[i] += r[i + 1]
    print("the 32 sets: graphs %d ; excluded with order 0: %d ; order 1 needed: %d ; excluded by neither: %d ; seconds %.1f" % (tot[0], tot[1], tot[2], tot[3], time.time() - t0))
else:
    primes = [int(x) for x in sys.argv[1].split(",")]
    part, nparts = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 1)
    r = run(primes, part, nparts)
    print("primes %s part %d of %d: pairs left by U4: %d ; graphs %d ; excluded with order 0: %d ; order 1 needed: %d ; excluded by neither: %d ; seconds %.1f" % (primes, part, nparts, r[0], r[1], r[2], r[3], r[4], time.time() - t0))
