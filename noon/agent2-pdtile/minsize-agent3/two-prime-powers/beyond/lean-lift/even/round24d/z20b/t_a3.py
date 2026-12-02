r"""Z20b, test of Statement 4 (Lemma A10: an even sub-multiset that misses a class, with ONE class of at most ten).
B: the class 0 modulo 5 is D (at most ten elements), the classes 1, 2, 3 have at most four elements, the class 4 is not met
(i = 1); about four in ten of the multisets are then lifted one level of 5 up (all in one class modulo 5, the old classes
modulo 5 become classes modulo 25: i = 2), so that a divisor 5^k m with k < i occurs.
U: an even number (10 to 16) of elements of B.  Modulus prime to 3: 175, 875, 1225, 1925 or 6125, or five times one of the first four.
For EVERY signing eta of U with sum != 0 and EVERY divisor 5^k m (k >= 1, 5 not dividing m) at which eta is bad
(all 2^|U| signings, exact) the program ASSERTS what a4lib.py says: for k < i clause (i) (bad at m, m > 1); for k >= i
clause (ii) at this k piece by piece, with the congruences modulo m added after the reports.
Also ASSERTED: every signing of N'(U) that is bad at no e > 1 prime to 5 has (ii) for some k (so N'(U) = E(U) if |U n D| < 10).
Control (argument 'control'): D has twelve elements, or U meets the class 4; nothing is asserted there, the failures are printed.
usage: t_a3.py SEED NUMBER [control]"""
import sys, random
import numpy as np
from lib3 import *
seed = int(sys.argv[1]); NUM = int(sys.argv[2]); CONTROL = len(sys.argv) > 3
rng = random.Random(seed)
SIG = {r: Signings(r) for r in (10, 12, 14, 16)}

from a4lib import *

def make():
    n = rng.choice((175, 175, 875, 1225, 1925, 6125, 875))
    p5 = 25 if n % 125 else 125
    style = rng.choice(('b', 'b', 'c', 'c', 'a', 'rand', 'same', 'c2', 'mix', 'c3', 'c3'))
    if style == 'c3' and p5 == 25: n = rng.choice((875, 6125)); p5 = 125
    nD = 12 if (CONTROL and rng.random() < 0.5) else 10
    # residues modulo p5 of the elements of D (all 0 modulo 5), and modulo 7
    if style == 'c3': d5 = [0, 25, 50, 75, 100, rng.choice((0, 25, 50))] + [5, 10, 15, 20] + [0] * (nD - 10)
    elif style == 'b': d5 = [5 * (x % 5) for x in range(nD)]
    elif style in ('c', 'c2'): d5 = [0] * 6 + [5, 10, 15, 20] + [0] * (nD - 10)
    elif style == 'a' and p5 == 125: d5 = [25 * (x % 5) for x in range(5)] + [5 + 25 * (x % 5) for x in range(5)] + [0] * (nD - 10)
    elif style == 'same': d5 = [0] * nD
    elif style == 'mix': d5 = [0, 0, 0, 5, 5, 5, 10, 10, 15, 20] + [0] * (nD - 10)
    else: d5 = [5 * rng.randrange(p5 // 5) for _ in range(nD)]
    if p5 == 125 and style in ('b', 'c', 'c2') and rng.random() < 0.5:
        d5 = [x * 5 % 125 for x in d5]                      # the same pattern one level up
    if style == 'c': d7 = [1, 2, 3, 4, 5, 6] + [0] * (nD - 6)
    elif style == 'c3': d7 = rng.choice(([1, 2, 3, 4, 5, 6] + [0] * (nD - 6), [0] * nD, [x % 7 for x in range(nD)]))
    elif style == 'c2': d7 = [1, 2, 3, 4, 5, 6, 0, 0, 0, rng.randrange(7)] + [0] * (nD - 10)
    else: d7 = rng.choice(([0] * nD, [rng.randrange(7) for _ in range(nD)], [x // 2 % 7 for x in range(nD)], [x % 7 for x in range(nD)]))
    B = [(d5[x], d7[x], 0) for x in range(nD)]
    for c in (1, 2, 3):
        size = rng.choice((2, 4, 4, 3))
        st = rng.choice(('same', 'same', 'pairs', 'rand'))
        for x in range(size):
            hi = 0 if st == 'same' else (x // 2) % (p5 // 5) if st == 'pairs' else rng.randrange(p5 // 5)
            s7 = rng.choice((0, 0, x // 2 % 7, rng.randrange(7)))
            B.append((c + 5 * hi, s7, rng.choice((0, 0, x // 2))))
    if CONTROL and nD == 10: B += [(4, 0, 0), (4, 0, 0)]
    mods = [p5, 7] if n in (175, 875) else [p5, 49] if n in (1225, 6125) else [p5, 7, 11]
    def val(t):
        res = [t[0], t[1]] if len(mods) == 2 else [t[0], t[1], t[2] % 11]
        if mods[1] == 49: res[1] = t[1] + 7 * (t[2] % 7)
        return crt(res, mods)
    Di = [x for x in range(len(B)) if B[x][0] % 5 == 0]; Ri = [x for x in range(len(B)) if B[x][0] % 5]
    keepD = Di if rng.random() < 0.75 else rng.sample(Di, rng.choice((8, 9, 6, 5, 7)))
    rng.shuffle(Ri)
    sizes = [z for z in (16, 14, 12, 10) if 0 <= z - len(keepD) <= len(Ri)]
    if not sizes: return None
    size = rng.choice(sizes)
    Ui = keepD + Ri[:size - len(keepD)]
    T = [B[x] for x in Ui]
    if style not in ('c', 'c2') and rng.random() < 0.3:
        T = [(t[0], pos % 7, t[2]) for pos, t in enumerate(T)]
    U = [val(t) for t in T]
    if n in (175, 875, 1225, 1925) and rng.random() < 0.4:
        U, n = lift(U, n); return U, n, style, 2
    return U, n, style, 1

tot = dict(Np=0, E=0, a=0, b=0, c=0, fail=0, one=0, two=0); done = 0; nfail = 0; bysize = {}; lifted = 0
while done < NUM:
    got = make()
    if got is None: continue
    U, n, style, lev = got
    c = check4(U, n, lev, SIG); done += 1; lifted += lev == 2
    for k in tot: tot[k] += c[k]
    bysize[len(U)] = bysize.get(len(U), 0) + 1
    if c['fail']:
        nfail += 1
        if nfail <= 3: print('FAIL', sorted(U), 'on Z_%d' % n, 'i =', lev, c, flush=True)
print('seed %d%s: %d sub-multisets U (by size: %s; with i = 2: %d); signings of N\'(U): %d; of the kind E: %d; pairs (signing, divisor 5^k m): %d with k < i, %d with k >= i; pairs (signing, structure) met: (a) %d, (b) %d, (c) %d; failures: %d in %d multisets'
      % (seed, ' CONTROL' if CONTROL else '', done, sorted(bysize.items()), lifted, tot['Np'], tot['E'], tot['one'], tot['two'], tot['a'], tot['b'], tot['c'], tot['fail'], nfail))
if not CONTROL: assert tot['fail'] == 0
