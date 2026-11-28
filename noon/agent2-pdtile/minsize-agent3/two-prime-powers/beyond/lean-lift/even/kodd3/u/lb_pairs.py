# lb_pairs.py -- U5 for one edge pq, primes up to 31: margin = f_p f_q W_all(P - {p,q}) - [Loss(P) - Loss(P-p) - Loss(P-q) + Loss(P-{p,q})]
import itertools, time
from fractions import Fraction
from lb import f, W_all, exp_loss
P = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]; t0 = time.time()
L = {}
def Loss(S):
    S = tuple(S)
    if S not in L: L[S] = exp_loss([S])
    return L[S]
print("primes", P, ": Loss = %.9e" % float(Loss(P)), " W_all - Loss = family = %.15f" % float(W_all(P) - Loss(P)))
worst = None; bad = 0
for p, q in itertools.combinations(P, 2):
    w = f(p) * f(q) * W_all([r for r in P if r not in (p, q)])
    d2 = Loss(P) - Loss([r for r in P if r != p]) - Loss([r for r in P if r != q]) + Loss([r for r in P if r not in (p, q)])
    m = w - d2; bad += (m <= 0)
    if worst is None or m / w < worst[0]: worst = (m / w, (p, q), w, d2)
    print("  pair (%d, %d): weight of the odd sets through it %.4e ; second difference of Loss %.4e ; margin/weight %.6f" % (p, q, float(w), float(d2), float(m / w)), flush=True)
print("pairs:", 45, "; margin <= 0:", bad, "; smallest margin/weight: %.6f at %s" % (float(worst[0]), worst[1]), "; seconds %.1f" % (time.time() - t0))
