# kinds2145.py -- exact K_other, by all signings (ulib.py), of decorations on Z_2145 and on multiples of it that
# differ from the family's member by one move.   usage: kinds2145.py part nparts
import sys, time
from fractions import Fraction
from ulib import K_values
L = 2145
FAM = Fraction(21058579, 33554432)
a3 = [715 * t for t in (1, 2)]; a5 = [429 * t for t in range(1, 5)]
a11 = [195 * t for t in range(1, 11)]; a13 = [165 * t for t in range(1, 13)]
fam = a3 + a5 + a11 + a13
def res(x): return (x % 3, x % 5, x % 11, x % 13)
def repl(old, new):
    D = list(fam); D[D.index(old)] = new % L; return D
cases = [
 # a single of 13 moved by a multiple of 13: it becomes nonzero modulo another prime (a class there gets two elements)
 ("moved: 165 -> 165+13*15 (nonzero mod 11 too)", L, repl(165, 165 + 13 * 15)),
 ("moved: 165 -> 165+13*33 (nonzero mod 5 too)", L, repl(165, 165 + 13 * 33)),
 ("moved: 165 -> 165+13*55 (nonzero mod 3 too)", L, repl(165, 165 + 13 * 55)),
 ("moved: 165 -> 165+13 (nonzero mod 3, 5, 11 too)", L, repl(165, 165 + 13)),
 # a single of 11 moved by a multiple of 11; a single of 5 moved by a multiple of 5; a single of 3 moved by a multiple of 3
 ("moved: 195 -> 195+11*15 (nonzero mod 13 too)", L, repl(195, 195 + 11 * 15)),
 ("moved: 429 -> 429+5*33 (nonzero mod 13 too)", L, repl(429, 429 + 5 * 33)),
 ("moved: 429 -> 429+5*39 (nonzero mod 11 too)", L, repl(429, 429 + 5 * 39)),
 ("moved: 715 -> 715+3*55 (nonzero mod 13 too)", L, repl(715, 715 + 3 * 55)),
 ("moved: 715 -> 715+3*65 (nonzero mod 11 too)", L, repl(715, 715 + 3 * 65)),
 # one element removed
 ("removed: one single of 13", L, [x for x in fam if x != 165]),
 ("removed: one single of 11", L, [x for x in fam if x != 195]),
 # two elements moved so that two classes of 13 swap into a doubled class and an empty class
 ("moved: 165 -> 330 (class of 13 doubled, another empty)", L, repl(165, 330)),
 # one extra element (29 elements)
 ("extra: 165 (a class of 13 doubled)", L, fam + [165]),
 ("extra: 195 (a class of 11 doubled)", L, fam + [195]),
 ("extra: 429 (a class of 5 doubled)", L, fam + [429]),
 ("extra: 715 (two elements = 1 mod 3: shape leaves (S11))", L, fam + [715]),
 ("extra: 1 (nonzero modulo all four primes)", L, fam + [1]),
 ("extra: 0", L, fam + [0]),
 # two extra elements (30): a class tripled
 ("extra: 165, 165 (a class of 13 tripled)", L, fam + [165, 165]),
 ("extra: 195, 195 (a class of 11 tripled)", L, fam + [195, 195]),
 ("extra: 429, 429 (a class of 5 tripled)", L, fam + [429, 429]),
 # multiples of the modulus: lifts (single structure kept) and an extra element that is 0 mod 2145 but not 0
 ("Z_10725 (5*2145): family lifted, x -> x + 2145*(x mod 5 stays)", 5 * L, [x + L * ((7 * i) % 5) for i, x in enumerate(fam)]),
 ("Z_6435 (3*2145): family lifted", 3 * L, [x + L * (i % 3) for i, x in enumerate(fam)]),
 ("Z_10725: family lifted + extra 2145 (0 mod 2145, not 0)", 5 * L, [x + L * ((3 * i) % 5) for i, x in enumerate(fam)] + [L]),
]
if __name__ == "__main__":
    part, nparts = int(sys.argv[1]), int(sys.argv[2])
    for i, (name, LL, D) in enumerate(cases):
        if i % nparts != part: continue
        t0 = time.time()
        s, o, ex, fp = K_values(LL, D)
        cls = {p: sorted(sum(1 for x in D if x % p == t) for t in range(1, p)) for p in (3, 5, 11, 13)}
        print("%s | Z_%d, %d elements | K_other = %s = %.10f | family minus it = %s = %.3e | K_same = %s | sizes of nonzero classes %s | values at %s | %.0f s"
              % (name, LL, len(D), o, float(o), FAM - o, float(FAM - o), s,
                 {p: (c if len(set(c)) > 1 else "all %d" % c[0]) for p, c in cls.items()},
                 sorted(d for d, p in ex.items() if p), time.time() - t0), flush=True)
