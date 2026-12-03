# rkcheck.py -- referee's check of Lemma A5 (rank of a set of places for two primes).
# Written from the definitions: Phi_g by exact division, X^y mod Phi_g as an integer vector,
# rank over Q by exact (fraction-free, integer) elimination.  Nothing of the author's is imported.
import sys, random, itertools
from math import gcd

def polydiv_exact(num, den):
    num = num[:]
    out = [0] * (len(num) - len(den) + 1)
    for i in range(len(out) - 1, -1, -1):
        c = num[i + len(den) - 1]
        assert c % den[-1] == 0
        c //= den[-1]
        out[i] = c
        for j, dj in enumerate(den):
            num[i + j] -= c * dj
    assert all(x == 0 for x in num)
    return out

def polymul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out

def xn1(n):
    return [-1] + [0] * (n - 1) + [1]

def phi_pq(p, q):
    # Phi_pq = (X^pq - 1)(X - 1) / ((X^p - 1)(X^q - 1))
    return polydiv_exact(polymul(xn1(p * q), xn1(1)), polymul(xn1(p), xn1(q)))

def powers_mod(phi, g):
    deg = len(phi) - 1
    assert phi[-1] == 1
    vecs = []
    cur = [1] + [0] * (deg - 1)
    for y in range(g):
        vecs.append(tuple(cur))
        top = cur[-1]
        cur = [0] + cur[:-1]
        if top:
            for j in range(deg):
                cur[j] -= top * phi[j]
    # X^g must be 1 again
    assert cur == [1] + [0] * (deg - 1)
    return vecs

def rank_exact(rows):
    """rank over Q of integer vectors, exact fraction-free elimination"""
    piv = {}   # pivot column -> row
    rk = 0
    for r in rows:
        r = list(r)
        while True:
            j = next((i for i, x in enumerate(r) if x), None)
            if j is None:
                break
            if j in piv:
                pr = piv[j]
                a, b = r[j], pr[j]
                r = [b * x - a * y for x, y in zip(r, pr)]
                gg = 0
                for x in r:
                    gg = gcd(gg, x)
                if gg > 1:
                    r = [x // gg for x in r]
            else:
                piv[j] = r
                rk += 1
                break
    return rk

def components(p, q, O):
    """number of connected components of the graph on p rows + q columns with an edge i--x for every
    place (i, x) NOT in O (isolated vertices count). O is a set of residues y mod pq."""
    par = list(range(p + q))
    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        return a
    for y in range(p * q):
        if y not in O:
            a, b = find(y % p), find(p + y % q)
            if a != b:
                par[a] = b
    return len({find(a) for a in range(p + q)})

def cmax(p, q, e):
    if e == 0:
        return p + q
    return max(1 + (p - a) + (q - b) for a in range(1, p + 1) for b in range(1, q + 1) if a * b >= e)

def rho1(p, q, N):
    return N - (cmax(p, q, p * q - N) - 1)

def run(p, q, seed, nrand, exh_small, exh_all=False):
    g = p * q
    vecs = powers_mod(phi_pq(p, q), g)
    assert len(vecs[0]) == (p - 1) * (q - 1)
    rnd = random.Random(seed)
    stats = dict(sets=0, formula_fail=0, rho1_fail=0, iii_sets=0, iii_fail=0)
    minrk = {}
    def check(O):
        O = frozenset(O)
        N = len(O)
        rk = rank_exact([vecs[y] for y in sorted(O)])
        c = components(p, q, O)
        stats['sets'] += 1
        if rk != N - (c - 1):
            stats['formula_fail'] += 1
            print('FORMULA FAILS', p, q, sorted(O), rk, c)
        if rk < rho1(p, q, N):
            stats['rho1_fail'] += 1
            print('RHO1 FAILS', p, q, sorted(O), rk, rho1(p, q, N))
        if N <= min(p, q) - 1:
            stats['iii_sets'] += 1
            if rk != N:
                stats['iii_fail'] += 1
                print('(iii) FAILS', p, q, sorted(O))
        if N not in minrk or rk < minrk[N]:
            minrk[N] = rk
    if exh_all:
        for mask in range(1, 1 << g):
            check([y for y in range(g) if mask >> y & 1])
    else:
        for size in range(1, exh_small + 1):
            for O in itertools.combinations(range(g), size):
                check(O)
            # complements of the small sets (nearly full sets)
            for Z in itertools.combinations(range(g), size):
                check(set(range(g)) - set(Z))
        check(range(g))
        # random sets of every size
        for _ in range(nrand):
            N = rnd.randint(1, g)
            check(rnd.sample(range(g), N))
        # sets of size <= min(p,q)-1 for (iii), random and inside few rows / columns
        s = min(p, q) - 1
        for _ in range(nrand):
            N = rnd.randint(1, s)
            if rnd.random() < 0.5:
                check(rnd.sample(range(g), N))
            else:
                rows = rnd.sample(range(p), rnd.randint(1, 2))
                cols = rnd.sample(range(q), rnd.randint(1, min(q, 4)))
                cand = [y for y in range(g) if y % p in rows or y % q in cols]
                check(rnd.sample(cand, min(N, len(cand))))
        # structured sets: empty places inside a union of blocks (rows A_i x columns B_i), so that the
        # graph has several components
        for _ in range(nrand):
            t = rnd.randint(1, 4)
            rperm = list(range(p)); rnd.shuffle(rperm)
            cperm = list(range(q)); rnd.shuffle(cperm)
            # cut points
            ra = sorted(rnd.sample(range(0, p + 1), min(t, p)))
            ca = sorted(rnd.sample(range(0, q + 1), min(t, q)))
            blocks = []
            pr = 0; pc = 0
            for a, b in zip(ra, ca):
                blocks.append((rperm[pr:a], cperm[pc:b]))
                pr, pc = a, b
            dens = rnd.choice([1.0, 1.0, 0.9, 0.7, 0.5])
            Z = set()
            for A, Bc in blocks:
                for i in A:
                    for x in Bc:
                        if rnd.random() < dens:
                            Z.add(next(y for y in range(g) if y % p == i and y % q == x))
            O = set(range(g)) - Z
            if O:
                check(O)
    att = [N for N in sorted(minrk) if minrk[N] == rho1(p, q, N)]
    notatt = [(N, minrk[N], rho1(p, q, N)) for N in sorted(minrk) if minrk[N] != rho1(p, q, N)]
    print('grid %dx%d seed %d: sets %d, formula failures %d, rho1 failures %d, (iii) sets %d, (iii) failures %d'
          % (p, q, seed, stats['sets'], stats['formula_fail'], stats['rho1_fail'], stats['iii_sets'], stats['iii_fail']))
    print('   sizes N seen: %d of %d; rho1(N) met by some set seen at %d sizes; not met at: %s'
          % (len(minrk), g, len(att), notatt if len(notatt) <= 40 else str(notatt[:40]) + ' ...'))
    assert stats['formula_fail'] == 0 and stats['rho1_fail'] == 0 and stats['iii_fail'] == 0
    return stats

if __name__ == '__main__':
    which = sys.argv[1]
    if which == '15':
        run(3, 5, 1, 0, 0, exh_all=True)
    elif which == '35':
        run(5, 7, 2, 6000, 3)
    elif which == '35iv':
        # all sets of 4 places on the 5x7 grid: (iii) exhaustively
        p, q = 5, 7
        vecs = powers_mod(phi_pq(p, q), p * q)
        n = bad = 0
        for O in itertools.combinations(range(35), 4):
            n += 1
            if rank_exact([vecs[y] for y in O]) != 4:
                bad += 1
        print('5x7: all sets of 4 places: %d, dependent: %d' % (n, bad))
        assert bad == 0
    elif which == '55':
        run(5, 11, 3, 3000, 2)
    elif which == '77':
        run(7, 11, 4, 2500, 2)
    print('ASSERTED: no failure')
