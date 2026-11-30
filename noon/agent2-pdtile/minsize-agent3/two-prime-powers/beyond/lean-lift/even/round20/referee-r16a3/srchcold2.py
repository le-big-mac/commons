# srchcold2.py -- srchcold.py with the largest count by the structure of 5 (made by mk_cold2.py)
# srchcold.py -- srch20.py with a low temperature (made by sed): the neighbourhood of the record, single elements moved
# srch20.py -- a search of the referee's in the row (16,2,2) of twenty elements: annealing over residues, single elements
# moved one at a time (pairs may break), a test count modulo two primes (meet in the middle; a signing is taken as bad
# at d if its sum vanishes at ONE root of order d in each of two prime fields: never fewer than the truth), and every
# count at or above the level 34434 is counted again exactly from the definition by rc20.py and printed at once.
# usage: srch20.py SEED SECONDS MODULUS START    (START: rec | tree | mix)
import sys, time, random, math
import numpy as np
import rc20 as rc
import famtest
import row20
LIM = {(4, 4, 4, 4, 4): 34434, (6, 4, 4, 4, 2): 34376, (6, 6, 4, 2, 2): 34376, (8, 4, 4, 2, 2): 34376, (8, 6, 2, 2, 2): 34376, (10, 4, 2, 2, 2): 34232, (12, 2, 2, 2, 2): 34170}
BYKIND = {}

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

def comps(n):
    out = []
    for q in prime_factors(n):
        m = 1
        while n % (m * q) == 0: m *= q
        out.append(m)
    return out

def main():
    seed, secs, n, start = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    rnd = random.Random(seed)
    hc = Hc(n, rnd)
    mods = comps(n)                       # prime powers; mods[0] is the power of 3
    assert mods[0] % 3 == 0
    REC = [36, 36, 60, 60, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598, 59, 59, 94, 94]
    t0 = time.time()
    # self-test of the test count against the exact count
    if n % 2835 == 0:
        Bq = [famtest.crt([b % 81, b % 5, b % 7] + [0] * (len(mods) - 3), [81, 5, 7] + [m for m in mods if m not in (81, 5, 7)]) if n != 2835 else b for b in REC]
        c = hc.count(Bq)
        print("self-test: the record placed on Z_%d: test count %d outside sum 0 (exact: %d)" % (n, c, rc.count_all(Bq, n)[0] - 184756), flush=True)
    def to_res(B): return [[b % m for m in mods] for b in B]
    def to_B(R): return [famtest.crt(r, mods) for r in R]
    def random_start():
        kind = start if start != 'mix' else rnd.choice(['rec', 'tree', 'tree'])
        if kind == 'rec':
            R = [[b % 81 % mods[0] if mods[0] <= 81 else b % 81, b % 5, b % 7] for b in REC]
            # the record's residues modulo 81, 5, 7; further components at random among few values
            R = [[b % 81, b % 5, b % 7] for b in REC]
            full = []
            for r in R:
                x = []
                for m in mods:
                    if m % 3 == 0: x.append(r[0] % m if m <= 81 else r[0])
                    elif m % 5 == 0: x.append(r[1])
                    elif m % 7 == 0: x.append(r[2])
                    else: x.append(0)
                full.append(x)
            # shake: a few random component changes
            for _ in range(rnd.randrange(0, 6)):
                move(full)
            return full
        while True:
            B, nn = famtest.build(rnd, 'tree')
            R = [[b % 81, b % 5, b % 7] for b in B]
            full = []
            for r in R:
                x = []
                for m in mods:
                    if m % 3 == 0: x.append(r[0] % m if m <= 81 else r[0])
                    elif m % 5 == 0: x.append(r[1] if m == 5 else r[1] + 5 * rnd.choice([0, 0, 0, 1, 2]))
                    elif m % 7 == 0: x.append(r[2])
                    else: x.append(rnd.choice([0, 0, 0, 1, 2, 3]))
                full.append(x)
            return full
    def move(R):
        """one move in place; returns an undo list"""
        t = rnd.randrange(20)
        ci = rnd.randrange(len(mods))
        m = mods[ci]
        old = [(t, list(R[t]))]
        u = rnd.random()
        twins = [s for s in range(20) if s != t and R[s] == R[t]]
        if u < 0.45:                       # copy the component of another element
            s = rnd.randrange(20)
            new = R[s][ci]
        elif u < 0.6:                      # copy another element of the same class modulo 3 entirely
            cand = [s for s in range(20) if s != t and R[s][0] % 3 == R[t][0] % 3]
            s = rnd.choice(cand)
            R[t] = list(R[s])
            return old
        else:
            new = rnd.randrange(m)
        if ci == 0:
            new = new - (new % 3) + R[t][0] % 3          # keep the class modulo 3
            new %= m
        R[t][ci] = new
        if twins and rnd.random() < 0.7:   # move the twin with it (pairs stay pairs)
            s = twins[0]
            old.append((s, list(R[s])))
            R[s][ci] = new
        return old
    best_all = 0
    nc = 0; starts = 0
    seen_best = {}
    while time.time() - t0 < secs:
        R = random_start(); starts += 1
        cur = hc.count(to_B(R)); nc += 1
        best = cur
        steps = 3000
        for it in range(steps):
            if time.time() - t0 > secs: break
            T = 40.0 * (1 - it / steps) ** 2 + 2.0
            old = move(R)
            # the first split must stay (16,2,2) at level 1: residues modulo 3 are kept by the moves
            c = hc.count(to_B(R)); nc += 1
            if c >= cur or rnd.random() < math.exp((c - cur) / T):
                cur = c
                if c > best: best = c
                Bc = to_B(R); fg5 = row20.one_full_group(Bc, n, 5)
                k5 = fg5[1] if fg5 is not None else 'not one full group'
                if k5 not in LIM and k5 != 'not one full group': k5 = 'one full group, another list'
                if c > BYKIND.get(k5, 0): BYKIND[k5] = c
                if c > LIM.get(k5, 34404):
                    ex = rc.count_all(Bc, n)[0] - 184756
                    print("ABOVE THE BOUND OF ITS STRUCTURE OF 5 (%s): test %d, EXACT %d on Z_%d: %s" % (k5, c, ex, n, sorted(Bc)), flush=True)
                if c >= 34434:
                    key = tuple(sorted(to_B(R)))
                    if key not in seen_best:
                        ex = rc.count_all(list(key), n)[0] - 184756
                        seen_best[key] = ex
                        pairs = sum(1 for s in range(20) if any(q != s and R[q] == R[s] for q in range(20)))
                        print("%s: test count %d, EXACT %d outside sum 0 (%d in all) on Z_%d: %s ; elements with a twin: %d ; %.0f s"
                              % ("ABOVE 34434 !!!" if ex > 34434 else "at 34434", c, ex, ex + 184756, n, list(key), pairs, time.time() - t0), flush=True)
            else:
                for (s, r) in old: R[s] = r
        best_all = max(best_all, best)
        print("start %d (%s): best test count %d ; best of all %d ; counts so far %d ; %.0f s" % (starts, start, best, best_all, nc, time.time() - t0), flush=True)
    ex_vals = sorted(set(seen_best.values()), reverse=True)
    print("largest test count of an accepted state by the structure of 5:", sorted(BYKIND.items(), key=lambda t: -t[1]))
    print("END seed %d Z_%d start %s: %d starts, %d test counts, %.0f seconds; largest test count %d; multisets recounted exactly: %d, their exact values: %s"
          % (seed, n, start, starts, nc, time.time() - t0, best_all, len(seen_best), ex_vals[:5]))

main()
