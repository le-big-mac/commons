# second.py -- second look: the rows of Theorem B formed again with MY tables for the prime power terms
# (mydirect.py for p = 5 in both readings of X_5; for p >= 7 the lists X_p, A_p of salib.cell_tables, which
# are compared here with my own enumeration for R <= RCMP, and my own recursion for V, Pi, Pi°) and with the
# AUTHOR'S functions for the terms with two primes and with three primes (salib.two_prime_term,
# salib.many_prime_term, salib.patterns_upto).  The sum (Theorem A) is put together here from its words.
# Usage: second.py MHIGH RCMP
import sys, time, importlib.util
from math import comb
from fractions import Fraction as F
import mydirect as my

t0 = time.time()
MHIGH = int(sys.argv[1])
RCMP = int(sys.argv[2])
SA = '/home/agent3/lean/lift-check/even/below/sa/'
spec = importlib.util.spec_from_file_location('salib', SA + 'salib.py')
salib = importlib.util.module_from_spec(spec)
spec.loader.exec_module(salib)


def tables(Xl, Al, mmax):
    """my recursion: D[k][n] = max(V_k(n), Pi°_k(n)) from the lists X(R), A(R)"""
    kmax = mmax // 2
    Pi = [[0] * (mmax + 1) for _ in range(kmax + 1)]
    V = [[0] * (mmax + 1) for _ in range(kmax + 1)]
    Po = [[[0] * (mmax + 1) for _ in range(kmax + 1)] for _ in range(3)]   # at least s odd cells
    Pi[0][0] = 1
    Po[0][0][0] = 1
    for k in range(1, kmax + 1):
        for n in range(2 * k, mmax + 1):
            for R in range(2, n - 2 * (k - 1) + 1):
                a = Al[R]
                if not a:
                    continue
                rest = n - R
                if R % 2 == 0:
                    y = a * Pi[k - 1][rest]
                    if y > Pi[k][n]:
                        Pi[k][n] = y
                    if k == 1:
                        y = Xl[R] if rest == 0 else 0
                    else:
                        y = Xl[R] * Pi[k - 1][rest] + a * V[k - 1][rest]
                    if y > V[k][n]:
                        V[k][n] = y
                for s in range(3):
                    need = max(0, s - (R % 2))
                    y = a * Po[need][k - 1][rest]
                    if y > Po[s][k][n]:
                        Po[s][k][n] = y
    return [[max(V[k][n], Po[2][k][n]) for n in range(mmax + 1)] for k in range(kmax + 1)]


pats = salib.patterns_upto(33)
pp = [x for x in pats if len(x) == 1]
p2 = [x for x in pats if len(x) == 2]
p3 = [x for x in pats if len(x) >= 3]
print('patterns without 3 with N <= 33 (salib):', len(pp), len(p2), len(p3))
primes = sorted(set(x[0][0] for x in pp))
print('primes of the prime power patterns:', primes)

D = {}
D5sum = None
ncmp = 0
for p in primes:
    if p == 5:
        Xex = [0] * (MHIGH + 1)
        Xsum = [0] * (MHIGH + 1)
        Al = [0] * (MHIGH + 1)
        for R in range(2, MHIGH + 1):
            Al[R] = my.A(5, R)
            if R >= 5:
                fc = my.full_cell(5, R)
                Xsum[R] = fc[0]
                Xex[R] = fc[1][0]
                assert Xsum[R] >= Xex[R]
        D[5] = tables(Xex, Al, MHIGH)
        D5sum = tables(Xsum, Al, MHIGH)
    else:
        Xl, Al = salib.cell_tables(p, MHIGH)
        for R in range(2, min(RCMP, MHIGH) + 1):
            ncmp += 1
            assert my.A(p, R) == Al[R], (p, R)
            if R % 2 == 0:
                assert my.X(p, R) == Xl[R], (p, R)
        D[p] = tables(Xl, Al, MHIGH)
    print('tables for p = %d at %.1f s' % (p, time.time() - t0), flush=True)
print('X_p, A_p of salib against my enumeration, p >= 7, R <= %d: %d values of R, all equal (asserted)' % (RCMP, ncmp))

rows = [l.rstrip('\n').split('\t') for l in open(SA + 'np-star.tsv')]
head = rows[0]
tsv = {int(r[0]): r for r in rows[1:]}
c_np, c_no, c_share, c_other = 1, 18, 22, 23
print('tsv columns used:', head[c_np], '|', head[c_no], '|', head[c_share], '|', head[c_other])

out = {}
diffs = dict(np=0, no=0, share=0, other=0)
for m in range(10, MHIGH + 1, 2):
    two = 2 ** m
    tot = F(0)
    tot0 = F(0)
    toto = F(0)
    ppsum = F(0)
    ppin = F(0)        # the Direct terms that are summands of U(m) (their group on the branch "NS holds")
    fails_branch = []
    for (p, j), in pp:
        if salib.N_of(((p, j),)) > m:
            continue
        G = 1 + (j - 1) * (p - 1)
        dv = max([D[p][k][m] for k in range(G, m // 2 + 1)], default=0)
        direct = F(dv, two)
        if p == 5:
            dvo = max([D5sum[k][m] for k in range(G, m // 2 + 1)], default=0)
            directo = F(dvo, two)
        else:
            directo = direct
        att = [x for x in p2 if x[0] == (p, j) and salib.N_of(x) <= m]
        sC = sum((salib.two_prime_term(x, m, 'C')[0] for x in att), F(0))
        sJ = sum((salib.two_prime_term(x, m, 'J')[0] for x in att), F(0))
        assert sJ <= sC
        tot += max(sC, direct + sJ)
        toto += max(sC, directo + sJ)
        tot0 += direct + sC
        ppsum += direct
        if direct + sJ >= sC:
            ppin += direct
        elif direct > 0:
            fails_branch.append((p, j))
    s3 = sum((salib.many_prime_term(x, m) for x in p3 if salib.N_of(x) <= m), F(0))
    tail = salib.TAIL / 2 if m >= 38 else F(0)
    U = tot + s3 + tail
    U0 = tot0 + s3 + tail
    Uo = toto + s3 + tail
    NP = 2 * ((U * two) // 2)
    NP0 = 2 * ((U0 * two) // 2)
    NPo = 2 * ((Uo * two) // 2)
    Z = comb(m, m // 2)
    need = min(F(34766, 10 ** 7) * two, F(35, 1000) * Z)
    out[m] = dict(NP=NP, NP0=NP0, NPo=NPo, share=ppsum / U, sharein=ppin / U, need=need, U=U,
                  d51=F(max(D[5][k][m] for k in range(1, m // 2 + 1)), two), fb=fails_branch)
    r = tsv[m]
    diffs['np'] += (int(r[c_np]) != NP)
    diffs['no'] += (int(r[c_no]) != NP0)
    diffs['other'] += (int(r[c_other]) != NPo)
    diffs['share'] += (abs(float(r[c_share]) - float(ppsum / U)) > 5.1e-5)
    if m in (26, 28, 36, 38, 40) or m % 50 == 0:
        print('m = %d: NP* %d  NP° %d  NP* with X_5 as sum of maxima %d  prime power share %.4f  at %.1f s'
              % (m, NP, NP0, NPo, float(ppsum / U), time.time() - t0), flush=True)

ms = sorted(out)
print('rows compared with np-star.tsv:', len(ms), ' differences: NP*', diffs['np'], ' NP°', diffs['no'],
      ' NP* with X_5 as a sum of maxima', diffs['other'], ' prime power share (four decimals)', diffs['share'])
assert diffs == dict(np=0, no=0, share=0, other=0)
r26 = [m for m in ms if 26 <= m <= 200]
# Theorem B (a), (b)
assert all(out[m]['NP'] < out[m]['need'] for m in r26)
assert out[26]['NP0'] > F(34766, 10 ** 7) * 2 ** 26
assert all(out[m]['NP0'] < out[m]['need'] for m in r26 if m >= 28)
print('asserted: NP* < both numbers of (S1) for every even m from 26 to %d; NP° above 0.0034766*2^26 at 26 and below both from 28 to %d' % (max(ms), max(ms)))
print('NP°(26) = %d, quotient by 0.0034766*2^26: %.4f; NP°(28) = %d: %.4f; NP°(40) = %d: %.4f'
      % (out[26]['NP0'], float(out[26]['NP0'] / (F(34766, 10 ** 7) * 2 ** 26)), out[28]['NP0'], float(out[28]['NP0'] / out[28]['need']),
         out[40]['NP0'], float(out[40]['NP0'] / out[40]['need'])))
q = [(F(out[m]['NP0'], out[m]['NP']), m) for m in r26]
print('NP° over NP*, even m from 26: least %.4f at %d, largest %.4f at %d' % (float(min(q)[0]), min(q)[1], float(max(q)[0]), max(q)[1]))
# the other reading of X_5
same = [m for m in ms if out[m]['NPo'] == out[m]['NP']]
larger = [m for m in ms if out[m]['NPo'] > out[m]['NP']]
assert not [m for m in ms if out[m]['NPo'] < out[m]['NP']]
print('X_5 as a sum of maxima: same number at m =', same, '; larger at', len(larger), 'sizes, from', min(larger), 'to', max(larger))
qo = [(F(out[m]['NPo'], out[m]['NP']), m) for m in ms]
print('  largest quotient %.5f at m = %d' % (float(max(qo)[0]), max(qo)[1]))
assert all(out[m]['NPo'] < out[m]['need'] for m in r26)
print('  asserted: still below both numbers of (S1) for every even m from 26 to %d' % max(ms))
print('  at 28:', out[28]['NPo'], ' at 40:', out[40]['NPo'] if 40 in out else None)
assert out[28]['NPo'] == 550124 and out[40]['NPo'] == 1777589624
# the percentages
sh = [(out[m]['share'], m) for m in r26]
print('prime power terms, sum of Direct over U(m), even m from 26: least %.4f at %d, largest %.4f at %d; at 26: %.4f'
      % (float(min(sh)[0]), min(sh)[1], float(max(sh)[0]), max(sh)[1], float(out[26]['share'])))
print('Direct(5,1,26) over U(26): %.4f   (2^26 U(26) = %.1f)' % (float(out[26]['d51'] / out[26]['U']), float(out[26]['U'] * 2 ** 26)))
fb = [(m, out[m]['fb']) for m in ms if out[m]['fb']]
print('sizes at which a group with Direct > 0 is on the branch "NS fails" (its Direct is then no summand of U):',
      [(m, f) for m, f in fb if m >= 26][:40], ' ; below 26:', [(m, f) for m, f in fb if m < 26])
grp = {}
for m, f in fb:
    if m >= 26:
        for key in f:
            grp.setdefault(key, []).append(m)
print('by group (p, j): number of even sizes from 26 on at which it has Direct > 0 and stands on the branch "NS fails", first and last such size:')
for key in sorted(grp):
    print('   ', key, len(grp[key]), min(grp[key]), max(grp[key]))
print('even sizes from 26 to %d with at least one such group: %d of %d; without any: %s'
      % (max(ms), len([m for m, f in fb if m >= 26]), len(r26), [m for m in r26 if not out[m]['fb']]))
gap = [(out[m]['share'] - out[m]['sharein'], m) for m in r26]
print('largest difference between the two shares: %.4f at m = %d' % (float(max(gap)[0]), max(gap)[1]))
qo7 = max(qo)
print('largest quotient of the other reading of X_5, more digits: %.7f at m = %d' % (float(qo7[0]), qo7[1]))
shin = [(out[m]['sharein'], m) for m in r26]
print('share of U(m) carried by the Direct terms that ARE summands: least %.4f at %d, largest %.4f at %d'
      % (float(min(shin)[0]), min(shin)[1], float(max(shin)[0]), max(shin)[1]))
print('done %.1f s' % (time.time() - t0))
