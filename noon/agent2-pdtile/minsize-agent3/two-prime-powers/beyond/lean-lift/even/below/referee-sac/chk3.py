# chk3.py -- side checks: lists of the one-cell maximum of 5, the factor from 192 on, BT against brute force and its monotony,
# Lemma A5 (i), (ii) on random sets of places, digits of the quotients.
import sys, json, random
from fractions import Fraction as Fr
from math import comb
sys.argv = ['x', '10', '200', 'none']
src = open('mynum.py').read().split('# ---------------------------------------------------------------- main')[0]
exec(src)
from mycount import zvec, pivot_columns
import numpy as np

X5e, arg5 = x5_exact(200)
print('one-cell maximum of 5: lists at 26, 28, 30, 32:', arg5[26], arg5[28], arg5[30], arg5[32], ' value at 26:', X5e[26])
bad = [m for m in range(30, 202, 2) if arg5[m] != (4, 4, 4, 4, m - 16)]
print('m in 30..200 where the list is not (4,4,4,4,m-16):', bad)
X5s, A5 = pp_tables(5, 200)
V5e, Po5e = direct_tables(X5e, A5, 200)
for m in range(186, 202, 2):
    v1 = V5e[1][m]; best, where = direct(V5e, Po5e, 1, m)
    print('  m=%d: Direct(5,1,m)*2^m over the one-cell maximum = %.6f at %s' % (m, float(Fr(best, v1)), where))
mine = json.load(open('mynum-10-200.json')); rows = mine['rows']
for m in (26, 28, 30, 190):
    g = rows[str(m)]['groups'][0]
    assert int(g['directE']) == X5e[m] << (mine['K'] - m)
print('ASSERTED: Direct(5,1,m) = one-cell exact maximum at 26, 28, 30, 190')

# BT against brute force
def parts(R, N, mx=None):
    if mx is None: mx = R
    if N == 0:
        if R == 0: yield ()
        return
    for a in range(min(mx, R - (N - 1)), 0, -1):
        if a * N < R: break
        for rest in parts(R - a, N - 1, a): yield (a,) + rest
nb = 0
for s in (4, 6):
    g, h, mono = make_BT(s, 200)
    for R in range(1, 23):
        for N in range(1, R + 1):
            ss = min(s, N); best = Fr(0)
            for pt in parts(R, N):
                v = Fr(1)
                for a in pt[:ss]: v *= Fr(comb(a, a // 2), 2 ** a)
                if v > best: best = v
            assert Fr(BT(s, g, h, mono, R, N), 1 << K) == best, (s, R, N)
            nb += 1
    # monotony in R
    for N in range(1, 200):
        for R in range(N, 200):
            assert BT(s, g, h, mono, R + 1, N) <= BT(s, g, h, mono, R, N), (s, R, N)
print('ASSERTED: my BT_p(R,N) equals the brute-force maximum over all lists for R <= 22 (%d cases), and does not increase with R (N <= R <= 200), s = 4 and 6' % nb)

# Lemma A5 (i), (ii) on random sets of places, for (5,7), (5,11), (7,11)
rnd = random.Random(7)
def comps(p, q, O):
    par = list(range(p + q))
    def fd(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    for i in range(p):
        for x in range(q):
            if (i, x) not in O: par[fd(i)] = fd(p + x)
    return len({fd(a) for a in range(p + q)})
def crt(i, x, p, q):
    for y in range(p * q):
        if y % p == i and y % q == x: return y
ncase = 0; tight = 0
for (p, q) in ((5, 7), (5, 11), (7, 11)):
    rho1 = rho1_table(p, q)
    allpl = [(i, x) for i in range(p) for x in range(q)]
    hit = set()
    for trial in range({(5, 7): 600, (5, 11): 150, (7, 11): 60}[(p, q)]):
        N = rnd.randrange(1, p * q + 1)
        if trial % 3 == 0:    # structured: complement of a block plus a little
            a = rnd.randrange(1, p + 1); b = rnd.randrange(1, q + 1)
            rowsS = set(rnd.sample(range(p), a)); colsS = set(rnd.sample(range(q), b))
            O = {pl for pl in allpl if not (pl[0] in rowsS and pl[1] in colsS)}
            if not O: continue
        else:
            O = set(rnd.sample(allpl, N))
        M = np.array([zvec(crt(i, x, p, q), p * q) for (i, x) in sorted(O)], dtype=np.int64)
        rk = len(pivot_columns(M))
        assert rk == len(O) - (comps(p, q, O) - 1), (p, q, sorted(O))
        assert rk >= rho1[len(O)]
        if rk == rho1[len(O)]: hit.add(len(O))
        ncase += 1
    tight += len(hit)
    for O in ([(0, 0)], allpl[:p - 1], rnd.sample(allpl, p - 1), rnd.sample(allpl, p - 1)):
        M = np.array([zvec(crt(i, x, p, q), p * q) for (i, x) in O], dtype=np.int64)
        assert len(pivot_columns(M)) == len(O)
print('ASSERTED: Lemma A5 (i) and (ii) on %d sets of places for (5,7), (5,11), (7,11) (rank by exact elimination); rho_1 attained for %d sizes' % (ncase, tight))

r200 = rows['200']
print('patterns in my sum at m = 200: prime powers %d, two primes %d, three or more %d (used %d)' % (len(r200['groups']), sum(len(g['att']) for g in r200['groups']), len(three_patterns()), r200['n3']))
print('patterns in my sum at m = 26: prime powers %d, two primes %d, three or more used %d' % (len(rows['26']['groups']), sum(len(g['att']) for g in rows['26']['groups']), rows['26']['n3']))
NP = {m: rows[str(m)]['NP_E'] for m in range(10, 202, 2)}
a = Fr(34766, 10 ** 7); b = Fr(35, 1000)
print('NP*(26)/(0.0034766*2^26) = %.7f' % float(Fr(NP[26]) / (a * 2 ** 26)))
sc = [(Fr(NP[m], comb(m, m // 2)), m) for m in range(26, 202, 2)]
print('NP*/C(m,m/2): min %.7f at %d ; max %.7f at %d' % (float(min(sc)[0]), min(sc)[1], float(max(sc)[0]), max(sc)[1]))
print('J even number at 26:', 2 * ((46355 * 2 ** 25) // 10 ** 7))
auth = {r['m']: r for r in json.load(open('../sa/sanum-10-200.json'))}
print('the author\'s search count at 34:', auth[34]['search'], ' lists x5at at 26, 28, 30 in the author\'s output:', auth[26]['x5at'], auth[28]['x5at'], auth[30]['x5at'])
print('author x5at == mine for every even m 10..200:', all(tuple(auth[m]['x5at']) == arg5[m] for m in range(10, 202, 2)))
