"""Referee B: Proposition B's numbers again, from the text's description (section 8), with a program of my own.
The family: one element in each nonzero class modulo each prime of a set; by the text (resting on Proposition P of the second
text, which I do not check here) V = v_1 + { sum_{p in S} e_p p : S subset of F }, F the set of primes that fire (independently,
probability f_p = 2^-(p-2)), e_p = +-1 uniform; r is even, a value has the other parity iff #S is odd.
K_other = E #{distinct sums over the odd subsets S of F}.  Exact fractions."""
import sys
from fractions import Fraction as Fr
from itertools import combinations, product

def k_other(primes):
    tot = Fr(0)
    n = len(primes)
    for mask in range(1 << n):
        F = [primes[i] for i in range(n) if mask >> i & 1]
        if not F:
            continue
        pr = Fr(1)
        for i, p in enumerate(primes):
            f = Fr(1, 2 ** (p - 2))
            pr *= f if mask >> i & 1 else 1 - f
        cnt = 0
        k = len(F)
        # fix e of the first prime to +1 (the map e -> -e maps the set of sums to its negative)
        for signs in product((1, -1), repeat=k - 1):
            e = (1,) + signs
            sums = {0: 1}          # value -> bitmask of parities reached (1 = even #S, 2 = odd #S)
            for p, s in zip(F, e):
                new = dict(sums)
                for v, par in sums.items():
                    w = v + s * p
                    sw = ((par & 1) << 1) | ((par & 2) >> 1)
                    new[w] = new.get(w, 0) | sw
                sums = new
            cnt += sum(1 for par in sums.values() if par & 2)
        tot += pr * Fr(cnt, 2 ** (k - 1))
    return tot

if __name__ == '__main__':
    allp = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
    for n in (3, 4, 5, 6, 8, 10):
        if len(sys.argv) > 1 and n > int(sys.argv[1]):
            break
        k = k_other(allp[:n])
        s = f"{k}" if k.denominator < 10 ** 12 else ""
        print(f"primes {allp[:n]}: {sum(p - 1 for p in allp[:n])} elements, K_other = {float(k):.10f} {s}", flush=True)
