"""Reader, second look: ceilings.json (the author's) against my own gathering, for every m of the new grid.
Psi and Psi_e are computed HERE from the third text's definitions with my own counting code, in exact fractions for
every m (no floating-point loop, no tail term: for a given m only the e with need(e) <= m enter, and all are counted).
Also: T2 as the first text of section 18 continued it in floating point to m = 110 (two_T2_float_110.out), which
the author leaves out (the text's own table ends at 46), and the statements over ranges."""
import re, json, math
from fractions import Fraction as Fr
from math import comb, sqrt
E = '/home/agent3/lean/lift-check/even/'
A = {int(k): v for k, v in json.load(open('/home/agent3/signspicture/ceilings.json')).items()}
GRID = sorted(A)
def cst(r): return Fr(1, 2) if r <= 0 else Fr(comb(r, r // 2), 2 ** r)
def odd_primes(n): return [p for p in range(3, n + 1, 2) if all(p % d for d in range(3, int(p ** 0.5) + 1, 2))]
def my_psi(m, parity=False):
    P = odd_primes(m); t = cst(m) if m % 2 == 0 else Fr(0)
    for q in P:
        below = [p for p in P if p < q]
        def upto(s):               # number of e with largest prime q and s(e) <= s
            if s < 0: return 0
            r = 1 + s // (q - 1)
            for p in below: r *= 2 + s // (p - 1)
            return r
        s = 0
        while q + 2 * s <= m:
            g = upto(s) - upto(s - 2); pp = 1 if s % (q - 1) == 0 else 0; nc = g - pp; k = s + q - 1
            if pp:
                if parity and m % 2 == 0:
                    E1 = Fr(3, 4) * Fr(1, 2 ** (k - 1)) * cst(m - 2 * k) if m >= 2 * k + 2 else Fr(0)
                    E2 = Fr(1, 2 ** (k + q - 3)) * cst(m - 2 * k - 2 * q + 6)
                    t += max(E1, E2)
                else: t += Fr(1, 2 ** (k - 1)) * cst(m - 2 * k + 2)
            if nc and not (s == 0 and m < q + 1): t += Fr(nc, 2 ** k) * cst(m - 2 * k)      # kappa+ = k + 1
            s += 2
    return t
src = open('/home/agent3/signspicture/data.py').read()
def typed(name):
    body = re.search(name + r' = \{(.*?)\}', src, re.S).group(1)
    return {int(a): Fr(int(b), int(c)) for a, b, c in re.findall(r'(\d+): F\((\d+), (\d+)\)', body)}
EXACT, REMARK3 = typed('EXACT'), typed('REMARK3')
b = {}
for ln in open(E + 'quarter/one/table.out'):
    mt = re.match(r'\s*m =\s*(\d+)\s+tbar =.*\bb =\s*(\d+)/(\d+) =', ln)
    if mt: b[int(mt.group(1))] = Fr(int(mt.group(2)), int(mt.group(3)))
T2 = {}
for ln in open(E + 'quarter/two/result.md'):
    if ln.startswith('|') and re.match(r'\|\s*\d*\s*\|', ln):
        c = [x.strip() for x in ln.strip().strip('|').split('|')]
        if len(c) == 11:
            if c[0]: T2[int(c[0])] = Fr(c[4])
            for i, j in ((6, 7), (9, 10)):
                if c[i]: T2[int(c[i])] = Fr(c[j]) + Fr(1, 10 ** 6)
T2f = {}
for ln in open(E + 'root/one/two_T2_float_110.out'):
    c = [x.strip() for x in ln.split('|')]
    if c[0].isdigit(): T2f[int(c[0])] = float(c[4])
def printed(path, name):
    out = {}
    for ln in open(E + path):
        mm = re.match(r'm = *(\d+) .*?' + re.escape(name) + r'\(m\) = ([0-9.]+)', ln)
        if mm: out[int(mm.group(1))] = float(mm.group(2)) + 1e-6
    return out
BE = printed('root/one/even_3000.out', 'B_E'); B3 = printed('root/one/mixed_400.out', 'B3'); B = printed('root/one/sup_3000.out', 'B')
print('T2 table agrees with the float run on 3..46 to 1.5e-6:', all(abs(float(T2[m]) - T2f[m]) < 1.5e-6 for m in range(3, 47)), '| T2 float run goes to m =', max(T2f))
diffs = 0; above = 0; below = 0; names = 0; t2low = []
print('m | author x sqrt(m) | mine x sqrt(m) (source) | T2 continued in floating point x sqrt(m), where lower')
for m in GRID:
    s = sqrt(m); c = {}
    if m in EXACT: c['exact'] = float(EXACT[m])
    else:
        if m in b: c['section 17, first text'] = float(b[m])
        if m in REMARK3: c['section 17, third text (a remark'] = float(REMARK3[m])
        if m in T2: c['section 17, second text'] = float(T2[m])
        c['section 18, third text (its sum for this number of marks'] = float(my_psi(m))
        if m % 2 == 0: c['section 18, third text (its sum for even numbers of marks'] = float(my_psi(m, parity=True))
        if m % 2 == 0 and m in BE: c['section 18, first text (its sum for even numbers of marks'] = BE[m]
        if m in B3 and ((m % 2 == 0 and 48 <= m <= 400) or (m % 2 and m >= 47)): c['section 18, first text (its sum with the powers of 3 apart'] = B3[m]
        if m in B: c['section 18, first text (its sum,'] = B[m]
        c['section 18: at most 1.56'] = 1.56 / s
        if m % 2: c['section 18: below 1'] = 1 / s
    k = min(c, key=c.get); mine = c[k]; av, afr, asrc = A[m]
    flag = ''
    if abs(av - mine) > 2e-9:
        diffs += 1
        if av > mine: above += 1; flag = ' AUTHOR ABOVE MINE by %.2e' % (av - mine)
        else: below += 1; flag = ' AUTHOR BELOW MINE by %.2e' % (mine - av)
    if not asrc.startswith(k) and not (k == 'exact' and asrc == 'exact'):
        # same value from two sources?
        alt = [kk for kk, v in c.items() if abs(v - mine) < 2e-9 and asrc.startswith(kk)]
        if not alt: names += 1; flag += ' SOURCE NAMED DIFFERENTLY: author %r, mine %r' % (asrc, k)
    if afr is not None and abs(float(Fr(afr)) - av) > 1e-15: flag += ' FRACTION AND VALUE DIFFER'
    t2 = ''
    if m in T2f and m > 46 and T2f[m] + 1e-6 < av: t2 = '%.4f' % ((T2f[m] + 1e-6) * s); t2low.append(m)
    print('%4d | %.4f | %.4f (%s) | %s%s' % (m, av * s, mine * s, k, t2, flag))
print('grid numbers:', len(GRID), '; values differing by more than 2e-9:', diffs, '(author above mine:', above, ', below:', below, '); sources named differently:', names)
print('grid numbers beyond 46 where the floating-point continuation of T2 is lower than the author\'s ceiling:', t2low)
# statements over ranges
print('statements over ranges: third text, odd 163..3000 at most 0.8194: author\'s odd values there:', [(m, round(A[m][0] * sqrt(m), 4)) for m in GRID if m % 2 and m >= 163])
print('first text, even 400 < m <= 3000 at most 1.316; [1000, 3000] at most 1.286502 at 1000; [112, 3000] at most 1.406726: author\'s even values from 112:', [(m, round(A[m][0] * sqrt(m), 4)) for m in GRID if m % 2 == 0 and m >= 112])
print('Psi exact against the float loop of the text at odd m beyond 161 (mine exact x sqrt(m)):', [(m, '%.6f' % (float(my_psi(m)) * sqrt(m))) for m in (163, 199, 999)])
