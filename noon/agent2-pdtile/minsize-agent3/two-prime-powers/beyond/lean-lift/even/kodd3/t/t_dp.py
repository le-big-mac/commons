# t_dp.py: the analytic part of Theorem 2 (a tree with a line of even coefficient costs at most half) on trees too
# large for a count of signings: the exact tree formula (Fractions; tl.tree_prob, which t_par.py checks against
# counts of signings on Z_35, Z_105, Z_385, Z_455, Z_1155, Z_5005) for trees of 5 to 7 lines with primes from 5 on,
# among them trees in which the line of 5 or 7 carries a line at every point ("crowded").
#  usage: t_dp.py seed seconds
import sys, time, random
from fractions import Fraction
from tl import *

seed = int(sys.argv[1]); secs = float(sys.argv[2]); rng = random.Random(seed)
PR = [5, 7, 11, 13, 17, 19, 23]
t0 = time.time()
st = {}; fail = 0; tot = 0; best = {}; arg = {}
while time.time() - t0 < secs:
    n = rng.choice([4, 5, 5, 6, 6, 7])
    S = sorted(rng.sample(PR[1:], n - 1) + [5]) if rng.random() < .8 else sorted(rng.sample(PR, n))
    idx = {p: i for i, p in enumerate(S)}
    def linept(p, z): return [tuple(t if j == idx[p] else z[j] for j in range(n)) for t in range(p)]
    shape = rng.choice(['crowd', 'crowd', 'crowd', 'rand', 'cross', 'two-level'])
    c = tuple(rng.randrange(p) for p in S)
    lines = {S[0]: linept(S[0], c)}
    rest = S[1:]; rng.shuffle(rest)
    free0 = list(lines[S[0]]); rng.shuffle(free0)
    for p in rest:
        pts = sorted(set().union(*[set(L) for L in lines.values()]))
        if shape in ('crowd', 'two-level') and free0: z = free0.pop()
        elif shape == 'cross': z = c
        else: z = rng.choice(pts)
        lines[p] = linept(p, z)
    if shape == 'two-level':   # nothing more: the lines beyond the first p0 points were attached at random
        pass
    T = sorted(set().union(*[set(L) for L in lines.values()]))
    through = {z: [p for p in lines if z in lines[p]] for z in T}
    zero = rng.choice(T)
    crowded = all(len(through[z]) >= 2 or z == zero for z in lines[S[0]])
    # design: coefficients u, then multiplicities that allow them
    mode = rng.choice(['root even', 'root even', 'root even cancel', 'any', 'all odd'])
    u = {p: rng.choice([1, -1, 1, -1, 3, -3]) for p in S}
    if mode.startswith('root even'):
        u[S[0]] = rng.choice([2, -2, 2, -2, 4])
        if mode.endswith('cancel'):
            for z in lines[S[0]]:
                if len(through[z]) == 2 and rng.random() < .6:
                    q = [x for x in through[z] if x != S[0]][0]; u[q] = -u[S[0]]
        elif rng.random() < .7:   # the cheapest: every neighbour has -u/2, so that the points of the root line hold one element
            for z in lines[S[0]]:
                for q in through[z]:
                    if q != S[0] and abs(u[S[0]]) == 2: u[q] = -u[S[0]] // 2
    elif mode == 'any':
        for p in S:
            if rng.random() < .3: u[p] = rng.choice([2, -2])
    mult = {}
    for z in T:
        cz = sum(u[p] for p in through[z])
        if z == zero: mult[z] = rng.choice([0, 1, 2])
        elif cz == 0: mult[z] = rng.choice([0, 0, 2]) if len(through[z]) > 1 else 2
        else: mult[z] = abs(cz) + (2 if rng.random() < .05 else 0)
    if any(len(through[z]) == 1 and mult[z] == 0 and z != zero for z in T): continue
    e, o = tree_prob(lines, mult, zero, S)
    prodf = Fraction(1)
    for p in S: prodf /= 2 ** (p - 2)
    wrong = o if n % 2 == 0 else e
    key = (shape, 'crowded' if crowded else 'not crowded', mode)
    st[key] = st.get(key, 0) + 1; tot += 1
    rw = wrong / prodf; rn = (e + o) / prodf
    if rn > 1 or rw > Fraction(1, 2):
        fail += 1; print('FAILS', S, lines, mult, zero, e, o)
    k2 = 'crowded root' if crowded else 'other'
    if rw > best.get(k2, -1): best[k2] = rw; arg[k2] = (S, shape, mode, {p: u[p] for p in S}, rn)
print('seed %d: %d trees of 4 to 7 lines, primes from 5 to 23; failures %d' % (seed, tot, fail))
for k, v in sorted(st.items()): print('   %s: %d' % (k, v))
for k in best:
    print('  largest P(all u ≠ 0, sum of u ≢ n) / prod f among "%s": %s = %.6f (bound 1/2); primes %s, shape %s, mode %s, designed u %s, P(all u ≠ 0)/prod f = %s' % ((k, best[k], float(best[k])) + arg[k]))
