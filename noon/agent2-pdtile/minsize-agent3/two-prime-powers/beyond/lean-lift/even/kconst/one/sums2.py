"""Sub-sums of the new pattern sum, exact fractions over the patterns with N(d*) <= 61, plus the first text's tail 5.5e-5.
weights: prime power p^j: 2^-(G-1) * 4^-(p-2) (pattern 3: 17/128);  composite: 2^-(G-1) * prod_p 2^-(p-2)."""
from fractions import Fraction as Fr
NMAX = 61
def primes_upto(n):
    return [p for p in range(3, n + 1, 2) if all(p % q for q in range(3, int(p**0.5) + 1, 2))]
PR = primes_upto(NMAX); half = Fr(1, 2); TAIL = Fr(55, 10**6)
w = lambda p: Fr(1, 2**(p - 2))
def J(q, g, cap=None):
    j = 1 + (g - 1) // (q - 1)
    return j if cap is None else min(j, cap.get(q, j))
def H(P, g, cap, excl):
    if g < 1 or P in excl: return Fr(0)
    v = J(P, g, cap) * w(P)
    for q in PR:
        if q >= P: break
        if q in excl: continue
        v *= 1 + J(q, g, cap) * w(q)
    return v
def all_patterns(cap=None, excl=()):
    """sum of 2^-(G-1) prod 2^-(p-2) over the patterns with N <= NMAX, ranks capped by cap, primes in excl absent.
    A cap on the rank of q also caps G only through the ranks, which the formula does by counting ranks <= cap."""
    s = Fr(0)
    for P in PR:
        for g in range(1, NMAX - P + 2):
            s += half**(g - 1) * (H(P, g, cap, excl) - H(P, g - 1, cap, excl))
    return s
def prime_powers(cap=None, excl=(), parity=True):
    s = Fr(0)
    for p in PR:
        if p in excl: continue
        j = 1
        while j * (p - 1) + 1 <= NMAX and (cap is None or j <= cap.get(p, j)):
            G = 1 + (j - 1) * (p - 1)
            t = half**(G - 1) * w(p) * (w(p) if parity else 1)
            if parity and p == 3 and j == 1: t = Fr(17, 128)
            s += t; j += 1
    return s
def new_sum(cap=None, excl=()):
    return prime_powers(cap, excl, True) + all_patterns(cap, excl) - prime_powers(cap, excl, False)
S_all = new_sum() + TAIL
print(f"Sigma_new (all patterns)                         < {float(S_all):.6f}   K_even < {1 + float(S_all):.6f}")
S_N3 = S_all - Fr(17, 128)
print(f"without the pattern 3                             < {float(S_N3):.6f}   bound {1 + float(S_N3):.6f}")
S_one = new_sum(cap={3: 1}) + TAIL
print(f"patterns with rank of 3 at most 1                 < {float(S_one):.6f}   bound {1 + float(S_one):.6f}")
S_no3 = new_sum(excl=(3,)) + TAIL
print(f"patterns without the prime 3                      < {float(S_no3):.6f}   bound {1 + float(S_no3):.6f}")
capsf = {p: 1 for p in PR}
S_sf = new_sum(cap=capsf) + TAIL
print(f"squarefree patterns                               < {float(S_sf):.6f}   bound {1 + float(S_sf):.6f}")
S_sf_no3 = new_sum(cap=capsf, excl=(3,))
# squarefree, type EE with Lemma P: 3p gets 5*4^-(p-1) instead of 2^-1 * 2^-(p-2)
gainP = sum(half * w(p) - 5 * Fr(1, 4**(p - 1)) for p in PR if p >= 5)
S_sf_EE = S_sf - gainP
print(f"squarefree, with Lemma P for the patterns 3p      < {float(S_sf_EE):.6f}   bound {1 + float(S_sf_EE):.6f}")
print(f"squarefree, without the pattern 3 (types OO, mixed) < {float(S_sf - Fr(17,128)):.6f}")
print(f"sqrt(pi/2) - 1 = 0.2533141...")
for name, v in [("S_all", S_all), ("S_N3", S_N3), ("S_one", S_one), ("S_no3", S_no3), ("S_sf", S_sf), ("S_sf_EE", S_sf_EE)]:
    print(name, "=", v.numerator, "/", v.denominator if v.denominator < 10**30 else f"(denominator of {len(str(v.denominator))} digits)", f"= {float(v):.10f}")
# cross-check of the capped and excluded sums by a plain list, N <= 19
def plain(nmax, cap=None, excl=()):
    pr = [p for p in primes_upto(nmax) if p not in excl]; tot = Fr(0)
    def rec(i, cur):
        nonlocal tot
        if i == len(pr):
            if cur:
                G = max(1 + (j - 1) * (p - 1) for p, j in cur); P = max(p for p, j in cur)
                if G + P - 1 <= nmax:
                    if len(cur) == 1:
                        p, j = cur[0]; t = half**(G - 1) * w(p)**2
                        if p == 3 and j == 1: t = Fr(17, 128)
                    else:
                        t = half**(G - 1)
                        for p, j in cur: t *= w(p)
                    tot += t
            return
        p = pr[i]; rec(i + 1, cur); j = 1
        while 1 + (j - 1) * (p - 1) + p - 1 <= nmax and (cap is None or j <= cap.get(p, j)):
            rec(i + 1, cur + [(p, j)]); j += 1
    rec(0, []); return tot
NMAX = 19; PR = primes_upto(NMAX)
for cap, excl, name in [(None, (), "all"), ({3: 1}, (), "rank of 3 <= 1"), (None, (3,), "no 3"), ({p: 1 for p in PR}, (), "squarefree")]:
    a = plain(19, cap, excl); b = new_sum(cap, excl)
    print(f"check N<=19, {name}: plain list {float(a):.12f}, formula {float(b):.12f}, equal: {a == b}")
