# ndcount.py -- referee's counts for point 5: every signing, every divisor.
# n_d(B) at the divisors with two primes, against Lemma A6 with the true ranks (three choices of the
# independent sets), against c_h * 2^(m-(rho-1)), and -- AFTER all counts are made and stored --
# against 2^m*T_C and 2^m*T_J from the author's salib.py (imported only at the end).
# Counting is from the definition: X^b modulo Phi_d (Phi_d by exact division), signed sums of the
# integer vectors over all signings (first sign fixed +, counts doubled).
import sys, random, itertools, json
from fractions import Fraction as F
from math import comb, gcd
import numpy as np
from rkcheck import polydiv_exact, polymul, xn1, rank_exact, components

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

_PHI = {}
def cyclo(d):
    if d not in _PHI:
        num = xn1(d)
        for e in divisors(d):
            if e < d:
                num = polydiv_exact(num, cyclo(e))
        _PHI[d] = num
    return _PHI[d]

_PW = {}
def powvecs(d):
    """X^y mod Phi_d for y = 0..d-1, integer vectors"""
    if d not in _PW:
        phi = cyclo(d)
        deg = len(phi) - 1
        cur = [1] + [0] * (deg - 1)
        out = []
        for y in range(d):
            out.append(tuple(cur))
            top = cur[-1]
            cur = [0] + cur[:-1]
            if top:
                for j in range(deg):
                    cur[j] -= top * phi[j]
        assert cur == [1] + [0] * (deg - 1)
        _PW[d] = np.array(out, dtype=np.int16)
    return _PW[d]

def primes_of(d):
    out = []
    x = d
    p = 2
    while x > 1:
        if x % p == 0:
            out.append(p)
            while x % p == 0:
                x //= p
        p += 1
    return out

def vp(d, p):
    a = 0
    while d % p == 0:
        d //= p
        a += 1
    return a

def bad_arrays(B, n):
    """dict d -> boolean array over the 2^(m-1) signings with first sign +: bad at d"""
    m = len(B)
    out = {}
    for d in divisors(n):
        if d == 1:
            V = np.ones((m, 1), dtype=np.int16)
        else:
            pv = powvecs(d)
            V = np.array([pv[b % d] for b in B], dtype=np.int16)
        S = V[0:1].copy()
        for j in range(1, m):
            S = np.concatenate([S + V[j], S - V[j]])
        out[d] = ~S.any(axis=1)
    return out

def c_(h):
    return F(comb(h, h // 2), 2 ** h)

def structure(B, n, d):
    """cells, places, ranks etc. of B at d (from the definitions of the text's part 1)"""
    ps = primes_of(d)
    g = 1
    for p in ps:
        g *= p
    d0 = d // g
    cells = {}
    for b in B:
        c = b % d0
        y = (((b % d) - c) // d0) % g
        cells.setdefault(c, {}).setdefault(y, 0)
        cells[c][y] += 1
    full = {p: any(len({y % p for y in pl}) == p for pl in cells.values()) for p in ps}
    return dict(ps=ps, g=g, d0=d0, cells=cells, fully_live=all(full.values()), k=len(cells))

def live_levels(B, n, p):
    out = []
    for i in range(1, vp(n, p) + 1):
        cl = {}
        for b in B:
            cl.setdefault(b % p ** (i - 1), set()).add(b % p ** i)
        if any(len(s) == p for s in cl.values()):
            out.append(i)
    return out

def nsb(B, p, a):
    cl = {}
    for b in B:
        cl.setdefault(b % p ** (a - 1), {}).setdefault(b % p ** a, 0)
        cl[b % p ** (a - 1)][b % p ** a] += 1
    for sub in cl.values():
        par = {v % 2 for v in sub.values()}
        if len(sub) < p:
            par.add(0)
        if len(par) > 1:
            return False
    return True

_GV = {}
def gvecs(g):
    if g not in _GV:
        _GV[g] = [tuple(int(x) for x in row) for row in powvecs(g)]
    return _GV[g]

def analyse(B, n, bad=None):
    """returns a list of records, one for each divisor d of n with exactly two primes"""
    m = len(B)
    if bad is None:
        bad = bad_arrays(B, n)
    recs = []
    for d in divisors(n):
        ps = primes_of(d)
        if d == 1:
            continue
        proper = np.zeros_like(bad[d])
        for e in divisors(d):
            if e < d:
                proper |= bad[e]
        nd = 2 * int((bad[d] & ~proper).sum())
        badd = 2 * int(bad[d].sum())
        st = structure(B, n, d)
        if nd > 0:
            assert st['fully_live'], ('n_d > 0 at a divisor that is not fully live', B, n, d)
        for p in ps:
            a = vp(d, p)
            if not nsb(B, p, a):
                # Lemma A4, last sentence: no signing bad at p^a
                assert int(bad[p ** a].sum()) == 0, ('NSB fails but bad at p^a', B, n, p, a)
        if len(ps) != 2:
            continue
        p, q = ps
        g = st['g']
        gv = gvecs(g)
        rho = 0
        bnd_basis = F(2 ** m)      # S_c = a greedy basis by largest classes (strongest form of A6)
        bnd_small = F(2 ** m)      # S_c = the min(p-1, #O_c) largest places of every cell
        occ = 0
        hmax = 0
        ok_formula = True
        for c, pl in st['cells'].items():
            O = sorted(pl, key=lambda y: (-pl[y], y))
            occ += len(O)
            hmax = max(hmax, max(pl.values()))
            rk = rank_exact([gv[y] for y in O])
            comp = components(p, q, set(O))
            if rk != len(O) - (comp - 1):
                ok_formula = False
            rho += rk
            # greedy basis
            basis = []
            for y in O:
                if rank_exact([gv[z] for z in basis + [y]]) == len(basis) + 1:
                    basis.append(y)
            assert len(basis) == rk
            for y in basis:
                bnd_basis *= c_(pl[y])
            S = O[:min(p - 1, len(O))]
            assert rank_exact([gv[z] for z in S]) == len(S), ('A5 (iii) fails', B, n, d, c)
            bnd_small *= F(1, 2 ** (rk - len(S)))
            for y in S:
                bnd_small *= c_(pl[y])
        assert ok_formula, ('rank formula fails', B, n, d)
        bnd_one = c_(hmax) * F(2 ** m, 2 ** (rho - 1))
        # Lemma A6 in its three uses, against the number of signings bad at d
        assert badd <= bnd_basis, ('A6 basis', B, n, d, badd, bnd_basis)
        assert badd <= bnd_small, ('A6 small', B, n, d, badd, bnd_small)
        assert badd <= bnd_one, ('A6 one place', B, n, d, badd, bnd_one)
        rec = dict(n=n, d=d, m=m, nd=nd, badd=badd, k=st['k'], occ=occ, rho=rho, hmax=hmax,
                   fl=st['fully_live'], p=p, q=q,
                   nsb_p=nsb(B, p, vp(d, p)), nsb_q=nsb(B, q, vp(d, q)),
                   r_basis=F(badd) / bnd_basis, r_small=F(badd) / bnd_small, r_one=F(badd) / bnd_one,
                   B=tuple(sorted(B)))
        if st['fully_live']:
            lp = live_levels(B, n, p)
            lq = live_levels(B, n, q)
            rec['pat'] = ((p, lp.index(vp(d, p)) + 1), (q, lq.index(vp(d, q)) + 1))
        if nd > 0:
            emin = (st['k'] - 1) + (p - 2) + (q - 2)
            assert rho - 1 >= emin, ('E_min', B, n, d, rho, emin)
            assert occ >= emin + 1
        recs.append(rec)
    return recs

# ------------------------------------------------------------------ families
def crt(i, x, p, q):
    return next(y for y in range(p * q) if y % p == i and y % q == x)

def relation_places(p, q, m, rnd, tries=200):
    """class sizes n_(i,x) = |f_i + g_x| + pairs, total m; returns a list of places of Z_pq"""
    for _ in range(tries):
        A = rnd.sample(range(p), rnd.choice([1, 1, 1, 2]))
        Bc = rnd.sample(range(q), rnd.choice([1, 1, 2, 3]))
        f = [0] * p
        gg = [0] * q
        for i in A:
            f[i] = rnd.choice([1, 1, 1, -1, 2, -2])
        for x in Bc:
            gg[x] = rnd.choice([1, -1, -1, -1, 2, -2])
        if rnd.random() < 0.3:
            # roles exchanged: few columns carry f-like weight
            pass
        T = sum(abs(f[i] + gg[x]) for i in range(p) for x in range(q))
        if T <= m and (m - T) % 2 == 0:
            out = []
            for i in range(p):
                for x in range(q):
                    out += [crt(i, x, p, q)] * abs(f[i] + gg[x])
            occ = sorted(set(out))
            mode = rnd.random()
            heavy = rnd.choice(occ) if occ else 0
            for _ in range((m - T) // 2):
                if mode < 0.4:
                    y = heavy
                elif mode < 0.8 and occ:
                    y = rnd.choice(occ)
                else:
                    y = rnd.randrange(p * q)
                out += [y, y]
            return out
    return None

def heavy_places(p, q, m, rnd):
    """a heavy class at 0 with the nonzero elements of the two subgroups (singles), the rest pairs"""
    base = [crt(i, 0, p, q) for i in range(1, p)] + [crt(0, x, p, q) for x in range(1, q)]
    if len(base) > m:
        return None
    rest = m - len(base)
    out = base[:]
    if rnd.random() < 0.6:
        out += [0] * rest
    else:
        while len(out) < m:
            y = rnd.choice([0, 0, rnd.choice(base), rnd.randrange(p * q)])
            out.append(y)
    return out

def nsb_family(p, q, m, rnd):
    """multisets on Z_pq with all classes modulo p even and occupied (NSB(p,1) holds for even m)"""
    for _ in range(100):
        sizes = [2] * p
        left = m - 2 * p
        if left < 0:
            return None
        for _ in range(left // 2):
            sizes[rnd.randrange(p)] += 2
        out = []
        mode = rnd.random()
        for i in range(p):
            if mode < 0.5:
                # pairs of different columns as often as possible
                for _ in range(sizes[i]):
                    out.append(crt(i, rnd.randrange(q), p, q))
            else:
                for _ in range(sizes[i] // 2):
                    x = rnd.randrange(q)
                    out += [crt(i, x, p, q)] * 2 if rnd.random() < 0.5 else [crt(i, x, p, q), crt(i, rnd.randrange(q), p, q)]
        if len({y % q for y in out}) == q or rnd.random() < 0.2:
            return out
    return None

def cross20(p, q):
    """f = (2,0,..,0), g = (-1,-1,0,..,0): NSB(p,1) holds, 20 elements for (5,7)"""
    f = [2] + [0] * (p - 1)
    gg = [-1, -1] + [0] * (q - 2)
    out = []
    for i in range(p):
        for x in range(q):
            out += [crt(i, x, p, q)] * abs(f[i] + gg[x])
    return out

def perturb(B, n, rnd):
    B = list(B)
    j = rnd.randrange(len(B))
    B[j] = rnd.randrange(n)
    return B

def gen(n, m, count, rnd):
    """multisets of m elements on Z_n for the run"""
    out = []
    if n in (35, 55, 65, 77):
        p, q = primes_of(n)
        for t in range(count):
            r = t % 10
            if r <= 3:
                P = relation_places(p, q, m, rnd)
            elif r <= 5:
                P = heavy_places(p, q, m, rnd)
            elif r <= 7:
                P = nsb_family(p, q, m, rnd)
            elif r == 8:
                P = [rnd.randrange(n) for _ in range(m)]
            else:
                P = relation_places(p, q, m, rnd)
                if P is not None:
                    P = perturb(P, n, rnd)
            if P is None or len(P) != m:
                continue
            if t % 2:
                sh = rnd.randrange(n)
                P = [(y + sh) % n for y in P]
            out.append(P)
    elif n == 175:
        # d = 175 = 25*7: cells are the classes modulo 5; a place y in Z_35 of the cell c is b = c + 5y
        for t in range(count):
            r = t % 6
            kc = rnd.choice([1, 2, 2, 3, 5]) if r != 5 else 5
            cellsr = rnd.sample(range(5), kc)
            m0 = m - 2 * (kc - 1)
            if m0 < 10:
                continue
            if r in (0, 1, 5):
                P = relation_places(5, 7, m0, rnd)
            elif r == 2:
                P = heavy_places(5, 7, m0, rnd)
            elif r == 3:
                P = nsb_family(5, 7, m0, rnd)
            else:
                P = relation_places(5, 7, m0, rnd)
                if P is not None:
                    P = perturb(P, 35, rnd)
            if P is None:
                continue
            Bm = [(cellsr[0] + 5 * y) % 175 for y in P]
            for c in cellsr[1:]:
                y = rnd.randrange(35)
                y2 = y if rnd.random() < 0.7 else rnd.randrange(35)
                Bm += [(c + 5 * y) % 175, (c + 5 * y2) % 175]
            if r == 4 and rnd.random() < 0.5:
                Bm = perturb(Bm, 175, rnd)
            out.append(Bm)
    return out

if __name__ == '__main__':
    n = int(sys.argv[1])
    ms = [int(x) for x in sys.argv[2].split(',')]
    count = int(sys.argv[3])
    seed = int(sys.argv[4])
    rnd = random.Random(seed)
    allrecs = []
    nmult = 0
    for m in ms:
        Bs = gen(n, m, count, rnd)
        if n == 35 and m == 20:
            Bs = [cross20(5, 7)] + [[(y + 3) % 35 for y in cross20(5, 7)]] + Bs
        for B in Bs:
            assert len(B) == m
            allrecs += analyse(B, n)
            nmult += 1
    # ---------------- own counts are done; only now the author's functions
    sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/sa')
    import salib
    cache = {}
    def T(pat, m, mode):
        key = (pat, m, mode)
        if key not in cache:
            cache[key] = salib.two_prime_term(pat, m, mode)[0]
        return cache[key]
    summ = {}
    for r in allrecs:
        key = (r['d'], r['m'])
        s = summ.setdefault(key, dict(divs=0, pos=0, nsbp=0, nsbp_pos=0, nsbq_pos=0, maxnd=0, rC=F(0), rJ=None,
                                      rb=F(0), rs=F(0), ro=F(0), rnew=F(0), odd=0))
        s['divs'] += 1
        s['rb'] = max(s['rb'], r['r_basis'])
        s['rs'] = max(s['rs'], r['r_small'])
        s['ro'] = max(s['ro'], r['r_one'])
        if r['nsb_p']:
            s['nsbp'] += 1
        if r['nd'] > 0:
            s['pos'] += 1
            s['maxnd'] = max(s['maxnd'], r['nd'])
            if r['nsb_q']:
                s['nsbq_pos'] += 1
            if r['m'] % 2 == 0:
                tc = T(r['pat'], r['m'], 'C')
                assert r['nd'] <= 2 ** r['m'] * tc, ('T_C FAILS', r)
                s['rC'] = max(s['rC'], F(r['nd']) / (2 ** r['m'] * tc))
                if r['p'] in (5, 7):
                    nk = salib.new_term_k(r['pat'], r['m'], r['k'])
                    assert r['nd'] <= 2 ** r['m'] * nk, ('new_k FAILS', r)
                    s['rnew'] = max(s['rnew'], F(r['nd']) / (2 ** r['m'] * nk))
                if r['nsb_p']:
                    s['nsbp_pos'] += 1
                    tj = T(r['pat'], r['m'], 'J')
                    assert r['nd'] <= 2 ** r['m'] * tj, ('T_J FAILS', r)
                    x = F(r['nd']) / (2 ** r['m'] * tj)
                    s['rJ'] = x if s['rJ'] is None else max(s['rJ'], x)
            else:
                s['odd'] += 1
    print('modulus %d, sizes %s, seed %d: %d multisets, %d records of two-prime divisors' % (n, ms, seed, nmult, len(allrecs)))
    print('d m | divisors | with n_d>0 | NSB(p) holds | NSB(p) holds and n_d>0 | NSB(q) holds and n_d>0 | max n_d | max bad/A6(basis) | max bad/A6(p-1 largest) | max bad/(c_h 2^(m-rho+1)) | max n_d/(2^m T_C) | max n_d/(2^m new_k) | max n_d/(2^m T_J)')
    for key in sorted(summ):
        s = summ[key]
        print('%d %d | %d | %d | %d | %d | %d | %d | %.4f | %.4f | %.4f | %.4f | %.4f | %s' % (
            key[0], key[1], s['divs'], s['pos'], s['nsbp'], s['nsbp_pos'], s['nsbq_pos'], s['maxnd'],
            float(s['rb']), float(s['rs']), float(s['ro']), float(s['rC']), float(s['rnew']),
            'none' if s['rJ'] is None else '%.4f' % float(s['rJ'])))
    print('ASSERTED for every record: rank formula; A5 (iii) for the p-1 largest places; A6 in three uses against #bad at d;'
          ' n_d>0 => fully live, rho-1 >= E_min(k); NSB fails => nothing bad at p^a; n_d <= 2^m T_C; n_d <= 2^m new_k (p = 5, 7);'
          ' NSB(p) => n_d <= 2^m T_J')
