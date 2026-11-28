"""Tests of ShareS (sign_count) and ShareT (rel_root_one, rel_largest).  Exact integers."""
import sys, os, itertools, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from share_lib import rel
def subsets(xs):
    for k in range(len(xs) + 1):
        for c in itertools.combinations(xs, k): yield set(c)
def sval_plus(P, T): return sum(p if p in P else -p for p in T)
# sign_count: every pair of subsets of a few ground sets (with 0, with even numbers, with relations)
for ground in ([3, 5, 7, 9], [0, 1, 2, 3], [1, 2, 3, 4, 5], [3, 5, 7, 9, 11, 13], [2, 4, 6, 8, 10]):
    c = bad = pos = 0
    subs = list(subsets(ground))
    for T in subs:
        for T2 in subs:
            Y = sorted(T | T2); M = sorted(T ^ T2)
            n = sum(1 for P in subsets(Y) if sval_plus(P, T) == sval_plus(P, T2))
            c += 1; bad += n != 2 ** (len(Y) - len(M)) * rel(M); pos += (n > 0 and T != T2)
    print('sign_count on the subsets of', ground, ':', c, 'pairs (T, T\'), failures:', bad, '; pairs of different sets with a positive count:', pos)
# rel_root_one: every R of three odd numbers below 30, every odd o below 80 outside R
c = bad = two = 0
for R in itertools.combinations(range(1, 30, 2), 3):
    Ds = list(subsets(R))
    for o in range(1, 80, 2):
        if o in R: continue
        v = sum(rel(sorted(D | {o})) for D in Ds); c += 1; bad += v > 2; two += v == 2
print('rel_root_one: R = 3 odd numbers below 30, o odd below 80 outside R:', c, 'cases, sum > 2:', bad, '; sum = 2:', two)
# without "o not in R" it fails:
R = (3, 5, 7); print('  (o in R, R = {3,5,7}, o = 3: sum =', sum(rel(sorted(D | {3})) for D in subsets(R)), ': the hypothesis hoR', 'is needed' if sum(rel(sorted(D | {3})) for D in subsets(R)) > 2 else 'is not needed here', ')')
# rel_largest: random sets of positive numbers (R and Om may meet; Wm outside both)
random.seed(4); c = bad = 0; ratio = 0.0; eqc = 0
for _ in range(4000):
    top = random.choice((8, 12, 20))
    R = set(random.sample(range(0, top), random.randint(0, 3)))
    Om = set(random.sample(range(0, top), random.randint(0, 4)))
    cand = [x for x in range(1, top + 15) if x not in R and x not in Om]
    Wm = set(random.sample(cand, random.randint(0, min(6, len(cand)))))
    v = sum(rel(sorted(D | Om | {o})) for o in Wm for D in subsets(sorted(R)))
    b = 3 ** len(R) * 2 ** len(Om); c += 1; bad += v > b; ratio = max(ratio, v / b); eqc += v == b
print('rel_largest:', c, 'random cases (numbers from 0 on in R and Om, positive in Wm), failures:', bad, '; largest sum/bound:', ratio, '; equalities:', eqc)
# with 0 allowed in Wm it fails:
v = sum(rel(sorted(D | set() | {o})) for o in {0} for D in subsets([]))
print('  (Wm = {0}, R = Om = {}: sum =', v, '> bound 1: the hypothesis h0 is needed)')
