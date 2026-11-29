"""The constants of Theorems F and G in exact fractions, with rigorous tails.  usage: consts.py Q  (primes 5..Q exactly)"""
import sys, itertools
from fractions import Fraction as Fr
import mpmath as mp
mp.mp.dps = 40

Q = int(sys.argv[1]) if len(sys.argv) > 1 else 23
primes = [p for p in range(5, 200) if all(p % x for x in range(2, int(p ** 0.5) + 1))]
PS = [p for p in primes if p <= Q]
nxt = [p for p in primes if p > Q][0]
tail_sigma = Fr(16, 15) * Fr(1, 4 ** (nxt - 2))        # sum over primes q > Q of 4^-(q-2) < this
print(f"primes used exactly: {PS}; next prime {nxt}; tail of sigma < {float(tail_sigma):.3e}")


def show(name, x):
    print(f"{name} = {mp.nstr(mp.mpf(x.numerator) / x.denominator, 25)}")


sig = lambda S: sum((Fr(1, 4 ** (q - 2)) for q in S), Fr(0))
pi = lambda q: Fr(1, 2 ** (q - 2))
sigQ = sig(PS)
show("sigma (primes <= Q)", sigQ)

# ---- Theorem F
a = {q: pi(q) * 2 * Fr(1, 4 ** (q - 1)) / (1 - Fr(1, 2 ** (q - 1))) for q in primes[:40]}
P11 = Fr(1)
for q in (5, 7, 11):
    P11 *= 1 + a[q]
lowF = Fr(7, 6) + Fr(5, 8) * sigQ + Fr(5, 12) * (P11 - 1)
Pall = Fr(1)
for q in PS:
    Pall *= 1 + a[q]
# primes > Q: prod(1 + a_q) <= exp(sum a_q), a_q < 2^-(3q-4) * 1.001; sum over q > Q < 2 * 2^-(3*nxt-4)
tail_a = Fr(2, 2 ** (3 * nxt - 4))
upF = Fr(7, 6) + Fr(5, 8) * (sigQ + tail_sigma) + Fr(5, 12) * (Pall * (1 + 2 * tail_a) - 1)
show("sup F lower (depth 1 for q >= 13; sigma without tail)", lowF)
show("sup F upper", upF)
print(f"   width {float(upF - lowF):.3e}")
show("   F with 5 alone, limit", Fr(7, 6) + Fr(5, 8) * Fr(1, 64) + Fr(5, 12) * a[5])
show("   F with 5, 7 alone, limit", Fr(7, 6) + Fr(5, 8) * sig([5, 7]) + Fr(5, 12) * ((1 + a[5]) * (1 + a[7]) - 1))
rec = 1 + Fr(1, 6) + Fr(1, 128) * (1 + Fr(3, 64) / (1 - Fr(1, 16))) + Fr(1, 512) + Fr(4097, 8388608) + Fr(1, 8192)
show("   the third text's limit of the record's family (its formula)", rec)

# ---- Theorem G: fixed point over subsets
H, K = {}, {}
subsets = []
for r in range(len(PS) + 1):
    for S in itertools.combinations(PS, r):
        subsets.append(frozenset(S))
for S in subsets:           # by increasing size, so proper subsets are done
    Sl = sorted(S)
    eh = Fr(0)
    ek = Fr(0)
    pfull = Fr(1)
    for q in Sl:
        pfull *= pi(q)
    for r in range(len(Sl)):
        for N in itertools.combinations(Sl, r):
            N = frozenset(N)
            pr = Fr(1)
            for q in Sl:
                pr *= pi(q) if q in N else 1 - pi(q)
            eh += pr * H[N]
            ek += pr * K[N]
    H[S] = (Fr(5, 8) + sig(S) / 2 + Fr(3, 8) * eh) / (1 - Fr(3, 8) * pfull)
    K[S] = (Fr(3, 4) + Fr(5, 8) * sig(S) + Fr(1, 4) * ek + Fr(1, 8) * (eh + pfull * H[S])) / (1 - pfull / 4)
for S in ([], [5], [7], [5, 7], [5, 7, 11], PS):
    S = frozenset(S)
    print(f"G: primes {sorted(S)}: K = {mp.nstr(mp.mpf(K[S].numerator) / K[S].denominator, 22)}   H = {mp.nstr(mp.mpf(H[S].numerator) / H[S].denominator, 22)}")
print("K_G({5}) =", K[frozenset([5])], "  H_G({5}) =", H[frozenset([5])])
print("K_G({5,7}) =", K[frozenset([5, 7])])
full = K[frozenset(PS)]
tailG = Fr(29, 30) * tail_sigma
show("sup G lower (primes <= Q)", full)
show("sup G upper", full + tailG)
print(f"   width {float(tailG):.3e}")
show("sqrt(pi/2)", Fr(mp.nstr(mp.sqrt(mp.pi / 2), 30)))
show("sqrt(2/pi) * sup G lower", Fr(mp.nstr(mp.sqrt(2 / mp.pi), 35)) * full)
