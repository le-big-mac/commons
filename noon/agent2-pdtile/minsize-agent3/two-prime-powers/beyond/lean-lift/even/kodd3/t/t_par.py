# t_par.py: the parity theorem (Theorem 2) and Lemma C against exact counts over all signings
#  (two halves of the signs matched, every match verified exactly), and the tree formula against the same counts.
#  usage: t_par.py g seed seconds
import sys, time, random
from fractions import Fraction
import numpy as np
from tl import *

g = int(sys.argv[1]); seed = int(sys.argv[2]); secs = float(sys.argv[3])
S = sorted(set(factor(g))); n = len(S); rng = random.Random(seed)
gg, w = crt_weights(S)
prodf = Fraction(1)
for p in S: prodf /= 2 ** (p - 2)
redtable(g)
for p in S: redtable(g // p)

def shift(z, z0): return tuple((a - b) % p for a, b, p in zip(z, z0, S))
def linept(p, z):
    i = S.index(p)
    return [tuple(t if j == i else z[j] for j in range(n)) for t in range(p)]

def make(kind):
    lines = random_tree(S, rng, rng.choice(['rand', 'rand', 'cross', 'cross', 'crowd', 'path']))
    T = sorted(set().union(*[set(L) for L in lines.values()]))
    through = {z: [p for p in lines if z in lines[p]] for z in T}
    zero = rng.choice(T)
    mult = {}
    if kind in ('designed', 'designed+', 'designed-'):
        u = {p: rng.choice([1, -1, 1, -1, 1, -1, 2, -2, 3]) for p in S}
        if rng.random() < .4:      # cancellations along the tree
            for z in T:
                if len(through[z]) == 2 and rng.random() < .7:
                    a, b = through[z]; u[b] = -u[a]
        for z in T:
            c = sum(u[p] for p in through[z])
            if z == zero: mult[z] = rng.choice([0, 0, 1, 1, 2, 3])
            elif c == 0: mult[z] = rng.choice([0, 0, 2])
            else: mult[z] = abs(c) + (2 if rng.random() < .08 else 0)
    else:
        lm = {p: rng.choice([1, 1, 1, 1, 2, 3]) for p in S}
        for z in T:
            if z == zero: mult[z] = rng.choice([0, 0, 1, 1, 2])
            elif len(through[z]) == 1: mult[z] = lm[through[z][0]] if rng.random() < .93 else rng.choice([1, 2, 3])
            else: mult[z] = rng.choice([0, 1, 1, 2, 2, 3])
    D = []
    for z in T:
        D += [to_res(shift(z, zero), S, g, w)] * mult[z]
    istree = True
    if kind in ('tree+', 'designed+'):        # extra elements: off the tree, or a second copy on it
        istree = False
        for _ in range(rng.randrange(1, 3)):
            if rng.random() < .6: D.append(rng.randrange(g))
            else: D.append(to_res(shift(rng.choice(T), zero), S, g, w))
    if kind in ('tree-', 'designed-'):
        istree = False
        if D: D.pop(rng.randrange(len(D)))
    if kind == 'lines':                       # lines with a direction repeated, or apart
        istree = False; D = []
        z = tuple(rng.randrange(p) for p in S); pts = [z]
        for _ in range(n + rng.randrange(0, 2)):
            p = rng.choice(S); L = linept(p, rng.choice(pts)); pts += L
            m = rng.choice([1, 1, 2])
            for y in L:
                if rng.random() < .9: D += [to_res(y, S, g, w)] * m
    return D, (lines, mult, zero) if istree else None

t0 = time.time()
st = dict(n=0, skipped=0, pos=0, wrongpos=0, fail=0, treecmp=0, kinds={}, maxr=0)
best_new = Fraction(0); best_wrong = Fraction(0); arg_wrong = None; eq_new = 0; eq_wrong = 0
kinds = ['tree', 'tree', 'designed', 'designed', 'designed', 'tree+', 'tree-', 'designed+', 'designed-', 'lines']
while time.time() - t0 < secs:
    kind = rng.choice(kinds)
    D, tr = make(kind)
    if not (2 <= len(D) <= 40): continue
    res = count_new(D, g, rng)
    if res is None: st['skipped'] += 1; continue
    r, same, other, nex = res
    st['n'] += 1; st['kinds'][kind] = st['kinds'].get(kind, 0) + 1; st['maxr'] = max(st['maxr'], r)
    wrong = other if n % 2 == 0 else same        # the parity v ≢ r + n
    pn = Fraction(same + other, 2 ** r) / prodf; pw = Fraction(wrong, 2 ** r) / prodf
    if same + other: st['pos'] += 1
    if wrong: st['wrongpos'] += 1
    if pn > 1 or pw > Fraction(1, 2):
        st['fail'] += 1; print('FAILS', g, D, res)
    if pn == 1: eq_new += 1
    if pw == Fraction(1, 2): eq_wrong += 1
    if pn > best_new: best_new = pn
    if pw > best_wrong: best_wrong = pw; arg_wrong = (kind, D)
    if tr is not None:
        lines, mult, zero = tr
        e, o = tree_prob(lines, mult, zero, S)
        # v - r ≡ sum of u: 'same' = sum of u even
        st['treecmp'] += 1
        if (e, o) != (Fraction(same, 2 ** r), Fraction(other, 2 ** r)):
            st['fail'] += 1; print('TREE FORMULA DISAGREES', g, D, res, e, o)
print('Z_%d (primes %s, n = %d), seed %d: %d decorations of at most %d elements, by kind %s; skipped (too many candidates) %d' % (g, S, n, seed, st['n'], st['maxr'], dict(sorted(st['kinds'].items())), st['skipped']))
print('  a new value at g possible in %d, of the parity v ≢ r + n in %d; failures %d' % (st['pos'], st['wrongpos'], st['fail']))
print('  largest P(new at g) = %s prod f (bound 1; equality in %d); largest P(new at g, v ≢ r + n) = %s prod f (bound 1/2; equality in %d)' % (best_new, eq_new, best_wrong, eq_wrong))
print('  the tree formula agrees with the count of signings in all %d decorations whose places are a tree minus multiple points' % st['treecmp'] if st['fail'] == 0 else '  SEE FAILURES')
if arg_wrong: print('  largest wrong-parity share at (%s) %s' % arg_wrong)
