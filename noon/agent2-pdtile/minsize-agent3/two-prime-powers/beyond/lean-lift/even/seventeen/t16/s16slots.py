"""T16.  Annealing search for sixteen-element multisets on odd moduli with many bad signings, by SLOTS.
A multiset is given as k slots (x_i, m_i), sum m_i = 16: the element x_i taken m_i times.  A signing gives each slot a
coefficient c_i in {-m_i, -m_i+2, ..., m_i} with weight binom(m_i, (m_i+c_i)/2); the signed sum is sum c_i zeta^(x_i).
So eight pairs need 3^8 coefficient vectors (half of them, by the sign) and not 2^15 signings.
The test at a divisor d: a prime P = 1 mod n near 2^50 and an element g of order n modulo P; sum c_i g^((n/d) x_i) = 0 mod P.
(A necessary condition for vanishing at the primitive d-th roots; a nonzero sum passes with chance about phi(d)/P.  Records
are recounted from the definition afterwards by another program.)
Moves on one slot: (1) a random residue; (2) a new random component at one prime power of n (the other components kept);
(3) the component at one prime power copied from another slot; (4) a shift by a multiple of n/p^j (deep levels of one tree);
(5) the components of two slots at one prime power exchanged; (6) the residue of another slot.
Kinds of multiplicity move (only for kind 'mixed'): one unit of multiplicity moves from one slot to another (a slot may be born or die).
usage: s16slots.py SEED SECONDS STEPS KIND MOD [MOD ...] [seed=n:b1,...,b16]     KIND: pairs | mixed | free | seed"""
import sys, time, random, math
import numpy as np
from itertools import product
from collections import Counter
M = 16
seed, secs, STEPS, kind = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
MODS = [int(x) for x in sys.argv[5:] if '=' not in x]
SEEDB = None
for x in sys.argv[5:]:
    if x.startswith('seed='):
        a, b = x[5:].split(':'); SEEDB = (int(a), [int(t) for t in b.split(',')]); assert len(SEEDB[1]) == M
rng = random.Random(seed)
def is_prime(n):
    if n < 2: return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
def factor(n):
    f = {}; p = 3
    while n > 1:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 2
    return f
def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]
MODINFO = {}
def modinfo(n):
    if n not in MODINFO:
        f = factor(n); k = (1 << 50) // n
        while not is_prime(k * n + 1): k += 1
        P = k * n + 1
        a = 2
        while True:
            g = pow(a, (P - 1) // n, P)
            if all(pow(g, n // p, P) != 1 for p in f): break
            a += 1
        divs = divisors(n); w = np.zeros((n, len(divs)), dtype=np.int64)
        for j, d in enumerate(divs):
            z = pow(g, n // d, P); cur = 1
            for b in range(d): w[b::d, j] = cur; cur = cur * z % P
        pk = [p ** e for p, e in f.items()]
        # CRT idempotents: e_q = 1 mod q, 0 mod n/q
        idem = {q: (n // q) * pow(n // q, -1, q) % n for q in pk}
        MODINFO[n] = (P, divs, w, f, pk, idem)
    return MODINFO[n]
CM = {}
def coeffs(mults):
    """rows: coefficient vectors, first nonzero coefficient positive, plus the zero vector if there is one; weights"""
    key = tuple(mults)
    if key not in CM:
        rows = []; wts = []
        for c in product(*[range(-m, m + 1, 2) for m in mults]):
            nz = [x for x in c if x != 0]
            wt = 1
            for m, x in zip(mults, c): wt *= math.comb(m, (m + x) // 2)
            if not nz: rows.append(c); wts.append(wt)
            elif nz[0] > 0: rows.append(c); wts.append(2 * wt)
        CM[key] = (np.array(rows, dtype=np.int64), np.array(wts, dtype=np.int64))
        if len(CM) > 40: CM.pop(next(iter(CM)))
    return CM[key]
def full(xs, mults, n):
    P, divs, w, f, pk, idem = modinfo(n); C, wt = coeffs(mults)
    return C @ w[np.array(xs)]
def cnt(h, wt, P): return int(wt[((h % P) == 0).any(axis=1)].sum())
def expand(xs, mults): return sorted(x for x, m in zip(xs, mults) for _ in range(m))
def start(n):
    if kind == 'pairs': return [rng.randrange(n) for _ in range(8)], [2] * 8
    if kind == 'free': return [rng.randrange(n) for _ in range(16)], [1] * 16
    if kind == 'mixed':
        k = rng.randint(6, 10); mults = [1] * k
        while sum(mults) < 16: mults[rng.randrange(k)] += 1
        if rng.random() < 0.5: mults = [2] * 8
        return [rng.randrange(n) for _ in range(len(mults))], mults
    n0, B0 = SEEDB; P, divs, w, f, pk, idem = modinfo(n)
    if n % n0 == 0:
        # keep the residues modulo n0 and take random components at the new part, equal elements together
        cl = Counter(B0); xs = []; mults = []
        for b, mu in sorted(cl.items()):
            xs.append((b + n0 * rng.randrange(n // n0)) % n if rng.random() < 0.7 else (b * (n // n0)) % n); mults.append(mu)
        if rng.random() < 0.5: xs = [(b * (n // n0)) % n for b in sorted(cl)]
        for _ in range(rng.randint(0, 3)): xs[rng.randrange(len(xs))] = rng.randrange(n)
        return xs, mults
    cl = Counter(b % n for b in B0); return list(cl), [cl[b] for b in cl]
t0 = time.time(); best = {}; record = 0; evals = 0; starts = 0; hist = {}
T0, T1 = 28.0, 1.4
while time.time() - t0 < secs:
    n = rng.choice(MODS); P, divs, w, f, pk, idem = modinfo(n)
    xs, mults = start(n); C, wt = coeffs(mults); h = C @ w[np.array(xs)]; cur = cnt(h, wt, P); starts += 1; runbest = cur
    for step in range(STEPS):
        if step % 500 == 0 and time.time() - t0 > secs: break
        T = T0 * (T1 / T0) ** (step / STEPS)
        k = len(xs); i = rng.randrange(k); r = rng.random(); two = None; newm = None
        if kind == 'mixed' and r < 0.08:
            # move one unit of multiplicity from slot i to slot j, or to a new slot
            j = rng.randrange(k + 1)
            if j == i: continue
            xs2 = xs[:]; m2 = mults[:]
            m2[i] -= 1
            if j == k: xs2.append(rng.randrange(n) if rng.random() < 0.5 else (xs[i] + rng.choice(pk) * rng.randrange(n)) % n); m2.append(1)
            else: m2[j] += 1
            if m2[i] == 0: del xs2[i]; del m2[i]
            if len(set(xs2)) < len(xs2): continue
            C2, wt2 = coeffs(m2); h2 = C2 @ w[np.array(xs2)]; c = cnt(h2, wt2, P); evals += 1
            if c >= cur or rng.random() < math.exp((c - cur) / T):
                xs, mults, C, wt, h, cur = xs2, m2, C2, wt2, h2, c
        else:
            r = rng.random(); q = rng.choice(pk)
            if r < 0.12: new = rng.randrange(n)
            elif r < 0.40: new = (xs[i] + idem[q] * rng.randrange(1, q)) % n
            elif r < 0.62:
                j = rng.randrange(k); new = (xs[i] + idem[q] * ((xs[j] - xs[i]) % q)) % n
            elif r < 0.82:
                p = rng.choice(list(f)); e = rng.randint(1, f[p]); new = (xs[i] + (n // p ** e) * rng.randrange(1, p ** e)) % n
            elif r < 0.95:
                j = rng.randrange(k)
                if j == i: continue
                dlt = idem[q] * ((xs[j] - xs[i]) % q); new = (xs[i] + dlt) % n; two = (j, (xs[j] - dlt) % n)
            else:
                j = rng.randrange(k); new = xs[j]
            if new == xs[i]: continue
            h2 = h + C[:, i:i + 1] * (w[new] - w[xs[i]])[None, :]
            if two: h2 = h2 + C[:, two[0]:two[0] + 1] * (w[two[1]] - w[xs[two[0]]])[None, :]
            c = cnt(h2, wt, P); evals += 1
            if c >= cur or rng.random() < math.exp((c - cur) / T):
                xs = xs[:]; xs[i] = new
                if two: xs[two[0]] = two[1]
                h, cur = h2, c
        if cur > runbest: runbest = cur
        if cur > best.get(n, (0,))[0]: best[n] = (cur, expand(xs, mults))
        if cur > record:
            record = cur
            if cur >= 15200: print('%.0f s: record %d on Z_%d: %s' % (time.time() - t0, cur, n, expand(xs, mults)), flush=True)
    hist[(n, runbest)] = hist.get((n, runbest), 0) + 1
    if runbest >= 15218: print('%.0f s: a start on Z_%d ended with best %d' % (time.time() - t0, n, runbest), flush=True)
print('kind %s seed %d: starts %d, counts %d, seconds %.0f; best per modulus (by the modular test; recount separately):' % (kind, seed, starts, evals, time.time() - t0))
for n in sorted(best): print('   Z_%d: %d  %s' % (n, best[n][0], best[n][1]))
print('best count of each start, by modulus: ' + '; '.join('Z_%d %d: %d starts' % (n, c, k) for (n, c), k in sorted(hist.items())))
print('RECORD: %d of %d' % (record, 2 ** M))
