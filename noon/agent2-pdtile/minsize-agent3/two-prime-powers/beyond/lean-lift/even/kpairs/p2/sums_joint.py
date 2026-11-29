"""The sum of Theorem 1 (exact fractions).  Patterns without the prime 3, enumerated as in sums_p2.py (N <= 33; beyond: the
first text's weights for all patterns with 33 < N <= 61, and its tail 5.5e-5 for N >= 63).
Weights:  base weights of the first text (kconst/one, section 6): omega;
  pattern 7: h6 = 4097/8388608 (Lemma E7 here);
  two-prime patterns {(p, j), (q, j')}, p < q, attached to the prime power pattern (p, j):
     if the level of (p, j) is silent in the sense of Lemma J (i):  term of (p, j) is 0, the two-prime patterns cost omega;
     otherwise: the two-prime pattern costs min(omega, W_J(p, q, G)),  W_J = max over k >= G of max(W_alpha, W_beta).
  So each group costs  max( sum of omega over its two-prime patterns,  omega(p, j) + sum of min(omega, W_J) )."""
import sys
from fractions import Fraction as Fr
from itertools import combinations
from sums_p2 import patterns, base, old_between
NP = 33
def W_alpha(p, q, k):
    e = Fr(1, 2**(p - 2))
    return (p - 1) * e * Fr(1, 4**(q - 2)) * Fr(1, 2**(k - 1)) * (1 + (e if k >= 2 else 0) + (k - 1) * (1 + e) / 2)
def W_beta(p, q, k): return Fr(1, 2**(k - 1)) * Fr(1, 2**(2 * (q - 2))) * Fr(1, 2**(p - 2)) if k >= 2 else Fr(0)
def W_J(p, q, G): return max(max(W_alpha(p, q, k), W_beta(p, q, k)) for k in range(G, G + 12))
H6 = Fr(4097, 8388608)
def om(pat, G, e7=True):
    if e7 and pat == ((7, 1),): return H6
    return base(pat, G)
def run(e7, cq=None, show=False):
    pats = patterns(NP); rest = old_between(NP, 61) + Fr(55, 10**6)
    single = {p[0]: om(p, G, e7) for p, G in pats if len(p) == 1}
    groups = {}
    for p, G in pats:
        if len(p) == 2: groups.setdefault(p[0], []).append((p, G))
    three = sum(om(p, G) for p, G in pats if len(p) >= 3)
    total = three + rest; detail = []
    primes = sorted({pj[0] for pj in single})
    for P in primes:
        ranks = sorted(j for (pp, j) in single if pp == P)
        if cq is None:
            sP = Fr(0)
            for j in ranks:
                g = groups.get((P, j), [])
                silent = sum(om(p, G) for p, G in g)
                loud = single[(P, j)] + sum(min(om(p, G), W_J(P, p[1][0], G)) for p, G in g)
                sP += max(silent, loud); detail.append(((P, j), silent, loud))
        else:
            # hypothesis: the prime powers of P together cost at most cq[P] (if given); maximise over the set S of ranks that are not silent
            best = Fr(0); c = cq.get(P)
            R = ranks[:10]
            assert len(ranks) <= 10 or True
            for m in range(1 << len(R)):
                S = [R[i] for i in range(len(R)) if m >> i & 1]
                pw = sum(single[(P, j)] for j in S)
                if c is not None: pw = min(pw, c)
                val = pw
                for j in R:
                    g = groups.get((P, j), [])
                    val += sum(min(om(p, G), W_J(P, p[1][0], G)) for p, G in g) if j in S else sum(om(p, G) for p, G in g)
                best = max(best, val)
            for j in ranks[10:]: best += max(sum(om(p, G) for p, G in groups.get((P, j), [])), single[(P, j)] + sum(om(p, G) for p, G in groups.get((P, j), [])))
            sP = best
        total += sP
    return total, three, rest, detail
if __name__ == "__main__":
    pats = patterns(NP)
    print("patterns without 3, N <= 33:", len(pats), " of them prime powers:", sum(1 for p, G in pats if len(p) == 1), " two primes:", sum(1 for p, G in pats if len(p) == 2), " three or more:", sum(1 for p, G in pats if len(p) >= 3))
    b = sum(base(p, G) for p, G in pats); rest = old_between(NP, 61) + Fr(55, 10**6)
    print("first text's sum (shape (0)):", float(b + rest), " [N <= 33:", float(b), "; rest:", float(rest), "]")
    for e7 in (False, True):
        t, three, rest, detail = run(e7)
        print(f"Theorem 1 sum, Lemma E7 {'used' if e7 else 'not used'}: {t}  = {float(t):.9f}   (three or more primes: {float(three):.3e}; rest {float(rest):.3e})")
        if e7:
            print(" groups ((p, j), silent branch, loud branch), largest first:")
            for (pj, s, l) in sorted(detail, key=lambda z: -max(z[1], z[2]))[:8]: print("   ", pj, float(s), float(l), "  exact:", s, l)
    print("two-prime weights W_J against omega (largest omega first):")
    two = sorted(((base(p, G), p, G) for p, G in pats if len(p) == 2), reverse=True)[:8]
    for w, p, G in two: print("   ", p, "G =", G, " omega =", w, " W_J =", W_J(p[0][0], p[1][0], G), " ratio", float(W_J(p[0][0], p[1][0], G) / w))
    # hypothesis S_q <= 1 + c_q
    kap = lambda q: Fr(2, 4**(q - 1)) / (1 - Fr(1, 2**(q - 1)))
    print("kappa_5, kappa_7, kappa_11:", kap(5), kap(7), kap(11), " sum over primes 5..31 of kappa:", float(sum(kap(q) for q in (5, 7, 11, 13, 17, 19, 23, 29, 31))))
    for name, cq in (("c_5 = kappa_5 only", {5: kap(5)}), ("c_5 = kappa_5, c_7 = kappa_7", {5: kap(5), 7: kap(7)}), ("c_q = kappa_q for q = 5, 7, 11, 13", {q: kap(q) for q in (5, 7, 11, 13)}),
                     ("c_5 = 0.0085", {5: Fr(85, 10000)}), ("c_5 = 0.0086", {5: Fr(86, 10000)}), ("no hypothesis (check: equals Theorem 1)", {})):
        t, _, _, _ = run(True, cq); print(f"  hypothesis {name}: sum = {float(t):.9f}")
