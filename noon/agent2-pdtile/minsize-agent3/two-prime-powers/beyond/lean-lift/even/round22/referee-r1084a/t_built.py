# Built classes in every order of their levels: Lemma A108 case by case (the cases that random families rarely meet).
# usage: t_built.py K SECONDS      (levels 1..K; modulus 3^K * 35)
import sys, time, itertools
from rf_lib import *
import t_cases as T

def tmpl_Y(name, j, a, b):
    if name == '422':  return [({j: 0}, 0, 0)] * 4 + [({j: 1}, 0, 0)] * 2 + [({j: 2}, 0, 0)] * 2
    if name == '422o': return [({j: 0}, 0, 1)] * 3 + [({j: 0}, 1, 0)] + [({j: 1}, 0, 0), ({j: 1}, 1, 1)] + [({j: 2}, 0, 1), ({j: 2}, 1, 0)]
    if name == '62a':  return [({j: 0, a: t}, 0, 0) for t in (0, 0, 1, 1, 2, 2)] + [({j: 1}, 0, 0)] * 2
    if name == '62b':  return [({j: 0, a: 0, b: t}, 0, 0) for t in range(3)] + [({j: 0, a: 1, b: t}, 0, 0) for t in range(3)] + [({j: 1}, 0, 0)] * 2
    if name == '53a':  return [({j: 0, a: t}, 0, 0) for t in (0, 0, 0, 1, 2)] + [({j: 1, a: t}, 0, 0) for t in range(3)]
    if name == '53b':  return [({j: 0}, r, 0) for r in range(5)] + [({j: 1, a: t}, 0, 0) for t in range(3)]
    if name == '611':  return [({j: 0}, r, 0) for r in (1, 2, 3, 4, 0, 0)] + [({j: 1}, 0, 0), ({j: 2}, 0, 0)]
    if name == '611b': return [({j: 0}, 0, r) for r in range(6)] + [({j: 1}, 0, 6), ({j: 2}, 0, 6)]
    if name == '431':  return [({j: 0}, r, 0) for r in (1, 2, 3, 4)] + [({j: 1}, r, 0) for r in (0, 1, 1)] + [({j: 2}, 0, 0)]
    if name == '332':  return [({j: 0, a: t}, t, 0) for t in range(3)] + [({j: 1, a: t}, t, 0) for t in range(3)] + [({j: 2}, 3, 0), ({j: 2}, 4, 0)]
YN = ['422', '422o', '62a', '62b', '53a', '53b', '611', '611b', '431', '332']

def tmpl_X(name, j, a, b):
    if name == '622a': return [{j: 0, a: t} for t in (0, 0, 1, 1, 2, 2)] + [{j: 1}] * 2 + [{j: 2}] * 2
    if name == '622b': return [{j: 0, a: 0, b: t} for t in range(3)] + [{j: 0, a: 1, b: t} for t in range(3)] + [{j: 1}] * 2 + [{j: 2}] * 2
    if name == '622c': return [{j: 0}] * 6 + [{j: 1}] * 2 + [{j: 2}] * 2
    if name == '442':  return [{j: 0}] * 4 + [{j: 1}] * 4 + [{j: 2}] * 2
    if name == '82':   return [{j: 0, a: 0}] * 4 + [{j: 0, a: 1}] * 2 + [{j: 0, a: 2}] * 2 + [{j: 1}] * 2
    if name == '82c':  return [{j: 0}] * 8 + [{j: 1}] * 2
    if name == '64':   return [{j: 0, a: t} for t in (0, 0, 1, 1, 2, 2)] + [{j: 1}] * 4
    if name == '73':   return [{j: 0}] * 7 + [{j: 1, a: t} for t in range(3)]
    if name == '55':   return [{j: 0}] * 5 + [{j: 1}] * 5
    if name == '433':  return [{j: 0}] * 4 + [{j: 1, a: t} for t in range(3)] + [{j: 2, a: t} for t in range(3)]
    if name == '532':  return [{j: 0}] * 5 + [{j: 1, a: t} for t in range(3)] + [{j: 2}] * 2
    if name == '10':   return [{}] * 10
XN = ['622a', '622b', '622c', '442', '82', '82c', '64', '73', '55', '433', '532', '10']
R5 = {'plain': [0] * 10, 'five': [0, 0, 1, 1, 2, 2, 3, 3, 4, 4], 'sys': [0, 1, 2, 3, 4, 0, 1, 2, 3, 4], 'seven': [0, 1, 2, 3, 4, 0, 0, 0, 0, 0]}

def el(dig, r5, r7, K):
    return crt([(sum(dg * 3**(l - 1) for l, dg in dig.items()), 3**K), (r5, 5), (r7, 7)])

K = int(sys.argv[1]); secs = float(sys.argv[2]); n = 3**K * 35
t0 = time.time(); stats = {}; npairs = 0; done = True
trip = list(itertools.combinations(range(1, K + 1), 3))
import random
rng = random.Random(7)
combos = [(xn, r5n, yn, tx, ty) for xn in XN for r5n in R5 for yn in YN for tx in trip for ty in trip]
rng.shuffle(combos)
for xn, r5n, yn, tx, ty in combos:
    if time.time() - t0 > secs: done = False; break
    X = [el(dg, r, 0, K) for dg, r in zip(tmpl_X(xn, *tx), R5[r5n])]
    Y = [el(dg, r5, r7, K) for dg, r5, r7 in tmpl_Y(yn, *ty)]
    T.check_pair(n, X, Y, stats); npairs += 1
print("built classes, levels 1..%d, Z_%d: %d combinations in the list, all done: %s" % (K, n, len(combos), done))
T.report(stats, t0, npairs, "built")
for c in sorted({k[0] for k in stats if isinstance(k, tuple)}):
    for f in (False, True):
        s = stats.get((c, f))
        if s and s[1] > 0: print("   largest:", c, "| N'(X) not empty" if f else "| N'(X) empty", s[1], "of", s[3], "at", s[2])
print("failures:", len(T.fails))
