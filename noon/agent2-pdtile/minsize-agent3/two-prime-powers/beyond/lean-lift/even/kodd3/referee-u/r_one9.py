# r_one.py -- exact K_other (formula of U2, by conditioning on the shared groups) for single patterns on larger prime sets
import sys, itertools
from fractions import Fraction as Fr
primes = [3, 5, 7, 11, 13, 17, 19, 23, 29]
n = len(primes)
def K_of(shared):
    TL = [(T, m) for T, m in sorted(shared.items()) if m > 0]
    edges = frozenset(e for T, m in TL for e in itertools.combinations(T, 2))
    used = [sum(m for T, m in TL if i in T) for i in range(n)]
    free = [primes[i] - 1 - used[i] for i in range(n)]
    touching = [[j for j, (T, m) in enumerate(TL) if i in T] for i in range(n)]
    tot = Fr(0)
    for st in itertools.product((1, -1, 0), repeat=len(TL)):
        pr = Fr(1)
        for (T, m), s in zip(TL, st): pr *= Fr(1, 2 ** m) if s else 1 - Fr(2, 2 ** m)
        if pr == 0: continue
        opts = []
        for i in range(n):
            q = Fr(1, 2 ** free[i]); ss = {st[j] for j in touching[i]}
            if not ss: opts.append([(1, q), (-1, q), (0, 1 - 2 * q)])
            elif len(ss) == 1 and 0 not in ss: opts.append([(ss.pop(), q), (0, 1 - q)])
            else: opts.append([(0, Fr(1))])
        for combo in itertools.product(*opts):
            w = pr
            for s, q in combo: w *= q
            if not w: continue
            flat = [i for i in range(n) if combo[i][0]]
            sums = set()
            for k in range(1, len(flat) + 1, 2):
                for S in itertools.combinations(flat, k):
                    if any((a, b) in edges for a, b in itertools.combinations(S, 2)): continue
                    sums.add(sum(combo[i][0] * primes[i] for i in S))
            tot += w * len(sums)
    return tot
fam = K_of({})
print("family", fam, fam == Fr(857880709594147424788992189740527, 1298074214633706907132624082305024))
for sh in ({(7, 8): 1}, {(6, 8): 1}, {(7, 8): 2}):
    k = K_of(sh)
    print([(tuple(primes[i] for i in T), m) for T, m in sh.items()], "family minus K_other = %.6e" % float(fam - k), "; in units of f_p f_q: %.4f" % float((fam - k) / (Fr(1, 2 ** (primes[list(sh)[0][0]] - 2)) * Fr(1, 2 ** (primes[list(sh)[0][1]] - 2)))))
