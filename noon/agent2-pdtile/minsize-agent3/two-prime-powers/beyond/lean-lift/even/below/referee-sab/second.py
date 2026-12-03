# second.py -- referee sab, second look: the four rows of Theorem B formed again.
#   stage "mine M":  even m = 10..M with two-prime terms of MY OWN (from the statement of Proposition
#                    A7, as in tcheck.py; R_k(N) now cached by pair of primes), my own list of patterns,
#                    my own three-prime term and tail (from 38); Direct from the author's tables.
#   stage "auth A B": even m = A..B with the author's salib.two_prime_term (with and without Lemma A6),
#                    assembled by me from the words of Theorems A and B.
# Compared with np-star.tsv (columns NP*, without Lemma A6, NP°, without both, share of the prime
# power terms); the lists "where a row is below both numbers of (S1)" asserted.
import sys, re
from fractions import Fraction as F
from math import comb
from rkcheck import cmax

SA = '/home/agent3/lean/lift-check/even/below/sa'

def c(h):
    assert h >= 1
    return F(comb(h, h // 2), 2 ** h)

def primes_upto(n):
    return [p for p in range(2, n + 1) if all(p % r for r in range(2, int(p ** 0.5) + 1))]

def G_of(pat):
    return max(1 + (j - 1) * (p - 1) for p, j in pat)

def N_of(pat):
    return G_of(pat) + max(p for p, j in pat) - 1

def patterns(nmax, pmin):
    ps = [p for p in primes_upto(nmax) if p >= pmin]
    out = []
    def rec(i, cur):
        if cur and N_of(cur) > nmax:
            return
        if i == len(ps):
            if cur:
                out.append(tuple(cur))
            return
        rec(i + 1, cur)
        j = 1
        while True:
            nxt = cur + [(ps[i], j)]
            if N_of(nxt) > nmax:
                break
            rec(i + 1, nxt)
            j += 1
    rec(0, [])
    return out

pats = patterns(33, 5)
pp = [x for x in pats if len(x) == 1]
p2 = [x for x in pats if len(x) == 2]
p3 = [x for x in pats if len(x) >= 3]
assert (len(pp), len(p2), len(p3)) == (24, 153, 1784)

def rho1(p, q, N):
    return N - (cmax(p, q, p * q - N) - 1)

_F = {}
def ftab(smax, rmax):
    key = (smax, rmax)
    if key in _F:
        return _F[key]
    f = [None, [[None] * (rmax + 2) for _ in range(rmax + 1)]]
    for A in range(1, rmax + 1):
        f[1][A][A] = c(A)
    for j in range(2, smax + 1):
        prev = f[j - 1]
        cur = [[None] * (rmax + 2) for _ in range(rmax + 1)]
        for A in range(j, rmax + 1):
            for t in range(1, A // j + 1):
                best = None
                for t2 in range(t, A - t + 1):
                    v = prev[A - t][t2]
                    if v is not None and (best is None or v > best):
                        best = v
                if best is not None:
                    cur[A][t] = c(t) * best
        f.append(cur)
    _F[key] = f
    return f

_BT = {}
def BT(p, R, N, rmax):
    key = (p, R, N)
    if key in _BT:
        return _BT[key]
    s = min(p - 1, N)
    f = ftab(p - 1, rmax)[s]
    best = None
    for A in range(s, R + 1):
        rest = R - A
        for t in range(1, A // s + 1):
            v = f[A][t]
            if v is None:
                continue
            ok = (rest == 0) if N == s else (N - s <= rest <= (N - s) * t)
            if ok and (best is None or v > best):
                best = v
    _BT[key] = best
    return best

def W_alpha(p, q, k):
    eps = F(1, 2 ** (p - 2))
    return F(p - 1) * F(1, 2 ** (p - 2)) * F(1, 4 ** (q - 2)) * F(1, 2 ** (k - 1)) * (1 + (eps if k >= 2 else 0) + F(k - 1) * (1 + eps) / 2)
H6 = 2 * F(1, 4) ** 6 + 2 * F(1, 16) ** 6
H7 = 2 * F(1, 4) ** 7 + 2 * F(1, 16) ** 7
def W_alpha57(k):
    return F(1, 2) * (H6 * F(1, 2 ** (k - 1)) * (1 + (F(1, 8) if k >= 2 else 0)) + F(9, 8) * (k - 1) * H7 * F(2) ** (-(k - 2)))

_RK = {}
def Rk_table(p, q, kmax, nmax):
    key = (p, q)
    if key in _RK and _RK[key][0] >= kmax and _RK[key][1] >= nmax:
        return _RK[key][2]
    g = p * q
    r1 = [None] + [rho1(p, q, N) for N in range(1, g + 1)]
    INF = 10 ** 9
    Rk = [[INF] * (nmax + 1) for _ in range(kmax + 1)]
    Rk[0][0] = 0
    for k in range(1, kmax + 1):
        prev = Rk[k - 1]
        for N in range(k, min(k * g, nmax) + 1):
            b = INF
            for N1 in range(1, min(g, N) + 1):
                y = prev[N - N1]
                if y < INF and y + r1[N1] < b:
                    b = y + r1[N1]
            Rk[k][N] = b
    _RK[key] = (kmax, nmax, Rk)
    return Rk

def T4(pat, m, rmax):
    """(T_C, T_C without Lemma A6, T_J, T_J without Lemma A6), from the statement"""
    (p, jp), (q, jq) = pat
    assert p < q
    g = p * q
    G = G_of(pat)
    kcap = (m - q) // 2 + 1
    if kcap < G:
        return (F(0),) * 4
    r1 = [None] + [rho1(p, q, N) for N in range(1, g + 1)]
    Rk = Rk_table(p, q, (rmax - q) // 2 + 1, rmax)
    INF = 10 ** 9
    bC = bC0 = bJ = bJ0 = F(0)
    for k in range(G, kcap + 1):
        e0 = (k - 1) + (p - 2) + (q - 2)
        oldC = oldJ = F(0)
        W = W_alpha57(k) if (p, q) == (5, 7) else W_alpha(p, q, k)
        for N in range(max(k, e0 + 1), min(k * g, m) + 1):
            if Rk[k][N] >= INF:
                continue
            w = F(1, 2 ** max(e0, Rk[k][N] - 1))
            ch = c(-(-m // N))
            if w * ch > oldC:
                oldC = w * ch
            wj = min(w, W)
            if wj * ch > oldJ:
                oldJ = wj * ch
        vC, vJ = oldC, oldJ
        if p in (5, 7):
            new = F(0)
            for Ns in range(1, min(g, m - 2 * (k - 1)) + 1):
                s = min(p - 1, Ns)
                ex = max(e0, r1[Ns] + k - 2) + 1 - s
                v = F(1, 2 ** ex) * BT(p, max(Ns, -(-m // k)), Ns, rmax)
                if v > new:
                    new = v
            vC, vJ = min(oldC, new), min(oldJ, new)
        bC, bC0, bJ, bJ0 = max(bC, vC), max(bC0, oldC), max(bJ, vJ), max(bJ0, oldJ)
    return bC, bC0, bJ, bJ0

# ------------------------------------------------------------------ run
stage = sys.argv[1]
if stage == 'mine':
    mlo, mhi = 10, int(sys.argv[2])
else:
    mlo, mhi = int(sys.argv[2]), int(sys.argv[3])
sys.path.insert(0, SA)
terms = {}
if stage == 'mine':
    for m in range(mlo, mhi + 1, 2):
        for x in p2:
            if N_of(x) <= m:
                terms[(x, m)] = T4(x, m, mhi)
    print('my own T_C, T_J with and without Lemma A6: %d pairs (pattern, m), even m = %d..%d' % (len(terms), mlo, mhi), flush=True)
import salib                                   # only now the author's functions
assert sorted(salib.patterns_upto(33)) == sorted(pats)
if stage == 'auth':
    for m in range(mlo, mhi + 1, 2):
        for x in p2:
            if N_of(x) <= m:
                terms[(x, m)] = (salib.two_prime_term(x, m, 'C', True, mhi)[0], salib.two_prime_term(x, m, 'C', False, mhi)[0],
                                 salib.two_prime_term(x, m, 'J', True, mhi)[0], salib.two_prime_term(x, m, 'J', False, mhi)[0])
    print('the author\'s two_prime_term with and without Lemma A6: %d pairs (pattern, m), even m = %d..%d' % (len(terms), mlo, mhi), flush=True)
primes = sorted(set(p for (p, j), in pp))
D = {}
for p in primes:
    Xint, Aint = salib.cell_tables(p, mhi)
    if p == 5:
        ex = [0] * (mhi + 1)
        for R in range(5, mhi + 1):
            ex[R] = salib.x_exact(5, R)[0]
        Xint = ex
    D[p] = salib.direct_tables(Xint, Aint, mhi, mhi // 2)[0]
hdr = None
tsv = {}
for line in open(SA + '/np-star.tsv'):
    a = line.rstrip('\n').split('\t')
    if hdr is None:
        hdr = a
    elif a[0].isdigit():
        tsv[int(a[0])] = a
col = {name: i for i, name in enumerate(hdr)}
C_STAR, C_NOA6, C_DEG, C_NOBOTH, C_PPS = 1, 17, 18, 21, 22
assert hdr[C_STAR] == 'NP*(m)' and hdr[C_NOA6].startswith('without Lemma A6: NP*') and hdr[C_DEG].startswith('NP°') \
    and hdr[C_NOBOTH].startswith('without Lemma A6 and without Lemma J') and hdr[C_PPS].startswith('prime power terms')
search = dict((int(a), int(b)) for a, b in re.findall(r'(\d+): (\d+)', open(SA + '/sanum.py').read().split('SEARCH = {')[1].split('}')[0]))
ndiff = 0
ncmp = 0
below = {'star': [], 'noA6': [], 'deg': [], 'noboth': []}
shares = []
for m in range(mlo, mhi + 1, 2):
    two = 2 ** m
    tot = {'star': F(0), 'noA6': F(0), 'deg': F(0), 'noboth': F(0)}
    sdirect = F(0)
    for (p, j), in pp:
        if N_of(((p, j),)) > m:
            continue
        G = 1 + (j - 1) * (p - 1)
        direct = F(max([D[p][k][m] for k in range(G, m // 2 + 1)] or [0]), two)
        sdirect += direct
        att = [x for x in p2 if x[0] == (p, j) and N_of(x) <= m]
        sC = sum((terms[(x, m)][0] for x in att), F(0))
        sC0 = sum((terms[(x, m)][1] for x in att), F(0))
        sJ = sum((terms[(x, m)][2] for x in att), F(0))
        sJ0 = sum((terms[(x, m)][3] for x in att), F(0))
        tot['star'] += max(sC, direct + sJ)
        tot['noA6'] += max(sC0, direct + sJ0)
        tot['deg'] += direct + sC
        tot['noboth'] += direct + sC0
    rest = F(0)
    for x in p3:
        if N_of(x) <= m:
            G = G_of(x); P = max(p for p, j in x)
            if G <= (m - P) // 2 + 1:
                rest += F(1, 2 ** ((G - 1) + sum(p - 2 for p, j in x) + 1))
    if m >= 38:
        rest += F(287, 10 ** 7)
    need = min(F(34766, 10 ** 7) * two, F(35, 1000) * comb(m, m // 2))
    row = {}
    for key, cc in (('star', C_STAR), ('noA6', C_NOA6), ('deg', C_DEG), ('noboth', C_NOBOTH)):
        tot[key] += rest
        row[key] = 2 * (tot[key] * two / 2).__floor__()
        ncmp += 1
        if row[key] != int(tsv[m][cc]):
            ndiff += 1
            print('DIFFERENT', m, key, row[key], tsv[m][cc])
        if row[key] < need:
            below[key].append(m)
    assert tot['deg'] >= tot['star'] and tot['noboth'] >= tot['noA6'] >= tot['star']
    share = sdirect / tot['star']
    shares.append((float(share), m))
    ncmp += 1
    if abs(float(share) - float(tsv[m][C_PPS])) > 0.00006:
        ndiff += 1
        print('DIFFERENT share', m, float(share), tsv[m][C_PPS])
    if m in (26, 28, 36, 40, 60, 100, 200):
        q = F(row['deg']) / need
        print('m = %d: NP* = %d, NP° = %d (%.4f of the smaller number of (S1)), without A6 = %d, without both = %d, prime power share %.4f'
              % (m, row['star'], row['deg'], float(q), row['noA6'], row['noboth'], float(share)))
    if m == 36:
        Z = comb(36, 18)
        jev = 2 * (F(46355, 10 ** 7) * two / 2).__floor__()
        print('   row 36: of 2^m %.6f, of C %.5f, of J\'s even number %.4f, of 0.0034766*2^m %.4f, of 0.035*C %.4f, over the search\'s %d: %.4f'
              % (float(F(row['star'], two)), float(F(row['star'], Z)), float(F(row['star'], jev)),
                 float(row['star'] / (F(34766, 10 ** 7) * two)), float(row['star'] / (F(35, 1000) * Z)), search[36], float(F(row['star'], search[36]))))
        assert row['star'] == 115552024
    if m == 26:
        print('   2^26*Direct(5,1,26) = %d; its share of U(26): %.4f' % (max(D[5][k][26] for k in range(1, 14)), float(F(max(D[5][k][26] for k in range(1, 14)), two) / tot['star'])))
print('comparisons with np-star.tsv (four rows and the prime power share, even m = %d..%d): %d, different: %d' % (mlo, mhi, ncmp, ndiff))
for key in ('star', 'noA6', 'deg', 'noboth'):
    ms = [m for m in range(max(mlo, 26), mhi + 1, 2)]
    notb = [m for m in ms if m not in below[key]]
    print('row %-7s: even m in %d..%d NOT strictly below both numbers of (S1): %s' % (key, ms[0], mhi, notb))
r = [x for x in shares if x[1] >= 26]
print('prime power share of U(m), even m = %d..%d: least %.4f at %d, largest %.4f at %d' % (max(mlo, 26), mhi, min(r)[0], min(r)[1], max(r)[0], max(r)[1]))
if mlo <= 26:
    assert [m for m in range(26, mhi + 1, 2) if m not in below['star']] == []
    assert [m for m in range(26, mhi + 1, 2) if m not in below['noA6']] == []
    assert [m for m in range(26, mhi + 1, 2) if m not in below['deg']] == [26]
    assert [m for m in range(26, mhi + 1, 2) if m not in below['noboth']] == [26, 28, 30, 32]
else:
    for key in below:
        assert [m for m in range(mlo, mhi + 1, 2) if m not in below[key]] == []
assert ndiff == 0
print('ASSERTED: no difference from np-star.tsv; the lists of Theorem B (a), (b), (c) on this range; NP*(36) if in range')
