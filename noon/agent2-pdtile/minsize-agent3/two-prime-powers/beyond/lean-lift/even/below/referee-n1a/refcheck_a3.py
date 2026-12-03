# refcheck_a.py -- referee n1a: the numbers of Lemma N4, Proposition N5 and Theorem N formed again,
# by a program of my own (floating point in logarithms for the tables; the author's are exact integers).
# Nothing of the author's programs is imported.  Usage: refcheck_a.py
import math, sys, time
from math import comb, sqrt, log, exp
from fractions import Fraction as F

t0 = time.time()
SMAX = 860
MTOP = 1000
NEG = float('-inf')

# log c_r for r = 0..2100
LC = [0.0] * 2101
for r in range(1, 2101):
    LC[r] = log(comb(r, r // 2) / 2 ** r)


def cc(r):
    return exp(LC[r])


def tables(p):
    w = p - 1
    lSe = [NEG] * (SMAX + 1)
    lSo = [NEG] * (SMAX + 1)
    for n in range(1, SMAX + 1):
        den = 2 ** (w * n)
        tot = sum(comb(n, j) ** w for j in range(n + 1))
        if n % 2 == 0:
            lSe[n] = log((tot - comb(n, n // 2) ** w) / den)
        else:
            lSo[n] = log(tot / den)
    # layers: best[j][s] = largest sum of j logs with the parts adding up to s
    def layers(lS):
        cur = lS[:]
        idx1 = [n for n in range(SMAX + 1) if lS[n] > NEG]
        for _ in range(w - 1):
            nxt = [NEG] * (SMAX + 1)
            idxc = [s for s in range(SMAX + 1) if cur[s] > NEG]
            for s in idxc:
                cs = cur[s]
                for n in idx1:
                    if s + n > SMAX:
                        break
                    v = cs + lS[n]
                    if v > nxt[s + n]:
                        nxt[s + n] = v
            cur = nxt
        return cur
    lHe = [x / w if x > NEG else NEG for x in layers(lSe)]
    lHo = [x / w if x > NEG else NEG for x in layers(lSo)]
    lHoo = [NEG] * (SMAX + 1)
    io = [s for s in range(SMAX + 1) if lHo[s] > NEG]
    for s1 in io:
        for s2 in io:
            if s1 + s2 > SMAX:
                break
            v = lHo[s1] + lHo[s2]
            if v > lHoo[s1 + s2]:
                lHoo[s1 + s2] = v
    return dict(p=p, w=w, lSe=lSe, lSo=lSo, lHe=lHe, lHo=lHo, lHoo=lHoo)


def Qe(T, M):
    p, w = T['p'], T['w']
    best, arg = NEG, None
    s = 2 * w
    while p * s <= w * M:
        v = T['lHe'][s] + LC[M - s]
        if v > best:
            best, arg = v, s
        s += 2
    return best, arg


def Qo(T, M):
    p, w = T['p'], T['w']
    best, arg = NEG, None
    S = 2 * w
    while p * S <= w * (M + 2):
        v = T['lHoo'][S] + LC[max(1, M - S)]
        if v > best:
            best, arg = v, S
        S += 2
    return best, arg


RES = {}


def make(p):
    T = tables(p)
    w = T['w']
    print('p = %d: tables at %.1f s' % (p, time.time() - t0), flush=True)
    # where the largest S_e, S_o are
    ne = max(range(2, SMAX + 1, 2), key=lambda n: T['lSe'][n])
    no = max(range(1, SMAX + 1, 2), key=lambda n: T['lSo'][n])
    print('  largest S_e on the table at n = %d: %.12g; largest S_o at n = %d: %.12g' % (ne, exp(T['lSe'][ne]), no, exp(T['lSo'][no])))
    print('  beyond the table: c_860^(w-2) c_1720 = %.6g  (S_e(4) = %.6g);  c_859^(w-2) c_1718 = %.6g (S_o(1) = %.6g)' % (
        cc(860) ** (w - 2) * cc(1720), exp(T['lSe'][4]), cc(859) ** (w - 2) * cc(1718), exp(T['lSo'][1])))
    viol = [n for n in range(2, SMAX + 1, 2) if T['lSe'][n] > (w - 2) * LC[n] + LC[2 * n] + 1e-12]
    violo = [n for n in range(1, SMAX + 1, 2) if T['lSo'][n] > (w - 2) * LC[n] + LC[2 * n] + 1e-12]
    print('  S(n) <= c_n^(w-2) c_2n violated at even n: %s; at odd n: %s' % (viol, violo))
    print('  He(%d) = %.12g, He(%d) = %.12g (S_e(4) = %.12g), Ho(%d) = %.12g, Hoo(%d) = %.12g' % (
        2 * w, exp(T['lHe'][2 * w]), 4 * w, exp(T['lHe'][4 * w]), exp(T['lSe'][4]), w, exp(T['lHo'][w]), 2 * w, exp(T['lHoo'][2 * w])))
    # is Ho(s) <= 2^-(p-2) everywhere
    print('  largest Ho(s) over s: %.12g (2^-(p-2) = %.12g)' % (max(exp(x) for x in T['lHo'] if x > NEG), 2.0 ** (-(p - 2))))
    # q_e, q_o on the table
    qe, qo, ae, ao = {}, {}, {}, {}
    for M in range(2 * p - 2, MTOP + 1, 2):
        if M >= 2 * p:
            v, a = Qe(T, M)
            qe[M] = exp(v - LC[M])
            ae[M] = a
        v, a = Qo(T, M)
        qo[M] = exp(v - LC[M])
        ao[M] = a
    rises_e = [M for M in sorted(qe) if M - 2 in qe and qe[M] > qe[M - 2] * (1 + 1e-13)]
    rises_o = [M for M in sorted(qo) if M - 2 in qo and qo[M] > qo[M - 2] * (1 + 1e-13)]
    print('  q_e rises at', rises_e, '; q_o rises at', rises_o)
    print('  argmax of q_e on 202..1000: set of s =', sorted(set(ae[M] for M in range(202, 1001, 2))), '; of q_o on 200..1000: S =', sorted(set(ao[M] for M in range(200, 1001, 2))))
    # the uniform part, M >= 1002
    M2 = 1002
    ke_main = max((T['lHe'][s] + LC[M2 - s] - LC[M2], s) for s in range(2 * w, SMAX + 1, 2))
    ko_main = max((T['lHoo'][S] + LC[M2 - S] - LC[M2], S) for S in range(2 * w, SMAX + 1, 2))
    nE = 216 if p == 5 else 144
    nO = 109 if p == 5 else 73
    assert nE % 2 == 0 and nE * w > SMAX and (nE - 2) * w <= SMAX
    assert nO % 2 == 1 and nO * w > SMAX // 2 and (nO - 2) * w <= SMAX // 2
    ke_tail = exp(((w - 1) * T['lSe'][4] + (w - 2) * LC[nE] + LC[2 * nE]) / w) * sqrt(p * (M2 - 1) / (M2 - p))
    ko_tail = exp(((2 * w - 1) * T['lSo'][1] + (w - 2) * LC[nO] + LC[2 * nO]) / w) * sqrt(p * (M2 - 1) / (M2 - 2 * w - p))
    Ke = max(exp(ke_main[0]), ke_tail)
    Ko = max(exp(ko_main[0]), ko_tail)
    print('  M >= 1002: K_e main %.12f at s = %d, tail %.12f;  K_o main %.12f at S = %d, tail %.12f' % (
        exp(ke_main[0]), ke_main[1], ke_tail, exp(ko_main[0]), ko_main[1], ko_tail))
    # is the bound of the first part really decreasing in M for fixed s?  spot check with M = 1002..2000
    worst = 0.0
    for M in range(1002, 2001, 2):
        v = max(T['lHe'][s] + LC[M - s] - LC[M] for s in range(2 * w, SMAX + 1, 2) if p * s <= w * M)
        worst = max(worst, exp(v))
    print('  (the part s <= 860 of q_e(M), formed for every even M from 1002 to 2000: largest %.12f)' % worst)

    def qhat_e(M1):
        v = Ke
        for M in range(max(M1, 2 * p), MTOP + 1, 2):
            v = max(v, qe[M])
        return v

    def qhat(M1):
        v = max(Ke, Ko)
        for M in range(max(M1, 2 * p - 2), MTOP + 1, 2):
            v = max(v, qo[M], qe.get(M, 0.0))
        return v

    for M1 in (2 * p - 2, 102, 200, 202, 400, 1000, 1002):
        print('  sup over M >= %4d: q_e %.12f  max(q_e, q_o) %.12f' % (M1, qhat_e(M1), qhat(M1)))

    def K(G, m0):
        c = []
        if G == 1:
            c.append(('k=1', qhat_e(m0)))
        if G <= 2:
            c.append(('k=2', m0 / (2 * m0 - 2) * qhat(m0 - 2)))
        c.append(('k>=3', (52 / 103) ** (max(G, 3) - 1) * qhat(102)))
        c.append(('M<=100', (5 / 9) ** ((m0 - 100) // 2) * qhat(2 * p - 2)))
        return max(c, key=lambda t: t[1]), c

    def D(G, m):
        best = 0.0
        k = G
        while True:
            M = m - 2 * (k - 1)
            if M < 2 * p - 2:
                break
            v = 0.0
            if M in qe:
                v = qe[M]
            if k >= 2:
                v = max(v, qo[M])
            v *= exp(LC[M] - LC[m]) * 2.0 ** (-(k - 1))
            best = max(best, v)
            k += 1
        return best

    res = dict(T=T, qe=qe, qo=qo, K=K, D=D, Ke=Ke, Ko=Ko)
    for G in ((1, 5, 9, 13) if p == 5 else (1, 7)):
        print('  G = %2d: ' % G + '; '.join('K(%d) = %.9f [%s]' % (m0, K(G, m0)[0][1], K(G, m0)[0][0]) for m0 in (202, 400, 1002)))
        # D(G, m) <= K(G; m0) for every even m0 <= m <= 1000, and D non-increasing in m
        bad = []
        ups = []
        prev = None
        for m in range(202, 1001, 2):
            d = D(G, m)
            for m0 in (202, 400):
                if m >= m0 and d > K(G, m0)[0][1] * (1 + 1e-12):
                    bad.append((m, m0))
            if prev is not None and d > prev * (1 + 1e-13):
                ups.append(m)
            prev = d
        print('     D(G, m) above K(G; m0) at:', bad, '; D rises at:', ups[:10], '; D(G,202) = %.9f, D(G,1000) = %.9f' % (D(G, 202), D(G, 1000)))
    return res


for pp in (5, 7):
    RES[pp] = make(pp)

# ------------------------------------------------------------- sb's terms, from the words of its proof of Theorem 5 (iii)
LISTED = [((5, 1),), ((7, 1),), ((5, 2),), ((5, 1), (7, 1)), ((5, 3),), ((5, 2), (7, 1)), ((5, 1), (11, 1)),
          ((11, 1),), ((7, 2),), ((5, 1), (7, 2)), ((5, 1), (13, 1)), ((7, 1), (11, 1)), ((5, 4),),
          ((5, 3), (7, 1)), ((13, 1),), ((5, 1), (7, 1), (11, 1)), ((5, 2), (11, 1)), ((5, 2), (7, 2))]


def name(pat):
    return '{' + ','.join(str(p ** j) for p, j in pat) + '}'


def Gof(pat):
    return max(1 + (j - 1) * (p - 1) for p, j in pat)


def omega(pat, k):
    if len(pat) == 1:
        p, j = pat[0]
        v = 2.0 ** (-(k - 1)) * 4.0 ** (-(p - 2))
        if pat == ((5, 1),):
            v = min(v, 257 / 32768)
        if pat == ((7, 1),):
            v = min(v, 4097 / 8388608)
        return v
    return 2.0 ** (-(k - 1) - sum(p - 2 for p, j in pat))


H6 = F(4097, 8388608)
H7 = F(16385, 134217728)


def Wp2(p, q, k):
    """P2's Lemma J (ii) and Lemma J' as they stand in kpairs/p2/result.final.md (typed from that text)."""
    if (p, q) == (5, 7):
        return float(F(1, 2) * (H6 * F(1, 2 ** (k - 1)) * (1 + (F(1, 8) if k >= 2 else 0)) + F(9, 8) * (k - 1) * H7 * F(2) ** (-(k - 2))))
    eps = F(1, 2 ** (p - 2))
    return float(F(p - 1) * F(1, 2 ** (p - 2)) * F(1, 4 ** (q - 2)) * F(1, 2 ** (k - 1)) * (1 + (eps if k >= 2 else 0) + F(k - 1) * (1 + eps) / 2))


def u_term(pat, M0, withW=False):
    g = 1
    ph = 1
    for p, j in pat:
        g *= p
        ph *= p - 1
    G = Gof(pat)
    P = max(p for p, j in pat)
    s = sum(p - 2 for p, j in pat)
    best, arg = 0.0, None
    k = G
    while True:
        om = omega(pat, k)
        if k > G and sqrt(k * g) * om < best:
            break
        if k > G + 200:
            break
        wj = Wp2(pat[0][0], pat[1][0], k) if withW else None
        for N in range(k - 1 + P, k * g + 1):
            e = -((-N * ph) // g)
            rN = sqrt(N)
            t = rN * om
            kind = 'I'
            t2 = rN * 2.0 ** (1 - e)
            if t2 < t:
                t, kind = t2, 'II'
            E = max(e, k + s)
            x = ph * M0 / g - 2 * (E - 1)
            if x >= 1:
                t3 = 2.0 ** (-(E - 1)) * sqrt((M0 + 1) / (x + 0.5))
                if t3 < t:
                    t, kind = t3, 'III'
            if withW:
                t4 = rN * wj
                if t4 < t:
                    t, kind = t4, 'W'
            if t > best:
                best, arg = t, (k, N, kind)
        k += 1
    return best, arg


print('\nsb\'s eighteen listed terms, formed from the words of its proof (floating point):')
for M0, want in ((100, 0.032401523481), (400, 0.031688290806), (2000, 0.031534524189)):
    tot = sum(u_term(pat, M0)[0] for pat in LISTED)
    print('  M0 = %4d: sum %.12f  (sbunix.out: %.12f)' % (M0, tot, want))

LAM = 0.000278170 + 0.000002514 + 0.000118213
ATT = {((5, 1),): [((5, 1), (7, 1)), ((5, 1), (11, 1)), ((5, 1), (7, 2)), ((5, 1), (13, 1))],
       ((5, 2),): [((5, 2), (7, 1)), ((5, 2), (11, 1)), ((5, 2), (7, 2))],
       ((5, 3),): [((5, 3), (7, 1))], ((5, 4),): [], ((7, 1),): [((7, 1), (11, 1))], ((7, 2),): []}
POW = {((5, 1),): (5, 1), ((5, 2),): (5, 5), ((5, 3),): (5, 9), ((5, 4),): (5, 13), ((7, 1),): (7, 1), ((7, 2),): (7, 7)}
allatt = [x for v in ATT.values() for x in v]
assert len(allatt) == 9 and len(set(allatt)) == 9 and all(x in LISTED for x in allatt)
rest = [x for x in LISTED if x not in POW and x not in allatt]
print('  the patterns of the list that are neither one of the six powers nor attached:', [name(x) for x in rest])


def assemble(M0, mine):
    u = {pat: u_term(pat, M0)[0] for pat in LISTED}
    uw = {pat: u_term(pat, M0, withW=True)[0] for pat in allatt}
    nu1 = sum(mine[pat] for pat in POW) + sum(u[pat] for pat in LISTED if pat not in POW) + LAM
    nu2 = LAM + sum(u[pat] for pat in rest)
    for pat in POW:
        a = sum(u[x] for x in ATT[pat])
        b = mine[pat] + sum(uw[x] for x in ATT[pat])
        nu2 += max(a, b)
    return nu1, nu2, u, uw


for m0 in (202, 400, 1002):
    mine = {pat: RES[p]['K'](G, m0)[0][1] for pat, (p, G) in POW.items()}
    nu1, nu2, u, uw = assemble(m0, mine)
    print('\n  m0 = %d:' % m0)
    for pat in LISTED:
        line = '    %-10s u = %.9f at %s' % (name(pat), u[pat], u_term(pat, m0)[1])
        if pat in mine:
            line += '   K = %.9f   (K < u: %s)' % (mine[pat], mine[pat] < u[pat])
        if pat in uw:
            line += '   with W: %.9f at %s' % (uw[pat], u_term(pat, m0, withW=True)[1])
        print(line)
    print('    nu_circ(%d) = %.12f   nu_star(%d) = %.12f' % (m0, nu1, m0, nu2))

# ------------------------------------------------------------- (c): each even m from 202 to 1000 (every 2nd one to save time: all)
print('\n(c): the sums at single m, D in the place of K, u(.; m):', flush=True)
prev = None
ups1, ups2 = [], []
rows = {}
for m in range(202, 1001, 2):
    mine = {pat: RES[p]['D'](G, m) for pat, (p, G) in POW.items()}
    nu1, nu2, u, uw = assemble(m, mine)
    assert all(mine[pat] < u[pat] for pat in POW), m
    rows[m] = (nu1, nu2)
    if prev is not None:
        if nu1 > prev[0] * (1 + 1e-13):
            ups1.append(m)
        if nu2 > prev[1] * (1 + 1e-13):
            ups2.append(m)
    prev = (nu1, nu2)
    if m in (202, 250, 300, 400, 500, 600, 800, 1000):
        print('  m = %4d: nu_circ(m) = %.9f  nu_star(m) = %.9f  pattern 5: %.9f  25: %.9f  7: %.9f' % (
            m, nu1, nu2, mine[((5, 1),)], mine[((5, 2),)], mine[((7, 1),)]))
print('  rises of nu_circ(m):', ups1, '; of nu_star(m):', ups2, '; my term below sb\'s for each of the six powers at every m: asserted')
print('  largest nu_circ(m), nu_star(m) on 202..1000: %.9f at %d, %.9f at %d' % (
    max((v[0], m) for m, v in rows.items()) + max((v[1], m) for m, v in rows.items())))
# against the author's table
import os
tsv = '/home/agent3/lean/lift-check/even/below/n1/n1-table-150-1000.tsv'
dmax = 0.0
cnt = 0
head = None
for line in open(tsv).read().splitlines():
    c = line.split('\t')
    if head is None:
        head = c
        continue
    m = int(c[0])
    if m in rows:
        cnt += 1
        dmax = max(dmax, abs(float(c[1]) - rows[m][0]), abs(float(c[2]) - rows[m][1]))
print('  the author\'s table, columns %s and %s: %d rows from 202 on compared, largest difference %.3g' % (head[1], head[2], cnt, dmax))
print('done %.1f s' % (time.time() - t0))

# ---- second look: dump my rows and my single terms, for the comparisons of refsecond.py
import json
dump = {'rows': {str(m): list(v) for m, v in rows.items()}, 'terms': {}}
for m0 in (202, 400, 1002):
    mine = {pat: RES[p]['K'](G, m0)[0][1] for pat, (p, G) in POW.items()}
    nu1, nu2, u, uw = assemble(m0, mine)
    dump['terms'][str(m0)] = {'nu1': nu1, 'nu2': nu2, 'u': {name(k): v for k, v in u.items()}, 'uw': {name(k): v for k, v in uw.items()},
                              'K': {name(k): v for k, v in mine.items()},
                              'kind': {name(k): u_term(k, m0)[1][2] for k in LISTED}}
json.dump(dump, open('refcheck_a3.json', 'w'))
print('dumped')
