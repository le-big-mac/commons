# pat_l1.py : the patterns prime to 3, counted by (largest prime q, s(e), one prime or more), and listed plainly.
# Words as in R (below/r/result.final.md, part 1, "From R3"): for a pattern e (a finite nonempty set of primes
# with a rank j_p >= 1 each), q its largest prime:
#   s(e) = max_p (j_p - 1)(p - 1),  kappa(e) = s(e) + q - 1,
#   kappa+(e) = kappa(e) for one prime, kappa(e) + 1 for two or more,
#   need(e) = q + 2 s(e), and q + 1 if e has two or more primes and s(e) = 0.
# "prime to 3": every prime of e is at least 5.
from math import comb


def primes_upto(n):
    sv = bytearray([1]) * (n + 1)
    sv[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sv[i]:
            sv[i * i::i] = bytearray(len(sv[i * i::i]))
    return [i for i in range(5, n + 1) if sv[i]]      # primes >= 5 only


def tally_formula(ok):
    """Tally {(kplus, need): number of patterns prime to 3} over all (q, s) with ok(q, s) true.
    ok must be downward closed: if (q, s) is ok then (q, s-1) and (q', s) for every q' < q are.
    Count: the patterns with largest prime q and s(e) <= s number
        F(q, s) = (1 + floor(s/(q-1))) * prod over primes 5 <= p < q of (2 + floor(s/(p-1)));
    those with s(e) = s number F(q, s) - F(q, s-1); exactly one of them has one prime iff (q-1) | s."""
    tal = {}
    qmax = 5
    while ok(qmax + 1, 0) or ok(qmax, 0):
        qmax *= 2
    ps = primes_upto(qmax)
    npairs = 0
    prevF = {}
    s = 0
    while ok(5, s):
        prod = 1                     # product over the primes 5 <= p < q of (2 + floor(s/(p-1)))
        for q in ps:
            if not ok(q, s):
                break
            f = (1 + s // (q - 1)) * prod
            g = f - prevF.get(q, 0)
            prevF[q] = f
            prod *= 2 + s // (q - 1)
            if g:
                npairs += 1
                one = 1 if s % (q - 1) == 0 else 0
                if one:
                    key = (s + q - 1, q + 2 * s)
                    tal[key] = tal.get(key, 0) + 1
                more = g - one
                if more:
                    key = (s + q, q + 2 * s if s >= 1 else q + 1)
                    tal[key] = tal.get(key, 0) + more
        s += 1
    return tal, npairs


def tally_listing(T):
    """Plain listing of every pattern prime to 3 with kappa(e) <= T, from the definitions; the same tally."""
    ps = primes_upto(T + 1)
    tal = {}
    count = 0
    # a pattern is a dict prime -> rank; every prime p of e has j_p (p-1) <= kappa(e) <= T
    def rec(i, chosen):
        nonlocal count
        if i == len(ps):
            if not chosen:
                return
            q = max(p for p, _ in chosen)
            s = max((j - 1) * (p - 1) for p, j in chosen)
            kap = s + q - 1
            if kap > T:
                return
            count += 1
            if len(chosen) == 1:
                kp, need = kap, q + 2 * s
            else:
                kp, need = kap + 1, (q + 2 * s if s > 0 else q + 1)
            tal[(kp, need)] = tal.get((kp, need), 0) + 1
            return
        p = ps[i]
        rec(i + 1, chosen)
        j = 1
        while j * (p - 1) <= T:
            chosen.append((p, j))
            # prune: s >= (j-1)(p-1), q >= p, so kappa >= j(p-1)
            rec(i + 1, chosen)
            chosen.pop()
            j += 1
    rec(0, [])
    return tal, count


def Mlist(rmax):
    """M(r) = C(r, floor(r/2)) for r = 0..rmax."""
    return [comb(r, r // 2) for r in range(rmax + 1)]
