# A search of the referee's for a class of sixteen with X_W above the number of its row in Lemma W20.
# For a class C of sixteen the largest X_W that a multiset of the row can have is
#   X(C) = |Bad(C) \ (F_0(C) u N'(C))|   (reached when P and P' are pairs of equal elements: then W = { (c, +-, +-) }),
# so the search is over multisets of sixteen elements with a given 3-split, by annealing on X(C).
# ASSERTED for every multiset visited: T16's columns as bounds for all of II \ F_0 and III \ F_0 (rf.check16),
# |S'(C)| <= 18 for (6,6,4), X(C) <= the row's number (+ |S'(C)| for (6,6,4)).
# usage: rf_s16.py seed seconds_per_split modulus split1 split2 ...   (a split as 10-4-2)
import sys, time, math
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round20/referee-r16a2')
import numpy as np
import rf

seed = int(sys.argv[1]); secs = float(sys.argv[2]); n = int(sys.argv[3])
splits = [tuple(int(x) for x in s.split('-')) for s in sys.argv[4:]]
rng = np.random.default_rng(seed)
k = rf.v3(n); n0 = n // 3 ** k
primes = []
q = n0
for p in (5, 7, 11, 13):
    a = 0
    while q % p == 0: q //= p; a += 1
    if a: primes.append(p ** a)
assert q == 1

def crt2(a, m, b, nn):
    return (a + m * (((b - a) * pow(m, -1, nn)) % nn)) % (m * nn)

def value(state):
    # state: list of units; a unit = [size (1 or 2), class index, digits (k-1 deeper digits of 3), residues at the prime powers]
    C = []
    for (sz, cls, dig, res) in state:
        x = cls + sum(d * 3 ** (l + 1) for l, d in enumerate(dig))
        m = 3 ** k
        for pa, r in zip(primes, res):
            x = crt2(x, m, r, pa); m *= pa
        C += [x] * sz
    return C

def start(sp):
    st = []
    for ci, s in enumerate(sp):
        for _ in range(s // 2):
            st.append([2, ci, [int(rng.integers(3)) for _ in range(k - 1)], [int(rng.integers(pa)) for pa in primes]])
        if s % 2:
            st.append([1, ci, [int(rng.integers(3)) for _ in range(k - 1)], [int(rng.integers(pa)) for pa in primes]])
    return st

def move(st):
    new = [[u[0], u[1], list(u[2]), list(u[3])] for u in st]
    for _ in range(1 if rng.random() < 0.7 else 2):
        u = new[int(rng.integers(len(new)))]
        r = rng.random()
        if r < 0.45 and k > 1:
            u[2][int(rng.integers(k - 1))] = int(rng.integers(3))
        elif r < 0.9:
            j = int(rng.integers(len(primes))); u[3][j] = int(rng.integers(primes[j]))
        else:
            v = new[int(rng.integers(len(new)))]
            if v[1] == u[1]: u[2] = list(v[2])
            u[3] = list(v[3]) if rng.random() < 0.5 else u[3]
    if rng.random() < 0.03:
        # break a pair into two single elements of the same class, or the reverse is left to chance
        j = int(rng.integers(len(new)))
        if new[j][0] == 2:
            u = new[j]; new[j] = [1, u[1], list(u[2]), list(u[3])]; new.append([1, u[1], list(u[2]), list(u[3])])
    return new

for sp in splits:
    t0 = time.time(); best = (-1, None); evals = 0; restarts = 0; fails = 0
    bestparts = None
    while time.time() - t0 < secs:
        st = start(sp); restarts += 1
        C = value(st); r = rf.analyse16(C, n, rng)
        if r['sp'] != sp: continue
        obj = (lambda rr: rr['Z']) if sp == (12, 2, 2) else (lambda rr: rr['XIIuIII'])
        cur = obj(r); temp = 30.0; stall = 0
        while time.time() - t0 < secs and stall < 400:
            st2 = move(st); C2 = value(st2); r2 = rf.analyse16(C2, n, rng); evals += 1
            if r2['sp'] != sp: continue
            f = rf.check16(r2)
            if f:
                fails += 1; print('FAILURE', sp, f, n, C2, flush=True)
            x = obj(r2)
            if x > best[0]:
                best = (x, C2); bestparts = dict(II=r2['nII'], III=r2['nIII'], Np=r2['nNp'], bad=r2['nBAD'], S1C=r2.get('nS1C'), X=r2['X'], Umax=r2['Umax'], UD=r2['UD'], Z=r2['Z'])
            if x >= cur or rng.random() < math.exp((x - cur) / temp):
                stall = 0 if x > cur else stall + 1
                st, cur = st2, x
            else:
                stall += 1
            temp = max(2.0, temp * 0.995)
    print('3-split %s on Z_%d: %d multisets counted, %d starts, %d seconds; largest objective (|Z(C)| for (12,2,2), else |(II u III) \\ F_0| of C) = %d against the row\'s %d%s; failures of the assertions: %d' % (
        sp, n, evals, restarts, time.time() - t0, best[0], rf.rowW(sp), ' + s_C' if sp == (6, 6, 4) else '', fails))
    print('   its pieces', bestparts, 'C =', best[1], flush=True)
