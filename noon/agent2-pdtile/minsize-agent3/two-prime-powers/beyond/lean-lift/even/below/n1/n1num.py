# n1num.py -- the numbers of result.md (role N).  Usage: n1num.py MLOW MHIGH  (the per-m table, even m).
# Exact: every comparison is between rational numbers; a root is taken only of a rational number
# rounded up at 40 decimals, and is itself rounded up at 15 decimals.
import sys, json, time
from fractions import Fraction as F
from math import comb
import n1lib as L

t0 = time.time()
mlow, mhigh = int(sys.argv[1]), int(sys.argv[2])
assert mhigh <= L.MTOP


def up40(x):
    return F(-((-x.numerator * 10 ** 40) // x.denominator), 10 ** 40)


def root(x, w):
    return L.root_up(up40(x), w)


def fl(x):
    return float(x)


PR = {}
for p in (5, 7):
    P = L.Prime(p)
    P.prepare()
    PR[p] = P
    w = P.w
    print('prime %d: tables done at %.1f s' % (p, time.time() - t0), flush=True)
    print('  largest S_e: at n = 4: %s = %.10f; largest S_o: at n = 1: %s' % (P.Semax, fl(P.Semax), P.Somax))
    print('  He(%d)^w = %s; Hoo(%d)^w = %s' % (2 * w, F(P.Te[2 * w], 2 ** (w * 2 * w)), 2 * w, F(P.Too[2 * w], 2 ** (w * 2 * w))))
    s4 = 4 * w
    print('  He(%d)^w = %s (the list of fours)' % (s4, F(P.Te[s4], 2 ** (w * s4))))
    print('  uniform from %d on:  K_e main %.12f  tail %.12f (n* >= %d);  K_o main %.12f  tail %.12f (n* >= %d)' % (
        L.M2, fl(root(P.KeMain, w)), fl(root(P.KeTail, w)), P.nE, fl(root(P.KoMain, w)), fl(root(P.KoTail, w)), P.nO))
    assert P.KeTail < P.KeMain and P.KoTail < P.KoMain
    for M1 in (2 * p - 2, 102, 200, 202, 400, 1000, 1002):
        print('  sup over M >= %4d:  q_e %.12f   max(q_e, q_o) %.12f' % (M1, fl(root(P.qhat_e(M1), w)), fl(root(P.qhat(M1), w))))
    # monotony of q_e(M), q_o(M) on the range computed
    for name, f, lo in (('q_e', P.qe, 2 * p), ('q_o', P.qo, 2 * p - 2)):
        ups = []
        prev = None
        for M in range(lo, L.MTOP + 1, 2):
            v = f(M)
            if prev is not None and v > prev:
                ups.append(M)
            prev = v
        print('  %s(M) rises at M = %s%s' % (name, ups[:12], ' ...' if len(ups) > 12 else ''), ' (last rise: %s)' % (ups[-1] if ups else None))
    print('  where q_e is taken: M=202: s=%s, M=400: s=%s, M=1000: s=%s;  q_o: M=200: S=%s, M=1000: S=%s' % (
        P.arge[202], P.arge[400], P.arge[1000], P.argo[200], P.argo[1000]))

# ---------------------------------------------------------------- sb's listed terms: check against its sbunix.out
for M0, want in ((100, '0.032401523481'), (400, '0.031688290806'), (2000, '0.031534524189')):
    tot = F(0)
    for pat in L.LISTED:
        sq, arg = L.u_listed(pat, M0)
        tot += root(sq, 2)
    print('sb\'s eighteen listed patterns at M0 = %d: my sum %.12f (sb: %s)' % (M0, fl(tot), want))
    assert abs(fl(tot) - float(want)) < 2e-12

# the patterns outside sb's list with N <= 33 (its 0.000278169464), formed again in floating point
import math
pats = L.patterns(33)
assert len(pats) == 1961
lump = 0.0
cnt = 0
for pat in pats:
    if pat in L.LISTED:
        continue
    cnt += 1
    wgt = L.omega(pat, L.G_of(pat))
    g = 1
    ph = 1
    for p, j in pat:
        g *= p
        ph *= p - 1
    lump += float(wgt) * math.sqrt((math.log2(1 / float(wgt)) + 1) * g / ph)
print('patterns outside the list with N <= 33: %d, my sum %.12f (sb: 0.000278169464)' % (cnt, lump))
assert cnt == 1943 and abs(lump - 0.000278169464) < 1e-11
LUMP = sum(L.LUMP_SB)
print('the three sums of sb for the patterns outside its list, rounded up: %s = %.9f' % (L.LUMP_SB, fl(LUMP)))

PP = {((5, 1),): (5, 1), ((5, 2),): (5, 5), ((5, 3),): (5, 9), ((5, 4),): (5, 13), ((7, 1),): (7, 1), ((7, 2),): (7, 7)}


def assemble(M0, mine):
    """mine: {prime power pattern: an upper bound of my term} ; returns (nu1, nu2, parts)."""
    uC = {}
    uJ = {}
    for pat in L.LISTED:
        uC[pat] = root(L.u_listed(pat, M0)[0], 2)
        if len(pat) == 2 and pat[0][0] in (5, 7):
            uJ[pat] = root(L.u_listed(pat, M0, withJ=True)[0], 2)
            assert uJ[pat] <= uC[pat]
    term = {}
    for pat in L.LISTED:
        term[pat] = min(mine[pat], uC[pat]) if pat in mine else uC[pat]
    nu1 = sum(term.values()) + LUMP
    nu2 = LUMP
    branch = {}
    for pat in L.LISTED:
        if pat in PP:
            att = [x for x in L.LISTED if len(x) == 2 and x[0] == pat[0]]
            a = sum(uC[x] for x in att)
            b = term[pat] + sum(uJ[x] for x in att)
            nu2 += max(a, b)
            branch[pat] = 'NS fails' if a > b else 'NS holds'
        elif len(pat) == 2 and pat[0][0] in (5, 7):
            assert (pat[0],) in PP
        else:
            nu2 += term[pat]
    return nu1, nu2, dict(uC=uC, uJ=uJ, term=term, branch=branch)


def name(pat):
    return '{' + ','.join('%d' % (p ** j) for p, j in pat) + '}'


# ---------------------------------------------------------------- the theorem: nu(m0)
RES = {}
for m0 in (202, 400, 1002):
    mine = {}
    info = {}
    for pat, (p, G) in PP.items():
        (lab, kw), cands = PR[p].K(G, m0)
        mine[pat] = root(kw, PR[p].w)
        info[pat] = (lab, [(a, fl(root(b, PR[p].w))) for a, b in cands])
    nu1, nu2, parts = assemble(m0, mine)
    RES[m0] = (nu1, nu2)
    print('\n=== every even m >= %d ===' % m0)
    for pat in L.LISTED:
        line = '  %-10s sb-type term %.9f' % (name(pat), fl(parts['uC'][pat]))
        if pat in mine:
            line += '   mine %.9f (%s; candidates %s)' % (fl(mine[pat]), info[pat][0], ', '.join('%s: %.3e' % t for t in info[pat][1]))
        if pat in parts['uJ']:
            line += '   with W: %.9f' % fl(parts['uJ'][pat])
        if pat in parts['branch']:
            line += '   [form 2: %s]' % parts['branch'][pat]
        print(line)
    print('  nu1(%d) = %.12f  (upper bound, exact rational %s)' % (m0, fl(nu1), nu1))
    print('  nu2(%d) = %.12f  (upper bound, exact rational %s)' % (m0, fl(nu2), nu2))
assert RES[202][0] < F(2, 100) and RES[202][1] < F(2, 100)

# ---------------------------------------------------------------- the table: each even m, the bound at this m
SA = {}
head = None
for line in open('../np-star.as-at-second-look.tsv').read().splitlines():
    cc = line.split('\t')
    if head is None:
        head = cc
        continue
    SA[int(cc[0])] = (int(cc[1]), int(cc[head.index('NP° (without Lemma J, J′)')]))
SAJ = {r['m']: r for r in json.load(open('../sa/sanum2-10-200.json'))}

rows = []
prev = None
rises = {}
out = open('n1-table-%d-%d.tsv' % (mlow, mhigh), 'w')
cols = ['m', 'nu1(m)', 'nu2(m)', 'pattern 5', 'pattern 25', 'pattern 7', 'k,kind,s of 5', '{5,7} sb-type', '{5,7} with W', 'sa NP*/C', 'sa NP°/C', 'sa Direct(5,1)/c_m']
out.write('\t'.join(cols) + '\n')
for m in range(mlow, mhigh + 1, 2):
    mine = {}
    args = {}
    for p in (5, 7):
        Gs = sorted(G for pat, (q, G) in PP.items() if q == p)
        d = PR[p].D(Gs, m)
        for pat, (q, G) in PP.items():
            if q == p:
                mine[pat] = root(d[G][0], PR[p].w)
                args[pat] = d[G][1]
    nu1, nu2, parts = assemble(m, mine)
    Z = comb(m, m // 2)
    row = dict(m=m, nu1=fl(nu1), nu2=fl(nu2), t5=fl(mine[((5, 1),)]), t25=fl(mine[((5, 2),)]), t7=fl(mine[((7, 1),)]),
               arg5=args[((5, 1),)], u57=fl(parts['uC'][((5, 1), (7, 1))]), w57=fl(parts['uJ'][((5, 1), (7, 1))]))
    if m in SA:
        row['saStar'] = fl(F(SA[m][0], Z))
        row['saCirc'] = fl(F(SA[m][1], Z))
        row['saD5'] = SAJ[m]['g5direct'] * 2 ** m / Z
        row['saD25'] = SAJ[m]['g25direct'] * 2 ** m / Z
        # against sa's numbers where both exist (both are upper bounds; neither has to be the larger)
        row['nu2_over_saStar'] = fl(nu2 * Z / SA[m][0])
        row['nu1_over_saCirc'] = fl(nu1 * Z / SA[m][1])
        row['d5_over_sa'] = row['t5'] / row['saD5']
        row['d25_over_sa'] = row['t25'] / row['saD25'] if row['saD25'] else None
    if m >= 202:
        assert nu1 <= RES[202][0] and nu2 <= RES[202][1], m
        assert mine[((5, 1),)] <= root(PR[5].K(1, 202)[0][1], 4) and mine[((5, 2),)] <= root(PR[5].K(5, 202)[0][1], 4)
    if m >= 100:
        assert nu1 < F(3281, 100000)
    for key in ('nu1', 'nu2', 't5', 't25', 't7', 'u57', 'w57'):
        if prev is not None and row[key] > prev[key] * (1 + 1e-13):
            rises.setdefault(key, []).append(m)
    prev = row
    rows.append(row)
    out.write('\t'.join(str(x) for x in [m, '%.9f' % row['nu1'], '%.9f' % row['nu2'], '%.9f' % row['t5'], '%.9f' % row['t25'], '%.9f' % row['t7'],
                                         row['arg5'], '%.9f' % row['u57'], '%.9f' % row['w57'],
                                         '%.9f' % row['saStar'] if 'saStar' in row else '', '%.9f' % row['saCirc'] if 'saCirc' in row else '',
                                         '%.9f' % row['saD5'] if 'saD5' in row else '']) + '\n')
    if m % 50 == 0 or m in (150, 202, 300, 400, 600, 1000) or (190 <= m <= 204):
        print(json.dumps(row), flush=True)
out.close()
json.dump(rows, open('n1-table-%d-%d.json' % (mlow, mhigh), 'w'))
print('rises of each column on the range (the m at which it is above its value at m - 2):', {k: (v[:10], len(v)) for k, v in rises.items()})
print('largest nu1(m), nu2(m) for m >= 202 on the range:', max((r['nu1'], r['m']) for r in rows if r['m'] >= 202), max((r['nu2'], r['m']) for r in rows if r['m'] >= 202))
sa_rows = [r for r in rows if 'saD5' in r]
if sa_rows:
    print('my pattern-5 term over sa\'s Direct(5,1,m), m = %d..%d: least %.6f at %d, largest %.6f at %d' % (
        sa_rows[0]['m'], sa_rows[-1]['m'], min((r['d5_over_sa'], r['m']) for r in sa_rows)[0], min((r['d5_over_sa'], r['m']) for r in sa_rows)[1],
        max((r['d5_over_sa'], r['m']) for r in sa_rows)[0], max((r['d5_over_sa'], r['m']) for r in sa_rows)[1]))
    print('my pattern-25 term over sa\'s Direct(5,2,m): least %.6f, largest %.6f' % (
        min(r['d25_over_sa'] for r in sa_rows if r['d25_over_sa']), max(r['d25_over_sa'] for r in sa_rows if r['d25_over_sa'])))
    print('nu1(m) over sa\'s NP°/C: least %.6f, largest %.6f; nu2(m) over sa\'s NP*/C: least %.6f, largest %.6f' % (
        min(r['nu1_over_saCirc'] for r in sa_rows), max(r['nu1_over_saCirc'] for r in sa_rows),
        min(r['nu2_over_saStar'] for r in sa_rows), max(r['nu2_over_saStar'] for r in sa_rows)))
    # the attained part of sa's sum: Direct(5,1,m) is an exact maximum that occurs for 26 <= m <= 190
    for r in sa_rows:
        if r['m'] <= 190:
            assert r['d5_over_sa'] >= 1 - 1e-9, r['m']
print('done', round(time.time() - t0, 1), 's')
