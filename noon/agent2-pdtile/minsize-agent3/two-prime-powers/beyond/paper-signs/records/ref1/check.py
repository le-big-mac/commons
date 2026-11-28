# Referee 1: the statements of sections 2 and 3 against exact counts over all signings.
# One call of check_family(e, n) tests, for the family e and the modulus n, every statement that can fail on a
# small case; any failure is printed at once (FAIL ...) and counted.
import sys
from collections import Counter
from itertools import combinations
from math import comb
import numpy as np
from core import (divisors, factor, cyclo, xrem, signs, badmask, occupied, is_live, rank, Dstar, flat, mu,
                  is_pivot, half)

S = Counter()
FAILS = []
THREE_SMALL = {}   # for m < 7: the largest share at a d in D* with flat pattern 3
ODD_EXTRA = [1, 3, 5, 7, 9, 15]
TIGHT = {}   # the largest ratio (left side)/(right side) seen for each bound


def tight(key, num, den, wit):
    old = TIGHT.get(key)
    if old is None or num * old[1] > old[0] * den:
        TIGHT[key] = (num, den, wit)


def fail(kind, *info):
    S['FAIL ' + kind] += 1
    msg = 'FAIL %s %r' % (kind, info)
    if len(FAILS) < 200:
        FAILS.append(msg)
    print(msg, flush=True)


def check_family(e, n, pivot_subsets=True, extra_odd=True):
    e = tuple(e)
    m = len(e)
    E = signs(m)
    divs = divisors(n)
    S['pairs (family, n)'] += 1
    bad = {d: badmask(e, d) for d in divs}
    cnt = {d: int(bad[d].sum()) for d in divs}

    # --- only the residues modulo n (indeed modulo d) matter
    if any(ek >= n for ek in e):
        er = tuple(ek % n for ek in e)
        for d in divs:
            S['residues: (family with some e_k >= n, d) compared with the reduced family'] += 1
            if not (badmask(er, d) == bad[d]).all():
                fail('residues mod n', e, n, d)
            ed = tuple(ek % d for ek in e)
            if not (badmask(ed, d) == bad[d]).all():
                fail('residues mod d', e, n, d)

    # --- Lemma (bad at 1): iff the signs add up to 0; the count
    sums = E.sum(axis=1) if m else np.zeros(1, dtype=np.int64)
    S['bad at 1: families'] += 1
    if not ((sums == 0) == bad[1]).all():
        fail('bad at 1 iff sum 0', e)
    if cnt[1] != (comb(m, m // 2) if m % 2 == 0 else 0):
        fail('count at 1', e, cnt[1])

    # --- Lemma (descent)
    union = np.zeros(1 << m, dtype=bool)
    for d in divs:
        union |= bad[d]
    Ds = Dstar(e, n)
    cover = bad[1].copy()
    for d in Ds:
        cover |= bad[d]
    S['descent: pairs (family, n)'] += 1
    S['descent: bad signings checked'] += int(union.sum())
    if (union & ~cover).any():
        fail('descent', e, n)

    # --- Lemma (classes)
    if m >= 1:
        for p in sorted(set([2, 3, 5, 7] + [q for q, _ in factor(n)])):
            N_prev = None
            for j in range(0, 5):
                Nj = len(occupied(e, p, j))
                rk = rank(e, p, j)
                S['classes: (family, p, j)'] += 1
                if not (Nj >= (p - 1) * rk + 1):
                    fail('classes', e, p, j, Nj, rk)
                if not ((p - 1) * rk + 1 <= m):
                    fail('classes <= m', e, p, j)

    # --- Lemma (flat pattern): (a), (b); and what the text says of the flat pattern
    seen = {}
    for d in Ds:
        f = flat(e, d)
        S['flat pattern: (family, n, d in D*)'] += 1
        if set(q for q, _ in factor(f)) != set(q for q, _ in factor(d)):
            fail('flat primes', e, n, d, f)
        fd = dict(factor(f))
        for p, v in factor(d):
            rk = rank(e, p, v)
            if fd.get(p, 0) != rk or rk < 1:
                fail('flat exponent', e, n, d, p)
        if not f > 1:
            fail('flat > 1', e, n, d)
        if mu(f) != max((p - 1) * rank(e, p, v) for p, v in factor(d)):
            fail('mu flat', e, n, d)
        if n % 2 == 1 and f % 2 == 0:
            fail('flat odd', e, n, d)
        if f in seen:
            fail('flat injective', e, n, d, seen[f])
        seen[f] = d
        if d % f != 0:
            S['NOTE flat does not divide d'] += 1
        if n % f != 0:
            S['NOTE flat does not divide n'] += 1
        if f not in Ds:
            S['NOTE flat of d in D* is itself not in D*'] += 1
    # the flat pattern of every divisor (not only of D*): does it divide n?
    for d in divs:
        S['flat of any divisor d of n: cases'] += 1
        if n % flat(e, d) != 0:
            S['NOTE flat of a divisor does not divide n'] += 1

    # --- per divisor and prime: flatness, step-down, pivots, pieces
    for d in divs:
        for p, i in factor(d):
            dp = d // p ** i
            L = p ** (i - 1)
            M = p ** i
            lv = is_live(e, p, i)
            idx = np.nonzero(bad[d])[0]
            # flatness: class sums with eta = the class of X modulo Phi_{d'} (exact, coordinates in Z)
            if len(idx):
                deg = len(cyclo(dp)) - 1
                Rd = np.array([xrem(dp, ek) for ek in e], dtype=np.int64).reshape(m, deg)
                Eb = E[idx]
                sig = {}
                for r in range(M):
                    mem = [k for k in range(m) if e[k] % M == r]
                    if mem:
                        sig[r] = Eb[:, mem] @ Rd[mem]
                    else:
                        sig[r] = np.zeros((len(idx), deg), dtype=np.int64)
                ok = True
                for c in range(L):
                    for t in range(1, p):
                        if not (sig[c] == sig[c + t * L]).all():
                            ok = False
                S['flatness: (family, d, p) with a bad signing'] += 1
                S['flatness: bad signings checked'] += len(idx)
                if not ok:
                    fail('flatness', e, d, p)
            # step-down
            if not lv:
                S['step-down: (family, d, p) with level not live'] += 1
                S['step-down: bad signings checked'] += len(idx)
                if (bad[d] & ~bad[d // p]).any():
                    fail('step-down', e, d, p)
            else:
                # Proposition (pivots) (a)
                rk = rank(e, p, i)
                S['pivots (a): (family, d, p) with level live'] += 1
                S['pivots (a): cases with p = %d, rank %d' % (p, rk)] += 1
                tight('pivots (a)', cnt[d] * 2 ** ((p - 1) * rk), 2 ** m, (e, d, p))
                if not (cnt[d] * 2 ** ((p - 1) * rk) <= 2 ** m):
                    fail('pivots (a)', e, d, p, cnt[d])
                # Proposition (pieces)
                cl = occupied(e, p, i - 1)
                K = len(cl)
                N = K + p - 1
                S['pieces: (family, d, p) with level live'] += 1
                if N < 2:
                    fail('pieces N >= 2', e, d, p)
                if not any(s <= m <= s * N and cnt[d] * 2 ** (N - 2) <= half(s) * 2 ** (m - s)
                           for s in range(0, m + 1)):
                    fail('pieces statement', e, d, p, cnt[d])
                # the proof: every full class C_0, every free piece
                for c0 in sorted(cl):
                    subs = [[k for k in cl[c0] if e[k] % M == (c0 + t * L) % M] for t in range(p)]
                    if not all(subs):
                        continue
                    pieces = subs + [cl[c] for c in sorted(cl) if c != c0]
                    sizes = [len(x) for x in pieces]
                    if len(pieces) != N or sum(sizes) != m or min(sizes) < 1 or \
                            sorted(k for x in pieces for k in x) != list(range(m)):
                        fail('pieces partition', e, d, p, c0)
                    s = max(sizes)
                    if not (s <= m <= s * N):
                        fail('pieces s', e, d, p, c0)
                    for t0 in range(p):
                        inter = 2 ** sizes[t0]
                        for q in range(N):
                            if q != t0:
                                inter *= half(sizes[q])
                        S['pieces: (family, d, p, full class, free piece): product bound'] += 1
                        if cnt[d] > inter:
                            fail('pieces product bound', e, d, p, c0, t0)
                        # is there a largest piece other than the free one?
                        if any(sizes[q] == s for q in range(N) if q != t0):
                            if inter * 2 ** (N - 2) > half(s) * 2 ** (m - s):
                                fail('pieces second step', e, d, p, c0, t0)
                            tight('pieces (final bound, s the largest piece)', cnt[d] * 2 ** (N - 2), half(s) * 2 ** (m - s), (e, d, p))
                            if cnt[d] * 2 ** (N - 2) > half(s) * 2 ** (m - s):
                                fail('pieces final', e, d, p, c0, t0)
            # Lemma (pivot sets): every subset J that satisfies (P1), (P2)
            if pivot_subsets and m <= 7:
                Eb = E[idx]
                for size in range(0, m + 1):
                    for J in combinations(range(m), size):
                        if is_pivot(e, p, i, J):
                            S['pivot sets: (family, d, p, J) with J a pivot set'] += 1
                            if cnt[d] * 2 ** size > 2 ** m:
                                fail('pivot set count', e, d, p, J)
                            comp = [k for k in range(m) if k not in J]
                            if len(idx):
                                rows = set(map(bytes, np.ascontiguousarray(Eb[:, comp]).astype(np.int8)))
                                if len(rows) != len(idx):
                                    fail('pivot set injective', e, d, p, J)

    # --- Proposition (pivots) (b), Proposition (prime 3), Corollary
    for d in Ds:
        f = flat(e, d)
        mf = mu(f)
        b = cnt[d]
        S['pivots (b) and corollary: (family, n, d in D*)'] += 1
        S['D* cases with mu(flat) = %d' % mf] += 1
        if mf >= 1:
            tight('corollary, mu = %d' % mf, b * b * m * 4 ** (mf - 1), (mf + 1) * 4 ** m, (e, d))
        tight('pivots (b)', b * 2 ** mf, 2 ** m, (e, d))
        if not (b * 2 ** mf <= 2 ** m and mf <= m - 1):
            fail('pivots (b)', e, n, d, b)
        if mf < 1:
            fail('mu >= 1', e, n, d)
        elif not (b * b * m * 4 ** (mf - 1) <= (mf + 1) * 4 ** m):
            fail('corollary', e, n, d, b)
        if f == 3:
            if m >= 7:
                S['prime 3: (family, n, d in D* with flat 3), m >= 7'] += 1
                tight('prime 3, m >= 7', b * 16, 3 * 2 ** m, (e, d))
                if not (b * 16 <= 3 * 2 ** m):
                    fail('prime 3', e, n, d, b)
            else:
                S['prime 3: cases with m < 7 (not covered by the statement)'] += 1
                old = THREE_SMALL.get(m, (0, 1, None))
                if b * old[1] > old[0] * 2 ** m:
                    THREE_SMALL[m] = (b, 2 ** m, (e, d))

    # --- Remark (two factors): every odd d (divisors of n, and a few more), every x
    odd = sorted(set([d for d in divs if d % 2 == 1] + (ODD_EXTRA if extra_odd else [])))
    for d in odd:
        b = cnt[d] if d in cnt else int(badmask(e, d).sum())
        for x in list(range(d)) + [d + 2, 3 * d + 1]:
            a = sum(1 for ek in e if (ek - x) % d == 0)
            S['two factors: (family, odd d, x)'] += 1
            if d > 1:
                tight('two factors, d > 1', b, half(a) * half(m - a), (e, d, x))
            if b > half(a) * half(m - a):
                fail('two factors', e, d, x, b)


def report(title):
    print('=== ' + title)
    for k in sorted(S):
        print('%10d  %s' % (S[k], k))
    print('prime 3, largest share by m < 7:', {m: ('%d/%d' % (v[0], v[1]), v[2]) for m, v in sorted(THREE_SMALL.items())})
    for k in sorted(TIGHT):
        v = TIGHT[k]
        print('largest left/right for %s: %d/%d = %.4f at %r' % (k, v[0], v[1], v[0] / v[1], v[2]))
    print('failures: %d' % len(FAILS))
    for f in FAILS[:50]:
        print(f)
    sys.stdout.flush()
