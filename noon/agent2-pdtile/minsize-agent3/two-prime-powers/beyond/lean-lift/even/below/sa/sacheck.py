# sacheck.py -- side numbers quoted in result.md (exact fractions; printed as decimals)
import re, json
from fractions import Fraction as F
from math import comb
import salib as L

pats = L.patterns_upto(33)

# 1. the lead's arithmetic: the class and the weights alone
def leadsum(m, allk):
    tot = F(0)
    for pat in pats:
        if L.N_of(pat) > m:
            continue
        G = L.G_of(pat)
        g = 1
        for p, j in pat:
            g *= p
        best = F(0)
        ks = range(G, G + 12) if allk else [G]
        for k in ks:
            if len(pat) == 1:
                (p, j), = pat
                if pat == ((5, 1),) and k == 1:
                    w = F(257, 32768)
                elif pat == ((7, 1),) and k == 1:
                    w = L.H6
                else:
                    w = F(1, 2 ** (k - 1) * 4 ** (p - 2))
            elif len(pat) == 2:
                (p, jp), (q, jq) = pat
                w = min(F(1, 2 ** L.Emin(pat, k)), L.W_J(p, q, k))
            else:
                w = F(1, 2 ** L.Emin(pat, k))
            v = w * L.c(-(-m // min(k * g, m)))
            best = max(best, v)
        tot += best
    if m >= 36:
        tot += L.TAIL / 2
    return tot

for m in (26, 40, 60, 200):
    a, b = leadsum(m, False), leadsum(m, True)
    Z = F(comb(m, m // 2), 2 ** m)
    print('lead, class and weights alone, m = %d: least number of cells only %.6f (%.5f of C), every number of cells %.6f (%.5f of C); 0.0034766 and 0.035*C/2^m = %.6f' % (m, float(a), float(a / Z), float(b), float(b / Z), float(F(35, 1000) * Z)))
print('pattern 5 with two cells by the class alone at m = 40: c_4/128 =', float(L.c(4) / 128))
print('Lemma C for {5,7} with the class alone: c_2/256 =', float(L.c(2) / 256))

# 2. the tail between 35 and 61 by root/one's product formula (all patterns, the prime 3 included)
def J(q, g):
    return 1 + (g - 1) // (q - 1) if g >= 1 else 0
def cnt_upto(P, g):
    if g < 1:
        return 0
    v = J(P, g)
    for q in L.primes_upto(P - 1):
        if q >= 3:
            v *= 1 + J(q, g)
    return v
tail = F(0)
cnts = {}
for N in range(3, 62, 2):
    cN = 0
    for P in L.primes_upto(N):
        if P < 3:
            continue
        g = N - P + 1
        cN += cnt_upto(P, g) - cnt_upto(P, g - 2)
    cnts[N] = cN
    if N >= 35:
        tail += F(cN, 2 ** (N - 2))
print('cnt(N), N = 3..21:', [cnts[N] for N in range(3, 22, 2)], '(root/one: 1, 3, 6, 8, 17, 47, 42, 97, 218, 260)')
print('sum over 35 <= N <= 61 of cnt(N) 2^-(N-2) = %.3e (kconst/one: 2.4e-6)' % float(tail))

# 3. the exact one-cell term of 5 against the planner's five1.out
txt = open('/home/agent3/lean/lift-check/even/below/plan/five1.out').read()
ok = 0
bad = []
for mm, val, lst in re.findall(r'm=\s*(\d+)\s+five classes: largest ([0-9.]+) at \(([0-9, ]+)\)', txt):
    m = int(mm)
    v, at = L.x_exact(5, m)
    mine = '%.5f' % float(F(v, comb(m, m // 2)))
    theirs = tuple(sorted(int(x) for x in lst.split(',')))
    if mine == val and tuple(sorted(at)) == theirs:
        ok += 1
    else:
        bad.append((m, mine, val, at, theirs))
print('five1.out: lines read', ok + len(bad), 'equal in value (five places) and in the list:', ok, 'different:', bad[:6])

# 4. Direct(5,1,m) is the exact one-cell maximum for which m
rows = json.load(open('sanum-10-200.json'))
print('m >= 26 with Direct(5,1,m) above the exact one-cell maximum:', [(r['m'], r['g5direct'] / r['x5']) for r in rows if r['m'] >= 26 and r['g5direct'] > r['x5']][:8])
print('one-cell maximum of 5 at the list:', [(r['m'], r['x5at']) for r in rows if r['m'] in (26, 28, 30, 32, 34, 36, 38, 40, 50, 60, 80)])
