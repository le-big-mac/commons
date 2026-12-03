# third.py -- second look: the tail patterns with N = 35, 37; the examples of Remark A10 (1) by my counter;
# Remark A10 (2) and Proposition A7 (0) against fresh counts (d = pq with NSB at a prime).
import sys, re, time, random, ast
from itertools import combinations, product
from fractions import Fraction as Fr
from mycount import *

t0 = time.time()
# ------------------------------------------------------------------ (a) patterns with N(d*) = 35, 37 (primes >= 5)
def primes_upto(n): return [p for p in range(5, n + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
def patterns_with_N(N):
    out = {}
    for P in primes_upto(N):
        G = N - P + 1
        if G < 1: continue
        small = [p for p in primes_upto(P - 1)]
        def ranks(p): return [j for j in range(1, 60) if 1 + (j - 1) * (p - 1) <= G]
        rP = ranks(P)
        # every subset of the smaller primes with ranks within G; the maximum must be G
        opts = [[None] + ranks(p) for p in small]
        cnt = 0; cnt1 = 0; cnt2 = 0; cnt3 = 0
        def rec(i, mx, npr):
            nonlocal cnt, cnt1, cnt2, cnt3
            if i == len(small):
                for j in rP:
                    if max(mx, 1 + (j - 1) * (P - 1)) == G:
                        cnt += 1
                        if npr == 0: cnt1 += 1
                        elif npr == 1: cnt2 += 1
                        else: cnt3 += 1
                return
            rec(i + 1, mx, npr)
            for j in opts[i][1:]:
                rec(i + 1, max(mx, 1 + (j - 1) * (small[i] - 1)), npr + 1)
        rec(0, 1, 0)
        if cnt:
            least = 2 * (G - 1) + P
            out[P] = (G, cnt, cnt1, cnt2, cnt3, least, least + (least % 2))
    return out
for N in (35, 37):
    o = patterns_with_N(N)
    print('patterns without 3 with N(d*) = %d: %d in all' % (N, sum(v[1] for v in o.values())))
    for P in sorted(o):
        G, cnt, c1, c2, c3, least, leven = o[P]
        print('   largest prime %2d, G = %2d: %6d patterns (one prime %d, two primes %d, three or more %d); 2(G-1)+P = %d, least even m = %d' % (P, G, cnt, c1, c2, c3, least, leven))
# for N(d*) >= 39 nothing is to count: 2(G-1)+P >= G+P-1 = N(d*) >= 39.  For N = 35, 37 the least value over the lists above:
mn = min((v[5], N, P, v[0]) for N in (35, 37) for P, v in patterns_with_N(N).items())
print('least 2(G-1)+P over the patterns without 3 with N(d*) = 35 or 37: %d (N = %d, P = %d, G = %d); for N(d*) >= 39 it is at least N(d*)' % mn)
assert mn[0] == 37
sys.stdout.flush()

# ------------------------------------------------------------------ (b) the examples of Remark A10 (1)
line = open('../referee-saa/twoleast.out').read().split('\n')[0]
lst = ast.literal_eval(line[line.index('['):])
res = [b for b, s in lst]; sg = [s for b, s in lst]
assert len(set(res)) == len(res)
print('referee saa\'s example: %d different elements of Z_385, sum of the signs %d' % (len(res), sum(sg)))
bad = []
for d in divisors(385):
    if d == 1:
        if sum(sg) == 0: bad.append(1)
        continue
    v = sum(s * zvec(b, d) for b, s in lst)
    if not v.any(): bad.append(d)
print('   bad at exactly:', bad, ' least divisors:', [d for d in bad if not any(e in bad for e in divisors(d) if e < d)])
fl_ = [d for d in divisors(385) if d > 1 and structure(385, sorted(res), [1] * len(res), d)['fully_live']]
print('   fully live divisors > 1 of this multiset:', fl_)
for d in (5, 77):
    print('   d = %d:' % d, structure(385, sorted(res), [1] * len(res), d))
lst35 = [(b, 1) for b in range(35)]
bad = [d for d in divisors(35) if d > 1 and not sum(s * zvec(b, d) for b, s in lst35).any()]
print('Z_35, every residue once, all signs +: sum %d, bad at exactly %s' % (35, bad)); sys.stdout.flush()

# ------------------------------------------------------------------ (c) A10 (2), A7 (0): fresh counts
src = open('fam.py').read()
part = src[src.index('# relation generator'):src.index('B = float')]
rnd = random.Random(31)
exec(part)
stat = {}
tot = 0; fl_checked = 0; nd_checked = 0
seen = set()
def run(gen, budget, label, mmax=22):
    global tot, fl_checked, nd_checked
    ts = time.time(); c = 0
    while time.time() - ts < budget:
        x = gen()
        if x is None: continue
        n, ms = x
        for ms2 in (ms, perturb(ms, n) if rnd.random() < 0.3 else None):
            if ms2 is None: continue
            resi = sorted(ms2); mu = [ms2[b] for b in resi]; m = sum(mu)
            key = (n, tuple(resi), tuple(mu))
            st = 1
            for z in mu: st *= z + 1
            if key in seen or m % 2 or m < 10 or m > mmax or st > 2 ** 21: continue
            seen.add(key)
            Np, out = counts(n, resi, mu); tot += 1; c += 1
            for d in divisors(n):
                if d == 1: continue
                info = structure(n, resi, mu, d)
                if not info['fully_live']:
                    assert out[d][1] == 0
                    continue
                fl_checked += 1
                assert info['k'] >= info['G'], ('k < G', n, resi, mu, d)
                nd = out[d][1]
                if nd == 0: continue
                nd_checked += 1
                assert m >= 2 * (info['k'] - 1) + info['P'] and info['N'] <= m, ('A7 (0)', n, resi, mu, d)
                f = factor(d)
                if len(f) == 2 and all(a == 1 for a in f.values()):
                    p, q = sorted(f)
                    s = stat.setdefault((p, q), {'with signing': 0, 'NSB at p or q': 0, 'sizes with NSB': {}, 'below 2(p+q)-4 with NSB': 0})
                    s['with signing'] += 1
                    if info['NSB'][p] or info['NSB'][q]:
                        s['NSB at p or q'] += 1
                        s['sizes with NSB'][m] = s['sizes with NSB'].get(m, 0) + 1
                        if m < 2 * (p + q) - 4: s['below 2(p+q)-4 with NSB'] += 1
    print('  %s: %d multisets, t = %.0f s' % (label, c, time.time() - t0), flush=True)
def doubled35():
    """every residue twice or four times: classes modulo 5 and modulo 7 even"""
    m = rnd.choice([20, 22]); pl = relation_places(5, 7, m // 2)
    if pl is None: return None
    ms = {crt(i, x, 5, 7): 2 * a for (i, x), a in pl.items()}
    cur = sum(ms.values())
    while cur < m:
        b = rnd.choice(sorted(ms)) if rnd.random() < 0.6 else rnd.randrange(35)
        ms[b] = ms.get(b, 0) + 2; cur += 2
    return 35, ms
SC = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
run(gen_two(5, 7), 40 * SC, 'Z_35 relations')
run(gen_ns(5, 7), 35 * SC, 'Z_35, classes modulo 5 even')
run(gen_ns(7, 5), 25 * SC, 'Z_35, classes modulo 7 even')
run(doubled35, 20 * SC, 'Z_35 doubled relations, 20 and 22 elements')
run(gen_two(5, 11), 15 * SC, 'Z_55 relations')
run(gen_two(5, 13), 10 * SC, 'Z_65 relations')
run(gen_two(7, 11), 10 * SC, 'Z_77 relations')
run(gen_lift(5, 7, 5), 20 * SC, 'Z_175 cells with relations')
print('multisets counted:', tot, '; fully live divisors with k >= G asserted:', fl_checked, '; of them with a signing, m >= 2(k-1)+P and N(d*) <= m asserted:', nd_checked)
for k in sorted(stat):
    p, q = k; print('d = pq, (p, q) =', k, ' 2(p+q)-4 =', 2 * (p + q) - 4, stat[k])
print('total time %.0f s' % (time.time() - t0))
