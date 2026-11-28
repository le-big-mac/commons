"""c* = supremum of K_other over the family of Proposition B (one element in each nonzero class modulo each prime of a
finite set of odd primes), with a rigorous enclosure.
Formula used (proved in result.md, Statement C1): for a finite set PP of odd primes,
    K_other(PP) = (1/2) * sum over NONEMPTY F subset of PP of P(F) * sigma(F),
    K_same(PP)  = (1/2) * sum over all F of P(F) * sigma(F) + (1/2) * P(empty),
P(F) = prod_{p in F} f_p * prod_{p in PP minus F} (1 - f_p), f_p = 2^-(p-2), sigma(F) = number of DISTINCT subset sums of F.
All arithmetic in integers: common denominator 2^E, E = sum (p-2); weight of F = prod_{p not in F} (2^(p-2) - 1).
Tail (Statement C1(c)): 0 <= c* - K_other(primes <= P) <= (14/3) * 2^-P.
Second, independent evaluation (check): the definition as in the author's below.py (all sign vectors, sets of sums)."""
import sys, itertools
from fractions import Fraction as Fr
sys.setrecursionlimit(10000)
def primes_upto(n): return [p for p in range(3, n + 1) if all(p % q for q in range(2, int(p**0.5) + 1))]

def family(ps):
    """returns (K_other, K_same, nocoinc_other, expected loss in K_other) as Fractions"""
    E = sum(p - 2 for p in ps)
    n = len(ps)
    w_ex = [2**(p - 2) - 1 for p in ps]
    tot = 0      # sum over nonempty F of weight * sigma
    def rec(i, B, w, nonempty):
        nonlocal tot
        if i == n:
            if nonempty: tot += w * bin(B).count("1")
            return
        rec(i + 1, B | (B << ps[i]), w, True)
        rec(i + 1, B, w * w_ex[i], nonempty)
    rec(0, 1, 1, False)
    pempty = 1
    for x in w_ex: pempty *= x
    den = 2**E
    Ko = Fr(tot, 2 * den); Ks = Fr(tot + 2 * pempty, 2 * den)   # sigma(empty) = 1: K_same = (tot + pempty)/2den + pempty/2den
    po = Fr(1); pm = Fr(1)
    for p in ps: po *= 1 + Fr(1, 2**(p - 2)); pm *= 1 - Fr(1, 2**(p - 2))
    noc = (po - pm) / 2
    return Ko, Ks, noc, noc - Ko

def family_by_definition(ps):
    """all F, all sign vectors, the set of the sums over the odd subsets; my own loop, written from the statement."""
    n = len(ps); Ko = Fr(0)
    for mask in range(1, 1 << n):
        F = [ps[i] for i in range(n) if mask >> i & 1]
        pF = Fr(1)
        for i, p in enumerate(ps): pF *= Fr(1, 2**(p - 2)) if mask >> i & 1 else 1 - Fr(1, 2**(p - 2))
        cnt = 0
        for e in itertools.product((1, -1), repeat=len(F)):
            odd = set()
            for sub in range(1, 1 << len(F)):
                if bin(sub).count("1") % 2:
                    odd.add(sum(e[j] * F[j] for j in range(len(F)) if sub >> j & 1))
            cnt += len(odd)
        Ko += pF * Fr(cnt, 2**len(F))
    return Ko

def dec(fr, places, up):
    """decimal string of a Fraction, rounded down (up=False) or up (up=True) at the given number of places"""
    num, den = fr.numerator * 10**places, fr.denominator
    q = num // den
    if up and q * den != num: q += 1
    s = str(q).rjust(places + 1, "0")
    return s[:-places] + "." + s[-places:]

if __name__ == "__main__":
    print("check against the definition (all sign vectors, all odd subsets):")
    for pm in (5, 7, 11, 13, 17):
        ps = primes_upto(pm); a = family(ps)[0]; b = family_by_definition(ps)
        print(f"  primes 3..{pm}: formula {a} ; by definition {b} ; equal: {a == b}")
    print("check with a set that is not an initial segment, with coincidences: ", end="")
    for ps in ([3, 5, 11, 13], [5, 7, 11, 13], [3, 7, 13, 17, 19], [3, 5, 7, 13, 23]):
        a = family(ps)[0]; b = family_by_definition(ps); print(ps, a, a == b, "loss", family(ps)[3], end="; ")
    print()
    P = int(sys.argv[1]) if len(sys.argv) > 1 else 61
    allp = primes_upto(P)
    for n in range(1, len(allp) + 1):
        ps = allp[:n]; Ko, Ks, noc, loss = family(ps)
        tail = Fr(14, 3) / 2**ps[-1]
        print(f"primes 3..{ps[-1]} ({n} primes, {sum(p-1 for p in ps)} elements): K_other in [{dec(Ko, 24, False)}, +tail]; "
              f"tail (14/3)2^-P = {float(tail):.3e}; K_same = {dec(Ks, 18, False)}; without coincidences {dec(noc, 18, False)}; loss {float(loss):.12e}")
        if ps[-1] in (11, 13, 31): print("    exact:", Ko)
    lo = Ko; hi = Ko + tail
    print(f"\nENCLOSURE with the primes up to {allp[-1]}:")
    print("  c* >=", dec(lo, 30, False)); print("  c* <=", dec(hi, 30, True))
    print("  exact lower end: ", lo.numerator, "/ 2^", lo.denominator.bit_length() - 1)
    # the squarefree bound of referee B, and the no-coincidence value in the limit, enclosed
    X = Fr(1); Y = Fr(1); A5 = Fr(0); e2 = Fr(0)
    for p in allp:
        f = Fr(1, 2**(p - 2))
        if p >= 5:
            e2 += f * A5        # sum over pairs p<q of f_p f_q, accumulated
            A5 += f; X *= 1 + f; Y *= 1 - f
    T = Fr(4, 3) / 2**allp[-1]                 # sum of f_p over p > P is at most this
    # upper ends: X_inf <= X * exp(T) <= X (1 + 2T); corr_S >= (1/2) e2 (lower bound: subtracting less is safe)
    sq_hi = Fr(1, 2) + X * (1 + 2 * T) - 1 - e2 / 2
    sq_lo = Fr(1, 2) + X - 1 - (e2 + A5 * T * 2 + T * T) / 2
    print("  squarefree bound 1/2 + prod_{p>=5}(1+f_p) - 1 - corr_S in [", dec(sq_lo, 20, False), ",", dec(sq_hi, 20, True), "]")
    noc_lo = Fr(3, 4) * X - Fr(1, 4) * Y
    noc_hi = Fr(3, 4) * X * (1 + 2 * T) - Fr(1, 4) * Y * (1 - T)
    print("  family without coincidences (3/4)X - (1/4)Y in [", dec(noc_lo, 20, False), ",", dec(noc_hi, 20, True), "]")
    print("  squarefree bound minus c*: between", f"{float(sq_lo - hi):.6e}", "and", f"{float(sq_hi - lo):.6e}")
    print("  loss by coincidences in the limit: between", f"{float(noc_lo - hi):.6e}", "and", f"{float(noc_hi - lo):.6e}")
