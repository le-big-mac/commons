# Referee, second look: small recomputations, all exact (fractions, or decimals with 50 digits for the square roots).
import math, itertools, re, glob
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
getcontext().prec = 50
PI = Decimal("3.14159265358979323846264338327950288419716939937510")
s2pi = (2 / PI).sqrt()
PI_LO = Fr(314159265358979323846, 10 ** 20); PI_HI = Fr(314159265358979323847, 10 ** 20)

def is_prime(n):
    return n >= 2 and all(n % k for k in range(2, int(n ** 0.5) + 1))
primes = [p for p in range(3, 400) if is_prime(p)]

print("== (a) Corollary B': products with sqrt(2/pi); decided by 2C^2 < pi*y^2 with rational bounds for pi")
e = lambda p: Fr(17, 128) if p == 3 else Fr(1, 4 ** (p - 2))
RB = 200
pl = [p for p in primes if p < RB]
se = sum(e(p) for p in pl) + Fr(4, 3) * Fr(1, 4 ** (RB - 2))
comp = sum(Fr(2 ** i, 2 ** (q + r - 4)) for i, q in enumerate(pl) for r in pl[i + 1:]) + Fr(4, 3) * Fr(1, 2 ** (RB - 2))
tb = 1 + se + comp
print("Theorem B's sum =", float(tb), " < 1.2375342:", tb < Fr("1.2375342"), " ; exact digits:", Decimal(tb.numerator) / Decimal(tb.denominator))
for C, y in (("1.23754", "0.98741"), ("1.237535", "0.98741"), ("1.2375342", "0.98741"), ("0.74685", "0.5960"), ("1.47092", "1.17363")):
    c, yy = Fr(C), Fr(y)
    verdict = "TRUE" if 2 * c * c < PI_LO * yy * yy else ("FALSE" if 2 * c * c > PI_HI * yy * yy else "undecided")
    print("   sqrt(2/pi) * %s = %s  < %s : %s" % (C, str(s2pi * Decimal(C))[:14], y, verdict))
print("   1 + 0.06282 + 0.19 =", Fr("1.06282") + Fr("0.19"), " < sqrt(pi/2) =", (PI / 2).sqrt(), ":", 2 * (Fr("1.25282")) ** 2 < PI_LO,
      " ; largest threshold with 0.06282: sqrt(pi/2) - 1.06282 =", (PI / 2).sqrt() - Decimal("1.06282"))

print("== (b) Theorem C, K_other, the step for the primes >= 17")
eC = lambda p, j: Fr(17, 128) if (p, j) == (3, 1) else Fr(1, 2 ** ((j + 1) * (p - 1) - 2))
fC = lambda p, j: Fr(1, 2 ** (j * (p - 1) - 1))
cut = {3: 7, 5: 3, 7: 2, 11: 1, 13: 1}
def best(tail):
    opts = {}
    for p in cut:
        opts[p] = []
        for J in itertools.product("so", repeat=cut[p]):
            s = 1 + sum(eC(p, j + 1) for j in range(cut[p]) if J[j] == "s") + tail(p)
            o = sum(fC(p, j + 1) for j in range(cut[p]) if J[j] == "o") + tail(p)
            opts[p].append((s, o))
    bS = bO = Fr(0)
    fl = {p: [(float(s), float(o), s, o) for s, o in opts[p]] for p in cut}
    cand = []
    for ch in itertools.product(*[fl[p] for p in cut]):
        S, O = 1.0, 0.0
        for (s, o, _, _) in ch:
            S, O = S * s + O * o, S * o + O * s
        cand.append((S, O, ch))
    for key in (0, 1):
        top = sorted(cand, key=lambda t: -t[key])[:5]      # exact evaluation of the five largest float values
        for (_, _, ch) in top:
            S, O = Fr(1), Fr(0)
            for (_, _, s, o) in ch:
                S, O = S * s + O * o, S * o + O * s
            if key == 0: bS = max(bS, S)
            else: bO = max(bO, O)
    return bS, bO
tail_exact = lambda p: fC(p, cut[p] + 1) / (1 - Fr(1, 2 ** (p - 1)))
tail_43 = lambda p: Fr(4, 3) * fC(p, cut[p] + 1)
Delta = sum(fC(p, 1) / (1 - Fr(1, 2 ** (p - 1))) for p in primes if p >= 17) + Fr(2, 2 ** 398)
print("Delta = sum over p >= 17 of sum_j f(p,j) =", float(Delta), " < 3.87e-5:", Delta < Fr(387, 10 ** 7))
for name, tail in (("exact tails of the deeper ranks", tail_exact), ("the author's (4/3)-tails", tail_43)):
    bS, bO = best(tail)
    M = max(bS, bO) / (1 - Delta)
    print("   %s: max S = %.8f, max O = %.8f, M = %.6f;  K_other <= O + M*Delta = %.8f < 0.83740: %s;  K_same <= S + M*Delta = %.8f" % (
        name, float(bS), float(bO), float(M), float(bO + M * Delta), bO + M * Delta < Fr("0.83740"), float(bS + M * Delta)))
print("   the text's arithmetic: 0.8373489 + 1.23778*3.87e-5 =", Fr("0.8373489") + Fr("1.23778") * Fr(387, 10 ** 7), "=", float(Fr("0.8373489") + Fr("1.23778") * Fr(387, 10 ** 7)))

print("== (c) numbers of my first report that I had from hand arithmetic")
kap = lambda p: Fr(2, 4 ** (p - 1)) / (1 - Fr(1, 2 ** (p - 1)))
four = math.prod(1 + kap(p) for p in (3, 5, 7, 11))
print("adding 17 to Theorem A's four primes: +", float(four * kap(17)), " ; no vanishing signed sum in {3,5,7,11,17}:",
      not any(sum(a * b for a, b in zip(T, sg)) == 0 for k in range(1, 6) for T in itertools.combinations((3, 5, 7, 11, 17), k) for sg in itertools.product((1, -1), repeat=k)))
allp = Fr(1)
for p in primes[:25]:
    allp *= 1 + kap(p)
print("prod over odd primes below 100 of (1+kappa_p) =", float(allp))
for name, v in (("Z_405 (38529/32768)", Fr(38529, 32768)), ("Z_3645 (38549/32768)", Fr(38549, 32768)), ("Z_25515 (38569/32768)", Fr(38569, 32768)), ("Z_127575 (9645/8192)", Fr(9645, 8192))):
    print("   %-24s = %.7f  above prod_p(1+kappa_p): %s   above (7/6)(121/120) = %.7f: %s" % (name, float(v), v > allp, float(Fr(7, 6) * Fr(121, 120)), v > Fr(7, 6) * Fr(121, 120)))
print("   Z_405 against the product of its own one-prime structures (chain of 3 of depth 4, fours for 5):", float(Fr(597, 512) * Fr(33025, 32768)), Fr(38529, 32768) > Fr(597, 512) * Fr(33025, 32768))
print("   9876481/8388608 - 9645/8192 =", Fr(9876481, 8388608) - Fr(9645, 8192))
print("   ratios: 9645/8192 / 1.47092 =", float(Fr(9645, 8192) / Fr("1.47092")), "; (four-prime supremum)/1.23788 =", float(four / Fr("1.23788")), "; (Z_2835 value)/1.23788 =", float(Fr(157799637, 134217728) / Fr("1.23788")))

print("== (d) counts of my first report, from my output files")
mods = set(); per = {}
for fn in sorted(glob.glob("pat_rand_*.out")):
    txt = open(fn).read()
    m = re.search(r"moduli \[([0-9, ]+)\]", txt)
    ms = [int(x) for x in m.group(1).split(",")]
    mods |= set(ms); per[fn] = len(ms)
    ranks = sorted(set(re.findall(r"\('([so])', (\d+), (\d+)\)", txt)), key=lambda t: (t[0], int(t[1]), int(t[2])))
    print("  ", fn, "moduli", len(ms), " (type, p, rank) met:", " ".join("%s:%s^%s" % t for t in ranks))
print("   distinct moduli of the three shaped pattern runs:", len(mods), sorted(mods))
mods2 = set()
for fn in sorted(glob.glob("c2_shaped_*.out")):
    m = re.search(r"moduli \[([0-9, ]+)\]", open(fn).read())
    mods2 |= set(int(x) for x in m.group(1).split(","))
print("   distinct moduli of the four shaped C2 runs:", len(mods2), sorted(mods2))
tot = {}
for fn in sorted(glob.glob("pat_*.out")):
    m = re.search(r"counts (\{.*\})", open(fn).read())
    c = eval(m.group(1))
    print("  ", fn, "halved-term cases", c["half"], "positive", c["half_pos"], "equality", c["half_eq"], "one cell", c["half_k1"], "more cells", c["half_kmore"])
