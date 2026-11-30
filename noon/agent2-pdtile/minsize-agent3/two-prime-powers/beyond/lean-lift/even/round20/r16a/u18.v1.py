"""R16a: test of Lemma U18 (the least divisor) on multisets A of m = eighteen elements on moduli prime to 3 (exact, lib18.bad_at).
For every signing eta outside F0 (first sign +) with D(eta) = {d | n, d > 1 : eta bad at d} not empty:
 COUNTED, not asserted (so that every failure is seen): whether one member of D(eta) divides all the others; the failures
 are printed with the multiset, its classes at each prime power, the signing's sum and D(eta).
 ASSERTED: |N'| <= 544 (T18's Lemma N18).
builders: 'blocks' (random partitions into blocks at each prime, as R14a's u16.py) and 'tmpl' (one full group with single
elements at a prime q in 7, 11, 13, 17 or 5, the other subclasses T with residues at other primes that give T + b0 bad
signings there; heavy structures of 5; two levels; then one or two residues redrawn in a third of the cases).
usage: u18.py SEED SECONDS [blocks|tmpl] [m]"""
import sys, time, random
import numpy as np
from collections import Counter
import lib18
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); MODE = sys.argv[3] if len(sys.argv) > 3 else 'blocks'
M = int(sys.argv[4]) if len(sys.argv) > 4 else 18
AM = lib18.signs(M); SUM = AM.sum(axis=1, dtype=np.int64)
MODS = [5005, 385, 1925, 455, 715, 175, 35, 55, 65, 77, 91, 245, 875, 2275, 3575, 2695, 1225, 5, 25, 125, 7, 49, 85, 119, 595, 187, 221, 1001, 605, 539, 847, 325, 845]
def crt(res, mods):
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(res, mods):
        m = n // q; x += r * m * pow(m, -1, q)
    return x % n
def rand_sizes(m):
    k = rng.choice([1, 2, 2, 3, 3, 4, 5, 6, 7, 8, 9, 11, 13]); k = min(k, m)
    parts = [1] * k
    for _ in range(m - k): parts[rng.randrange(k)] += 1
    if rng.random() < 0.5: parts = [2 * (x // 2) for x in parts]; parts = [x for x in parts if x]; parts[0] += m - sum(parts)
    return parts
def build(n):
    pq = lib18.ppfac(n); res = []; blocks0 = None; base = list(range(M))
    for p, q in pq:
        if blocks0 is None or rng.random() < 0.5:
            sz = rand_sizes(M); perm = base[:]; rng.shuffle(perm); blocks = []; k = 0
            for s in sz: blocks.append(perm[k:k + s]); k += s
            blocks0 = blocks
        else: blocks = blocks0
        r = [0] * M; free = list(range(p)); rng.shuffle(free)
        for bi, bl in enumerate(blocks):
            how = rng.random()
            if how < 0.45 or len(bl) == 1:
                d1 = free[bi % p]
                for b in bl: r[b] = d1
            elif how < 0.8:
                st = rng.randrange(p)
                for t, b in enumerate(bl): r[b] = (st + t) % p
            else:
                st = rng.randrange(p)
                for t, b in enumerate(bl): r[b] = (st + t // 2) % p
            if q > p:
                how2 = rng.random()
                for t, b in enumerate(bl):
                    d2 = 0 if how2 < 0.4 else (t % p if how2 < 0.8 else (t // 2) % p)
                    r[b] = (r[b] + p * d2) % q
        if rng.random() < 0.3:
            for _ in range(rng.randrange(1, 3)): r[rng.randrange(M)] = rng.randrange(q)
        res.append(r)
    qs = [q for p, q in pq]
    return [crt([res[i][b] for i in range(len(qs))], qs) for b in range(M)]
def odd_parts(m, p):
    parts = [1] * p; left = (m - p) // 2
    for _ in range(left): parts[rng.randrange(p)] += 2
    return parts
def res_for(T, p):
    """residues modulo p for the elements of T such that T + {b0} (b0 has residue 0) has bad signings at p outside the plain ones:
    odd number m >= p: one full group of p odd sizes; otherwise classes of even size; now and then anything"""
    m = len(T) + 1; r = {}; T = T[:]; rng.shuffle(T); u = rng.random()
    if m % 2 == 1 and m >= p and u < 0.85:
        parts = odd_parts(m, p); k = 0
        for c, s in enumerate(parts):
            take = s - 1 if c == 0 else s
            for b in T[k:k + take]: r[b] = c
            k += take
    elif m % 2 == 0 and m >= 2 * p and u < 0.4:
        parts = [2] * p
        for _ in range((m - 2 * p) // 2): parts[rng.randrange(p)] += 2
        k = 0
        for c, s in enumerate(parts):
            take = s - 1 if c == 0 else s
            for b in T[k:k + take]: r[b] = c
            k += take
    elif u < 0.9:
        r[T[0]] = 0; k = 1
        while k < len(T):
            c = rng.randrange(p)
            for b in T[k:k + 2]: r[b] = c
            k += 2
    else:
        for b in T: r[b] = rng.randrange(p)
    return r
def tmpl():
    q = rng.choice([7, 7, 7, 11, 11, 11, 13, 13, 17, 5, 5])
    others = [p for p in (5, 7, 11, 13) if p != q]
    ps = rng.sample(others, rng.choice([1, 1, 2, 2, 3]))
    idx = list(range(M)); rng.shuffle(idx)
    two = q in (5, 7, 11) and rng.random() < 0.25          # the group at level 2, some elements outside it
    R = rng.choice([2, 4, 5, 6, 7]) if two else 0
    if M - R < q: R = 0; two = False
    inside = idx[:M - R]; outside = idx[M - R:]
    nsing = rng.randrange(1, q) if M - R > q else q
    nsing = max(nsing, 2 * q - (M - R)) if True else nsing   # the other subclasses have at least two elements
    nsing = min(nsing, q)
    big = q - nsing; sizes = [1] * nsing
    if big > 0:
        left = M - R - nsing; bs = [2] * big; left -= 2 * big
        if left < 0: return None
        for _ in range(left): bs[rng.randrange(big)] += 1
        sizes = bs + sizes
    elif M - R != q: return None
    rq = [0] * M; k = 0; Ts = []
    for c, s in enumerate(sizes):
        for b in inside[k:k + s]: rq[b] = c if not two else q * c
        if s > 1: Ts.append(inside[k:k + s])
        k += s
    b0 = inside[k - 1]
    if two:
        how = rng.random()
        for t, b in enumerate(outside): rq[b] = (1 if how < 0.6 else 1 + t // 3) + q * rng.randrange(q) * (rng.random() < 0.3)
    if outside: Ts.append(outside + [])       # the outside elements: a multiset of their own at the other primes
    res = {(q * q if two else q): rq}
    for p in ps:
        rp = [0] * M
        for T in Ts:
            if T is Ts[-1] and outside:
                rr = res_for(T[1:], p) if len(T) > 1 else {}; rp[T[0]] = 0
                sh = rng.randrange(p)
                for b, c in rr.items(): rp[b] = c
                for b in T: rp[b] = (rp[b] + sh) % p
            else:
                for b, c in res_for(T, p).items(): rp[b] = c
        if p == 5 and rng.random() < 0.15:      # a second level of 5
            res[25] = [rp[b] + 5 * rng.randrange(5) for b in range(M)]
        else: res[p] = rp
    qs = sorted(res)
    for q_ in qs:
        if rng.random() < 0.3:
            for _ in range(rng.randrange(1, 3)): res[q_][rng.randrange(M)] = rng.randrange(q_)
    n = 1
    for q_ in qs: n *= q_
    return n, [crt([res[q_][b] for q_ in qs], qs) for b in range(M)]
def describe(A, n): return {q: tuple(sorted(Counter(b % q for b in A).values(), reverse=True)) for p, q in lib18.ppfac(n)}
t0 = time.time(); cnt = 0; maxN = 0; multi = 0; kinds = Counter(); fails = 0; failkinds = Counter(); shown = 0; nsign = 0; sums = Counter()
while time.time() - t0 < secs:
    if MODE == 'tmpl':
        t = tmpl()
        if t is None: continue
        n, A = t
        if n > 100000: continue
    else: n = rng.choice(MODS); A = build(n)
    divs = [d for d in lib18.divisors(n) if d > 1]
    bad = {d: lib18.bad_at(A, d, AM) for d in divs}
    F0 = SUM == 0
    anyb = np.zeros(len(AM), dtype=bool)
    for d in divs: anyb |= bad[d]
    idx = np.nonzero(anyb & ~F0)[0]; cnt += 1
    npr = 2 * len(idx); maxN = max(maxN, npr)
    if M == 18: assert npr <= 544, (A, n, npr)
    for s in idx:
        D = [d for d in divs if bad[d][s]]; nsign += 1
        least = [d for d in D if all(x % d == 0 for x in D)]
        mins = tuple(d for d in D if not any(d % x == 0 for x in D if x != d))
        if len(D) > 1: multi += 1
        if len(least) == 1:
            kinds[tuple(p for p, q in lib18.ppfac(least[0]))] += 1; sums[(tuple(p for p, q in lib18.ppfac(least[0])), abs(int(SUM[s])))] += 1
        else:
            fails += 1; failkinds[mins] += 1
            if shown < 12:
                shown += 1; print('NO LEAST DIVISOR:', n, A, describe(A, n), 'sum', int(SUM[s]), 'signs', AM[s].tolist(), 'D', D, 'minimal', mins, flush=True)
print('seed %d mode %s: %d multisets of %d elements on moduli prime to 3, %.0f seconds' % (seed, MODE, cnt, M, time.time() - t0))
print('signings of N\' (half count): %d; with more than one bad divisor: %d; WITHOUT a least divisor: %d' % (nsign, multi, fails))
print('largest |N\'| met: %d' % maxN)
print('failures by their minimal divisors (half counts): %s' % sorted(failkinds.items()))
print('primes of the least divisor (half counts): %s' % sorted(kinds.items()))
print('primes of the least divisor with the absolute sum (half counts): %s' % sorted(sums.items()))
