# hc.py -- the test counter of srch20.py (the same lines, cut out by sed), as a module
import numpy as np
import rc20 as rc
def is_prime(p):
    if p < 2: return False
    q = 2
    while q * q <= p:
        if p % q == 0: return False
        q += 1
    return True

def prime_factors(n):
    out = []; q = 2
    while q * q <= n:
        if n % q == 0:
            out.append(q)
            while n % q == 0: n //= q
        q += 1
    if n > 1: out.append(n)
    return out

class Hc:
    def __init__(self, n, rnd):
        self.n = n
        self.divs = [d for d in rc.divisors(n) if d > 1]
        self.ps = []; self.tabs = []
        k = (1 << 30) // n
        while len(self.ps) < 2:
            k += 1
            p = k * n + 1
            if p < (1 << 31) and is_prime(p):
                while True:
                    a = rnd.randrange(2, p - 1)
                    w = pow(a, (p - 1) // n, p)
                    if all(pow(w, n // q, p) != 1 for q in prime_factors(n)):
                        break
                tab = {}
                for d in self.divs:
                    wd = pow(w, n // d, p)
                    t = np.empty(d, dtype=np.int64); x = 1
                    for r in range(d):
                        t[r] = x; x = x * wd % p
                    tab[d] = t
                self.ps.append(p); self.tabs.append(tab)
        self.sg = rc.signs(10)
        self.F0 = rc.popc(20) == 10
        self.bad = np.zeros(1 << 20, dtype=bool)

    def count(self, B):
        """number of signings outside F_0 that pass the test at some d > 1"""
        bad = self.bad; bad[:] = False
        Ba = np.array(B, dtype=np.int64)
        p1, p2 = self.ps
        for d in self.divs:
            r = Ba % d
            v1 = self.tabs[0][d][r]; v2 = self.tabs[1][d][r]
            kl = ((self.sg @ v1[:10]) % p1 << 31) | ((self.sg @ v2[:10]) % p2)
            kr = ((-(self.sg @ v1[10:])) % p1 << 31) | ((-(self.sg @ v2[10:])) % p2)
            i_idx, j_idx = rc._pairs(kl, kr)
            if len(i_idx):
                bad[i_idx | (j_idx << 10)] = True
        return int(np.count_nonzero(bad & ~self.F0))

