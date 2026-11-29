"""Referee copy B: Statement 3 (a), (c), the chain values, the examples of section 7, and the constants of (b)."""
import sys, time
from fractions import Fraction as Fr
from engB import analyse, float_check, NS, primes_of

def crt(i, x):
    return next(y for y in range(35) if y % 5 == i and y % 7 == x)

def show(name, D, L, mode='sums', ns=True):
    t = time.time(); a = analyse(D, L, mode)
    print(f"{name}\n   D = {sorted(D)} on Z_{L}, {a['r']} elements, mode {mode}")
    print(f"   K_same = {a['K_same']} = {float(a['K_same']):.10f}; K_other = {a['K_other']}")
    print("   shares N_d (new at d, parity of r): " + ", ".join(f"{d}: {s}" for d, s in a['N'].items() if s) )
    print("   shares C_d (met at d and at no proper divisor, parity of r): " + ", ".join(f"{d}: {s}" for d, s in a['C'].items() if s))
    print("   v_d exists with the parity of r: " + ", ".join(f"{d}: {s}" for d, s in a['Epar'].items() if d > 1))
    if ns:
        out = []
        for p in primes_of(L):
            e = 1
            while L % p ** e == 0: out.append(f"NS({p},{e}) = {NS(D, L, p, e)}"); e += 1
        print("   " + "; ".join(out))
    print(f"   ({time.time() - t:.1f} s)", flush=True)
    return a

chain5 = [7 * i for i in (1, 2, 3, 4) for _ in range(2)]          # on Z_35: the chain of pairs of depth 1 for 5
chain7 = [5 * x for x in range(1, 7) for _ in range(2)]           # on Z_35: the chain of pairs of depth 1 for 7
prod = chain5 + chain7

print("== float check of the divisibility criterion (random signings, every divisor, every primitive root) ==")
for D, L in ((prod, 35), ([25, 50, 75, 100, 125, 150, 21, 56, 91, 126, 161], 175), ([5, 10, 15, 20, 1, 6, 11, 16, 21, 2, 2, 3, 3, 4, 4], 25)):
    print("   Z_%d: disagreements %d, existing values met %d" % ((L,) + float_check(D, L, 100)))

print("== chains ==")
a = show("chain of pairs for 5, depth 1, on Z_5", [1, 1, 2, 2, 3, 3, 4, 4], 5, 'signs'); assert a['K_same'] == Fr(129, 128)
a = show("chain of pairs for 5, depth 2, on Z_25", [1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 10, 10, 15, 15, 20, 20], 25, 'signs'); print("   claimed 2065/2048:", a['K_same'] == Fr(2065, 2048))
a = show("chain of pairs for 7, depth 1, on Z_7", [x for x in range(1, 7) for _ in range(2)], 7, 'signs'); print("   claimed 2049/2048:", a['K_same'] == Fr(2049, 2048))
a = show("chain for 5 alone on Z_35", chain5, 35, 'signs'); a = show("chain for 7 alone on Z_35", chain7, 35, 'signs')

print("== Statement 3 (a): the product, both modes ==")
a1 = show("product, by the sums of the pairs", prod, 35, 'sums')
a2 = show("product, all 2^20 signings", prod, 35, 'signs')
print("   the two modes agree:", a1 == a2, "; claimed 264321/262144:", a1['K_same'] == Fr(264321, 262144), "; (129/128)(2049/2048) =", Fr(129, 128) * Fr(2049, 2048), "; N_35 = 1/262144:", a1['N'][35] == Fr(1, 262144))

print("== Statement 3 (c): the overlay ==")
ovA = [crt(i, 1) for i in (1, 2, 3, 4) for _ in range(2)] + [crt(0, x) for x in range(2, 7) for _ in range(2)]
b1 = show("overlay: pairs at (i mod 5, 1 mod 7), i = 1..4, and at (0 mod 5, x mod 7), x = 2..6", ovA, 35, 'sums')
b2 = show("the same, all 2^18 signings", ovA, 35, 'signs')
print("   the two modes agree:", b1 == b2, "; claimed 132153/131072:", b1['K_same'] == Fr(132153, 131072))
print("   overlay minus product: K_same", b1['K_same'] - a1['K_same'], "; at 5:", b1['N'][5] - a1['N'][5], "; at 7:", b1['N'][7] - a1['N'][7], "; at 35:", b1['N'][35] - a1['N'][35])
ovB = [crt(1, x) for x in range(1, 7) for _ in range(2)] + [crt(j, 0) for j in (2, 3, 4) for _ in range(2)]
show("the other overlay: pairs at (1, x), x = 1..6, and at (j, 0), j = 2, 3, 4", ovB, 35, 'sums')
show("overlay with all six classes of 7 (a pair at (0,1) added)", ovA + [crt(0, 1)] * 2, 35, 'sums')

print("== section 7, examples ==")
show("(1) pattern 25 at 1/1024, level 1 of 5 silent", [5, 10, 15, 20, 1, 6, 11, 16, 21, 2, 2, 3, 3, 4, 4], 25, 'signs')
show("(2) Z_175, 1/512 at 175 with two cells", [25, 50, 75, 100, 125, 150, 21, 56, 91, 126, 161], 175, 'signs')
show("ten singles on Z_35 (the brief's 257/256)", [7, 14, 21, 28, 5, 10, 15, 20, 25, 30], 35, 'signs')
show("fours for 5 on Z_35", [7 * i for i in (1, 2, 3, 4) for _ in range(4)], 35, 'sums')
show("climb start of the author: [1,1,6,6,7,7,11,11,14,14,16,16,26,26,28,28,31,31]", [1, 1, 6, 6, 7, 7, 11, 11, 14, 14, 16, 16, 26, 26, 28, 28, 31, 31], 35, 'sums')

print("== Statement 3 (b): the constants ==")
def kappa(p): return Fr(2, 4 ** (p - 1)) / (1 - Fr(1, 2 ** (p - 1)))
for p in (5, 7, 11, 13): print(f"   kappa_{p} = {kappa(p)}")
P3 = (1 + kappa(5)) * (1 + kappa(7)) * (1 + kappa(11))
print("   (1+k5)(1+k7)(1+k11) =", P3, "= %.13f" % float(P3), "; claimed 11621040299/11519262720:", P3 == Fr(11621040299, 11519262720))
print("   times 7/6 =", P3 * Fr(7, 6), "(the second text's Theorem A has 11621040299/9873653760)")
def is_prime(n): return n > 1 and all(n % q for q in range(2, int(n ** .5) + 1))
full = Fr(1)
for p in range(5, 200):
    if is_prime(p): full *= 1 + kappa(p)
print("   product over the primes 5 <= q < 200 of (1 + kappa_q) = %.13f (claimed 1.0088355455); the primes above 200 add less than %.1e" % (float(full), 2 * 4.0 ** -200 * 200))
import itertools
print("   signed sums of the nonempty subsets of {5, 7, 11}:", sorted(set(sum(s * q for s, q in zip(sg, sub)) for k in (1, 2, 3) for sub in itertools.combinations((5, 7, 11), k) for sg in itertools.product((1, -1), repeat=k))))
print("   with 13: vanishing signed sums of subsets of {5,7,11,13}:", [(sub, sg) for k in (1, 2, 3, 4) for sub in itertools.combinations((5, 7, 11, 13), k) for sg in itertools.product((1, -1), repeat=k) if sum(s * q for s, q in zip(sg, sub)) == 0 and sg[0] == 1])
