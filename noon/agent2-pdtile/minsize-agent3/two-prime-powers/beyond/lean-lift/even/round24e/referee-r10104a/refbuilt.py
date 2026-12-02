# Referee: built pairs. The author's b1, b2, b10, b11, b12 by the referee's count; the referee's pairs with more primes.
import sys, time
import numpy as np
from refpi import Cls, bad_at, bad_at_complex, divisors
from refcase import analyse

def crt(res, mods):
    # one element from its residues
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        q = n // m
        x += r * q * pow(q, -1, m)
    return x % n

def build(cols, mods):
    return [crt([c[i] for c in cols], mods) for i in range(10)]

t0 = time.time()
# check of the criterion against the definition with complex numbers
rng = np.random.default_rng(5); nb = 0
for _ in range(60):
    n = int(rng.choice([45, 63, 135, 105, 225, 315, 99]))
    C = [int(x) for x in rng.integers(0, n, size=int(rng.integers(3, 9)))]
    if rng.random() < 0.5: C = C[:len(C)//2] * 2
    for d in divisors(n):
        a = bad_at(C, d); b = bad_at_complex(C, d)
        assert (a == b).all(), (C, n, d); nb += int(a.sum())
print("criterion against the definition with complex numbers: 60 multisets, every divisor, equal; bad (signing, divisor) pairs:", nb)

def show(name, X, Y, n, expect=None):
    r = analyse(X, Y, n)
    print(f"{name}: Z_{n}: |Pi| = {r['tot']} (A {r['A']}, B {r['B']}, C {r['C']}); case {r['case']}, its number {r['num']}, A1010+ {r['plus']}, referee's {r['mine']}; |O*| = {r['oX']}, {r['oY']}; |N'| = {r['npX']}, {r['npY']}; partners of N'(Y) in step (b): {r.get('partners_b')}" + ("" if expect is None else f"; EXPECTED {expect}: {'MET' if expect == r['tot'] else 'NOT MET'}"), flush=True)
    return r

show("b1 (author's)", [0,0,165,165,330,330,325,325,245,245], [0,0,351,351,297,297,333,333,99,99], 405, 10868)
show("b2 (author's)", [0,0,165,165,330,330,325,325,245,245], [0,0,270,270,135,135,90,90,180,180], 405, 10792)
show("b10 (author's)", [0,0,810,810,405,405,730,730,245,245], [0,0,981,981,747,747,3,3,249,249], 1215, 10916)
show("b11 (author's)", [0,0,810,810,405,405,730,730,245,245], [0,0,495,495,990,990,975,975,735,735], 1215, 10856)
show("b12 (author's)", [0,0,810,810,405,891,730,1,245,731], [0,0,981,981,747,747,3,3,249,249], 1215, 10936)
show("c3's classes (author's)", [54,54,3429,3429,4620,4620,6318,6318,6567,6567], [1468,1468,1540,1540,3322,3322,4636,4636,4861,4861], 8505, 10856)

# the referee's pairs: b10 with X = 0 modulo 5 and residues modulo further primes p; Y = 0 modulo each p, so that the two
# signings of N'(Y) are bad at 5 and at 5p
X243 = [0,0,81,81,162,162,1,1,2,2]; Y243 = [0,0,9,9,18,18,3,3,6,6]; Y5 = [0,0,1,1,2,2,3,3,4,4]; Z0 = [0]*10
def xres(single, swap):
    r = [0]*6; r[single] = 1
    return r + [0, 1] + ([1, 0] if swap else [0, 1])
plan = [(7, 5, False), (11, 0, True), (13, 4, False), (17, 1, True), (19, 3, False), (23, 2, True), (29, 2, False), (31, 3, True)]
which = sys.argv[1:] or ["1", "2", "4"]
for w in which:
    k = int(w); pl = plan[:k]
    mods = [243, 5] + [p for p, _, _ in pl]
    n = 1
    for m in mods: n *= m
    X = build([X243, Z0] + [xres(s, sw) for _, s, sw in pl], mods)
    Y = build([Y243, Y5] + [Z0 for _ in pl], mods)
    exp = {1: 10956, 2: 10996, 4: 11044, 8: 11076}.get(k)
    show(f"r{k} (referee's: b10's 3-trees, X = 0 mod 5, {k} further primes)", X, Y, n, exp)
    print("   X =", X, " Y =", Y, f" [{time.time()-t0:.0f} s]", flush=True)
# case (ii): b1's 3-trees with the same residues
X81 = [0,0,3,3,6,6,1,1,2,2]; Y81 = [0,0,27,27,54,54,9,9,18,18]
for w in which:
    k = int(w); pl = plan[:k]
    pass
    mods = [81, 5] + [p for p, _, _ in pl]
    n = 1
    for m in mods: n *= m
    X = build([X81, Z0] + [xres(s, sw) for _, s, sw in pl], mods)
    Y = build([Y81, Y5] + [Z0 for _ in pl], mods)
    exp = {1: 10908, 2: 10948, 4: 10996, 8: 11028}.get(k)
    show(f"q{k} (referee's: b1's 3-trees, case (ii), X = 0 mod 5, {k} further primes)", X, Y, n, exp)
    print("   X =", X, " Y =", Y, f" [{time.time()-t0:.0f} s]", flush=True)
