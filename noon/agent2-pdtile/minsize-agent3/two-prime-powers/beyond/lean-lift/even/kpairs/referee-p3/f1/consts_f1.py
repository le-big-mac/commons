# Copy F1 of the referee of p3: the constants NO3, R1S, R1A, REST, T3S, T3A,
# written from the texts' definitions (root/one §4: patterns, G, N, the product
# formula, the tail 5.5e-5; kconst/one §6: base weights; e1 Lemma 3 (ii) and
# Theorem A (c); w2 Theorem 2 (W) and Theorem 3).  Exact fractions.
# Nothing is imported from the author's or the other texts' programs.
from fractions import Fraction as Fr
import sys

def primes_upto(n):
    return [p for p in range(3, n + 1, 2) if all(p % q for q in range(3, int(p ** 0.5) + 1, 2))]

NMAX = 33

# ---------- plain list of the patterns with N <= NMAX ----------
def list_patterns(nmax):
    out = []
    for P in primes_upto(nmax):
        gmax = nmax - P + 1          # G <= gmax
        smaller = [q for q in primes_upto(P) if q < P]
        # ranks allowed for q: 1 + (j-1)(q-1) <= gmax
        def rec(i, cur):
            if i == len(smaller):
                jP = 1
                while 1 + (jP - 1) * (P - 1) <= gmax:
                    pat = dict(cur); pat[P] = jP
                    out.append(pat)
                    jP += 1
                return
            q = smaller[i]
            rec(i + 1, cur)                      # q absent
            j = 1
            while 1 + (j - 1) * (q - 1) <= gmax:
                cur[q] = j
                rec(i + 1, cur)
                del cur[q]
                j += 1
        rec(0, {})
    return out

def G_of(pat):
    return max(1 + (j - 1) * (p - 1) for p, j in pat.items())

def N_of(pat):
    return G_of(pat) + max(pat) - 1

def base_weight(pat):
    """kconst/one §6: 2^-(G-1) prod 2^-(p-2) (two primes or more);
    2^-(G-1) 4^-(p-2) (prime powers); 17/128 for the pattern 3; 257/32768 for the pattern 5."""
    G = G_of(pat)
    if len(pat) == 1:
        (p, j), = pat.items()
        if p == 3 and j == 1:
            return Fr(17, 128)
        if p == 5 and j == 1:
            return Fr(257, 32768)
        return Fr(1, 2 ** (G - 1)) * Fr(1, 4 ** (p - 2))
    w = Fr(1, 2 ** (G - 1))
    for p in pat:
        w *= Fr(1, 2 ** (p - 2))
    return w

def e1_weight(pi):
    """e1 Lemma 3 (ii) with k >= G, for the pattern {3: rank 1} + pi (pi without 3):
    2^-(G-1) 4^-(q-1) if pi is a prime power of q; 257/131072 for pi = {5: rank 1};
    2^-(G-1) (1/4) prod_{p | m} 2^-(p-2) if pi has two primes or more."""
    G = G_of(pi)
    if len(pi) == 1:
        (q, j), = pi.items()
        w = Fr(1, 2 ** (G - 1)) * Fr(1, 4 ** (q - 1))
        if q == 5:
            w = min(w, Fr(257, 131072))   # "at most 257/131072 if m is a power of 5"
        return w
    w = Fr(1, 2 ** (G - 1)) * Fr(1, 4)
    for p in pi:
        w *= Fr(1, 2 ** (p - 2))
    return w

def w2_weight(pi):
    """w2 Theorem 2 (W) for {3:1, q:rho}; the base weight of {3:1} + pi for two primes or more in pi."""
    G = G_of(pi)
    if len(pi) == 1:
        (q, j), = pi.items()
        if q == 5:
            return Fr(2053, 524288) if G == 1 else Fr(1, 2 ** (G - 1)) / 128
        if G == 1:
            return Fr(3073, 2048) * Fr(1, 4 ** (q - 1))
        return 2 * Fr(1, 2 ** (G - 1)) * Fr(1, 4 ** (q - 1))
    pat = dict(pi); pat[3] = 1
    return base_weight(pat)

# ---------- cnt(N) by the product formula of root/one §4 ----------
def J(q, g):
    return 1 + (g - 1) // (q - 1) if g >= 1 else 0

def count_le(P, g, without3=False):
    """number of patterns with largest prime P and G <= g"""
    if g < 1:
        return 0
    c = J(P, g)
    for q in primes_upto(P):
        if q < P and not (without3 and q == 3):
            c *= 1 + J(q, g)
    return c

def cnt(N, without3=False):
    tot = 0
    for P in primes_upto(N):
        if without3 and P == 3:
            continue
        g = N - P + 1
        tot += count_le(P, g, without3) - count_le(P, g - 1, without3)
    return tot

def main():
    pats = list_patterns(NMAX)
    print("patterns with N <= 33 (plain list):", len(pats))
    # no duplicates
    keys = set(tuple(sorted(p.items())) for p in pats)
    assert len(keys) == len(pats)
    assert all(N_of(p) <= NMAX and N_of(p) % 2 == 1 for p in pats)
    # cnt(N) by list against the formula and against root/one's table
    byN = {}
    for p in pats:
        byN[N_of(p)] = byN.get(N_of(p), 0) + 1
    table = {3: 1, 5: 3, 7: 6, 9: 8, 11: 17, 13: 47, 15: 42, 17: 97, 19: 218, 21: 260}
    for N in range(3, NMAX + 1, 2):
        assert byN.get(N, 0) == cnt(N), (N, byN.get(N), cnt(N))
        if N in table:
            assert table[N] == cnt(N), N
    print("cnt(N) list = formula for N <= 33; = root/one's table for N <= 21: ok")
    print("cnt:", {N: cnt(N) for N in range(3, 35, 2)})

    no3 = [p for p in pats if 3 not in p]
    r1 = [p for p in pats if p.get(3) == 1 and len(p) >= 2]
    pow3 = [p for p in pats if list(p) == [3]]
    r1_one = [p for p in r1 if len(p) == 2]
    r1_more = [p for p in r1 if len(p) >= 3]
    print("kinds: without 3:", len(no3), "; 3 at rank 1 and another prime:", len(r1),
          "(one more prime:", len(r1_one), ", two or more:", len(r1_more), "); powers of 3:", len(pow3),
          "; 3 at rank >= 2 and another prime:", len(pats) - len(no3) - len(r1) - len(pow3))
    # the bijection pi <-> {3:1} + pi keeps G, P, N
    s_no3 = set(tuple(sorted(p.items())) for p in no3)
    for p in r1:
        pi = {q: j for q, j in p.items() if q != 3}
        assert tuple(sorted(pi.items())) in s_no3
        assert N_of(pi) == N_of(p) and G_of(pi) == G_of(p)
    assert len(no3) == len(r1)

    NO3 = sum(base_weight(p) for p in no3)
    R1S = Fr(0); R1A = Fr(0); R1S_one = Fr(0); R1S_more = Fr(0); R1A_one = Fr(0); R1A_more = Fr(0)
    R1base = Fr(0)
    worst = Fr(0)
    for p in r1:
        pi = {q: j for q, j in p.items() if q != 3}
        we = e1_weight(pi); ww = w2_weight(pi); wb = base_weight(p); cap = Fr(1, 2 ** (N_of(p) - 2))
        assert we <= ww <= wb <= cap, (p, we, ww, wb, cap)     # each weight at most the base weight, at most 2^-(N-2)
        assert ww <= 2 * we or len(pi) >= 2, p
        R1S += we; R1A += ww; R1base += wb
        if len(pi) == 1:
            R1S_one += we; R1A_one += ww
        else:
            R1S_more += we; R1A_more += ww
    for p in no3:
        assert base_weight(p) <= Fr(1, 2 ** (N_of(p) - 2)), p
    # the allowance: 35 <= N <= 61 by the formula with 2^-(N-2), and 5.5e-5 for N >= 63
    mid = sum(cnt(N) * Fr(1, 2 ** (N - 2)) for N in range(35, 62, 2))
    TAIL = Fr(55, 1000000)
    REST = mid + TAIL
    T3S = R1S + REST; T3A = R1A + REST

    def show(name, x, claimed=None):
        s = "%-28s = %.15f" % (name, float(x))
        if claimed is not None:
            c = Fr(claimed)
            s += "   text: %s   (fraction - text) = %+.3e  -> text is %s" % (
                claimed, float(x - c), "ABOVE (rounded up)" if c > x else ("BELOW (rounded down)" if c < x else "equal"))
        print(s)
    show("NO3", NO3, "0.014612144")
    show("R1S", R1S, "0.003653036")
    show("R1A", R1A, "0.007177893")
    show("REST", REST, "0.000057317")
    show("  of it 35<=N<=61 (all)", mid)
    show("T3S = R1S + REST", T3S, "0.003710353")
    show("T3A = R1A + REST", T3A, "0.007235210")
    show("NO3 + REST", NO3 + REST, "0.014669461")
    show("NO3 + R1S + REST (U_1*)", NO3 + R1S + REST, "0.0183225")
    show("NO3 + R1A + REST (U_2)", NO3 + R1A + REST, "0.0218474")
    print("R1S == NO3/4 exactly:", R1S == NO3 / 4)
    show("R1S one more prime (3 q^j)", R1S_one, "0.002470")
    show("R1S two or more", R1S_more, "0.001183")
    show("R1A one more prime (3 q^j)", R1A_one, "0.004812")
    show("R1A two or more", R1A_more, "0.002366")
    show("base weights, 3 at rank 1", R1base)
    show("(4/3)(1/8 + T3S)", Fr(4, 3) * (Fr(1, 8) + T3S), "0.171613804")
    show("1/8 + T3S + 0.176773/4", Fr(1, 8) + T3S + Fr(176773, 4000000), "0.172903604")
    print("exact fractions:")
    for name, x in (("NO3", NO3), ("R1S", R1S), ("R1A", R1A), ("REST", REST), ("T3S", T3S), ("T3A", T3A),
                    ("U1", NO3 + R1S + REST), ("U2", NO3 + R1A + REST)):
        print(" ", name, "=", x)

    # what the patterns "3 at rank 1 and another prime" alone need beyond N = 33
    mid3 = sum(cnt(N, without3=True) * Fr(1, 2 ** (N - 2)) for N in range(35, 62, 2))
    show("35<=N<=61, 3 at rank 1 only", mid3)
    # the tail N >= 63, numerically by the formula up to N = 401 (the texts take 5.5e-5 from root/one §4)
    t = Fr(0); t3 = Fr(0)
    for N in range(63, 402, 2):
        t += cnt(N) * Fr(1, 2 ** (N - 2))
        t3 += cnt(N, without3=True) * Fr(1, 2 ** (N - 2))
    show("63<=N<=401, all patterns", t)
    show("63<=N<=401, 3 at rank 1 only", t3)
    print("last term N=401: %.3e ; ratio of the last two terms: %.4f" % (
        float(cnt(401) * Fr(1, 2 ** 399)), float(cnt(401) * Fr(1, 2 ** 399) / (cnt(399) * Fr(1, 2 ** 397)))))

if __name__ == "__main__":
    main()
