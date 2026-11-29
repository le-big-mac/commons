#!/usr/bin/env python3
"""Recompute the finite examples printed in arXiv:2611.00307 and try its six- and
seven-point statements on small cyclic groups.  Written from the paper's statements;
reads no downloaded file.  Usage: python -I check_examples.py [MAXN6] [MAXN7] [extra N for 7 ...]
"""
import itertools
import math
import sys
import time

import numpy as np

TOL = 1e-8
ncheck = 0


def must(cond, what):
    global ncheck
    ncheck += 1
    if not cond:
        print("FAIL:", what)
        raise SystemExit(1)
    print("ok  :", what)


def zeroset(S, N):
    S = sorted(set(x % N for x in S))
    t = np.arange(N)
    v = np.exp(2j * np.pi * np.outer(S, t) / N).sum(axis=0)
    return {int(x) for x in t[1:] if abs(v[x]) < TOL}


def is_spectrum(A, S, N):
    A = sorted(set(a % N for a in A))
    if len(A) != len(set(x % N for x in S)):
        return False
    Z = zeroset(S, N)
    return all(((a - b) % N) in Z for a in A for b in A if a != b)


def periodic(S, N):
    S = set(x % N for x in S)
    return any({(s + t) % N for s in S} == S for t in range(1, N))


def tiles(A, B, N):
    c = [0] * N
    for a in A:
        for b in B:
            c[(a + b) % N] += 1
    return all(x == 1 for x in c)


def sumset(*parts, mod=None):
    out = {0}
    for P in parts:
        out = {a + b for a in out for b in P}
    return {x % mod for x in out} if mod else out


# ---- Theorem 9.5 / Theorem D(ii), Remark 9.6, Proposition 11.3 --------------------
N = 72
S72 = {5, 6, 10, 11, 30, 34, 35, 41, 47, 54, 58, 71}
S72b = {5, 41, 11, 47, 35, 71} | {6, 30, 54} | {10, 34, 58}
Ap = sumset({0, 1, 8, 9, 17, 28}, {0, 36})
must(S72 == S72b, "Theorem D(ii) and Theorem 9.5 print the same twelve-point set")
must(len(Ap) == 12 and is_spectrum(Ap, S72, N), "A' is a spectrum of S'_72 in Z_72")
must(not periodic(S72, N), "S'_72 has no period in Z_72")
must(periodic(Ap, N), "A' is periodic (period 36)")
must(math.gcd(*[(a - b) % N for a in S72 for b in S72 if a != b] + [N]) == 1, "S'_72 is primitive")
must(zeroset(S72, N) == {t for t in range(1, N) if math.gcd(t, N) in (1, 4, 8, 9, 36)},
     "Remark 9.6: zero set of S'_72 = {t : gcd(t,72) in {1,4,8,9,36}}")
must(tiles(Ap, {0, 6, 12, 18, 24, 30}, N), "Proposition 11.3: A' + {0,6,...,30} = Z_72 directly")
runs = sorted(Ap)
nruns = 1 + sum(1 for i in range(1, len(runs)) if runs[i] != runs[i - 1] + 1)
must(nruns == 8, "A' as integers in [0,72) is a union of eight runs")

# ---- Remark 10.15 (N = 36) and all spectra of that S' ------------------------------
N = 36
S36 = {0, 1, 8, 9, 17, 28}
must(is_spectrum(sumset({0, 2}, {0, 12, 24}), S36, N), "Remark 10.15: {0,2}+12Z_36 is a spectrum")
must(is_spectrum(sumset({0, 3, 6}, {0, 18}), S36, N), "Remark 10.15: {0,3,6}+18Z_36 is a spectrum")
must(not periodic(S36, N), "S' = {0,1,8,9,17,28} has no period in Z_36")
B22 = {0, 1, 9, 20, 28, 29}
Z = zeroset(S36, N)
specs = [set((0,) + c) for c in itertools.combinations(sorted(Z), 5)
         if all(((a - b) % N) in Z for a in c for b in c if a != b)]
must(len(specs) > 2, f"S' has {len(specs)} spectra through 0 in Z_36")
must(all(tiles(A, B22, N) for A in specs), "B(2,2) = {0,1,9,20,28,29} complements every one of them")
must(all({(a + 18) % N for a in A} == A or {(a + 12) % N for a in A} == A for A in specs),
     "each has the period 18 or the period 12")

# ---- Remark 7.19 -------------------------------------------------------------------
As = [{2, 12, 14, 24, 26, 36}, {2, 8, 14, 20, 26, 32}, {2, 5, 8, 20, 23, 26},
      {2, 5, 17, 20, 23, 35}, {5, 11, 17, 23, 29, 35}]
must(all(is_spectrum(A, S36, 36) for A in As), "Remark 7.19: A_0..A_4 reduce to spectra of S' mod 36")
must(all(all(b - a != 1 for a in A for b in A) for A in As), "Remark 7.19: no A_i has two consecutive integers")

# ---- Corollary 11.5 (Z_108) --------------------------------------------------------
N = 108
B0 = {0, 1, 8, 9, 17, 28}
T0 = sumset({3, 5}, {0, 12, 24}, mod=36)
T1 = sumset({2, 5, 17}, {0, 18}, mod=36)
A18 = sumset(B0, {0, 36, 72})
S18 = {3 * t for t in T0} | {1 + 3 * t for t in T1} | {2 + 3 * t for t in T1}
must(len(A18) == 18 and len(S18) == 18 and is_spectrum(A18, S18, N), "Corollary 11.5: (A_18, S_18) spectral pair in Z_108")
must(not periodic(S18, N), "Corollary 11.5: S_18 has no period")
must(tiles(A18, {0, 6, 12, 18, 24, 30}, N), "Corollary 11.5: A_18 + {0,6,...,30} = Z_108")

# ---- Remark 9.11 (Z_900) -----------------------------------------------------------
N = 900
A = sumset({0, 36, 72, 108, 144}, {0, 100, 200}, {0, 225})
H = set(range(0, 900, 30))
C1 = {(90 + 180 * i) % N for i in range(5)}
C2 = {(120 + 300 * i) % N for i in range(3)}
C3 = {(150 + 450 * i) % N for i in range(2)}
must(C1 <= H and C2 <= H and C3 <= H and not (C1 & C2) and not (C1 & C3) and not (C2 & C3), "Remark 9.11: three disjoint cosets inside H")
Sp = (H - C1 - C2 - C3) | {(c + 36) % N for c in C1} | {(c + 100) % N for c in C2} | {(c + 225) % N for c in C3}
must(len(A) == 30 and len(Sp) == 30, "Remark 9.11: |A| = |S'| = 30")
must(tiles(A, Sp, N), "Remark 9.11: A + S' = Z_900 directly")
must(is_spectrum(A, Sp, N), "Remark 9.11: (A, S') is a spectral pair")
must(not periodic(A, N) and not periodic(Sp, N), "Remark 9.11: neither A nor S' is periodic")
must({0, 126, 220, 375} <= Sp, "Remark 9.11: 0,126,220,375 lie in S'")

# ---- Proposition 8.2 ---------------------------------------------------------------
must(is_spectrum({0, 2, 4, 6, 8}, {0, 1, 2, 3, 4}, 10) and is_spectrum({0, 2, 4, 6, 18}, {0, 1, 2, 3, 4}, 10),
     "Proposition 8.2: both fibers are spectra of {0,..,4}/10")

print(f"\n{ncheck} checks of printed examples, all passed\n")


# ---- Theorem C on small groups: every primitive k-point set with a spectrum ---------
def digit_box(N, alpha, beta):
    a = 0
    while N % (2 ** (a + 1)) == 0:
        a += 1
    b = 0
    while N % (3 ** (b + 1)) == 0:
        b += 1
    out = set()
    for g in range(N):
        if ((g % 2 ** a) >> (alpha - 1)) & 1:
            continue
        if ((g % 3 ** b) // 3 ** (beta - 1)) % 3:
            continue
        out.add(g)
    return out


def spectral_pairs(N, k, deadline):
    """Yield (S', list of spectra through 0) for every primitive k-subset S' of Z_N
    containing 0 that has a spectrum."""
    W = np.exp(2j * np.pi * np.outer(np.arange(N), np.arange(N)) / N)
    it = itertools.combinations(range(1, N), k - 1)
    nsets = 0
    while True:
        chunk = list(itertools.islice(it, 40000))
        if not chunk:
            break
        if time.time() > deadline:
            raise TimeoutError
        C = np.array(chunk, dtype=np.int64)
        nsets += len(chunk)
        vals = np.ones((len(chunk), N), dtype=complex)
        for j in range(k - 1):
            vals += W[C[:, j], :]
        Zm = np.abs(vals) < TOL
        Zm[:, 0] = False
        rows = np.nonzero(Zm.sum(axis=1) >= k - 1)[0]
        for r in rows:
            S = (0,) + tuple(int(x) for x in C[r])
            if math.gcd(N, *S[1:]) != 1:
                continue
            Z = set(int(t) for t in np.nonzero(Zm[r])[0])
            cand = sorted(Z)
            found = []

            def grow(cur, start):
                if len(cur) == k - 1:
                    found.append(frozenset((0,) + tuple(cur)))
                    return
                for i in range(start, len(cand)):
                    c = cand[i]
                    if all(((c - d) % N) in Z for d in cur):
                        cur.append(c)
                        grow(cur, i + 1)
                        cur.pop()

            grow([], 0)
            if found:
                yield S, found
    spectral_pairs.nsets = nsets


def prime_power_orders(A, N):
    out = set()
    for t in zeroset(A, N):
        e = N // math.gcd(N, t)
        ps = [p for p in range(2, e + 1) if e % p == 0 and all(p % q for q in range(2, int(p ** 0.5) + 1))]
        if len(ps) == 1:
            out.add(e)
    return out


max6 = int(sys.argv[1]) if len(sys.argv) > 1 else 30
max7 = int(sys.argv[2]) if len(sys.argv) > 2 else 24
extra7 = [int(x) for x in sys.argv[3:]]
deadline = time.time() + 240

print("Six points (Theorem 10.11, 10.13, Remark 10.15): N, sets tried, primitive sets with a spectrum, spectra, failures")
tot = 0
for N in range(6, max6 + 1):
    nS = nA = bad = 0
    try:
        for S, specs in spectral_pairs(N, 6, deadline):
            nS += 1
            data = set()
            for A in specs:
                nA += 1
                p2 = N % 2 == 0 and {(x + N // 2) % N for x in A} == A
                p3 = N % 3 == 0 and {(x + N // 3) % N for x in A} == A
                if not (p2 or p3):
                    bad += 1
                    print("   NO PERIOD N/2 or N/3:", N, S, sorted(A))
                data.add(frozenset(prime_power_orders(A, N)))
            if len(data) != 1:
                bad += 1
                print("   spectra with different prime powers:", N, S, data)
            else:
                pp = sorted(next(iter(data)))
                tw = [e for e in pp if e % 2 == 0]
                th = [e for e in pp if e % 3 == 0]
                if len(pp) != 2 or len(tw) != 1 or len(th) != 1:
                    bad += 1
                    print("   prime powers not {2^a, 3^b}:", N, S, pp)
                else:
                    alpha = tw[0].bit_length() - 1
                    beta = round(math.log(th[0], 3))
                    B = digit_box(N, alpha, beta)
                    if len(B) != N // 6 or not all(tiles(A, B, N) for A in specs):
                        bad += 1
                        print("   digit box is not a common complement:", N, S, alpha, beta)
    except TimeoutError:
        print(f"  N={N}: stopped at the time limit; not completed")
        break
    tot += nA
    print(f"  N={N:3d}  sets={spectral_pairs.nsets:8d}  with spectrum={nS:6d}  spectra={nA:7d}  failures={bad}")
print("six-point spectra examined in all:", tot)

print("\nSeven points (Theorem 10.20, Corollary 10.21): N, sets tried, primitive sets with a spectrum, spectra, failures")
tot = 0
for N in list(range(7, max7 + 1)) + extra7:
    nS = nA = bad = 0
    try:
        for S, specs in spectral_pairs(N, 7, deadline):
            nS += 1
            for A in specs:
                nA += 1
                ok = N % 7 == 0 and A == frozenset((N // 7) * i for i in range(7)) and len({s % 7 for s in S}) == 7
                if not ok:
                    bad += 1
                    print("   NOT A COSET OF ORDER 7:", N, S, sorted(A))
    except TimeoutError:
        print(f"  N={N}: stopped at the time limit; not completed")
        break
    tot += nA
    print(f"  N={N:3d}  sets={spectral_pairs.nsets:8d}  with spectrum={nS:6d}  spectra={nA:7d}  failures={bad}")
print("seven-point spectra examined in all:", tot)
