# Referee's test at the level of the classes (their thirds), for sizes up to 14: Lemma G, x <= X^B_n, and the third text's
# bounds for the first-layer events at the powers of 3 with the finer xi(n) (what Theorem P needs), exact fractions.
# usage: mytest2.py seed seconds x
import sys, time
src = open('mytest.py').read(); exec(src[:src.index("if mode == 'three'")])
from itertools import product
def classdata(B, L3):
    n = len(B); S = signs(n); ds = [d for d in divisors(L3) if d % 3 == 0]
    mask = np.zeros(2**n, dtype=np.int64)
    for k_, d in enumerate(ds):
        A = S @ redmat(d)[np.array(B, dtype=np.int64) % d]
        mask |= (~np.any(A != 0, axis=1)).astype(np.int64) << k_
    sg = S.sum(1).astype(np.int64)
    cnt = Counter(zip(mask.tolist(), sg.tolist()))
    p3 = sum(1 << k_ for k_, d in enumerate(ds) if all(d % q for q in (5, 7, 11, 13)))
    return cnt, p3, ds
def blocks(n, L3):
    a3 = 0
    while L3 % 3**(a3+1) == 0: a3 += 1
    for _ in range(200):
        out = []
        while len(out) < n:
            y = rng.randrange(L3); ch = rng.random()
            if ch < .35 and a3: s = L3 // 3**rng.randint(1, a3); out += [(y + j*s) % L3 for j in range(3)]
            elif ch < .5 and L3 % 5 == 0: out += [(y + j*L3//5) % L3 for j in range(5)]
            elif ch < .6 and L3 % 15 == 0: out += [(y + j*L3//5) % L3 for j in range(1, 5)] + [(y + L3//3) % L3, (y + 2*L3//3) % L3]
            elif ch < .65 and L3 % 7 == 0: out += [(y + j*L3//7) % L3 for j in range(7)]
            elif ch < .75 and a3: s = L3 // 3**rng.randint(1, a3); out += [(y + j*s) % L3 for j in range(3)]*2
            else: out += [y]*2
        if len(out) == n: return out
    return [rng.randrange(L3) for _ in range(n)]
def P_(cnt, n, f): return Fr(sum(v for (m, s), v in cnt.items() if f(m, s)), 2**n)
# the author's example
B = [31, 49, 55, 58, 70, 82, 94, 97, 103, 121]; cnt, p3, ds = classdata(B, 135)
print("example on Z_135: x =", P_(cnt, 10, lambda m, s: m and s), " by divisor (flat there, sum != 0):", {d: str(P_(cnt, 10, lambda m, s, k_=k_: (m >> k_) & 1 and s)) for k_, d in enumerate(ds)}, " X at powers of 3:", P_(cnt, 10, lambda m, s: (m & p3) and s), flush=True)
mods = [9, 27, 81, 45, 135, 15, 63, 225, 105, 315, 243, 405]
szs = [6, 8, 10, 12, 14]
while time.time() - t0 < secs:
    L3 = rng.choice(mods); n1, n2 = rng.choice(szs), rng.choice(szs)
    if L3 > 250 and max(n1, n2) > 12: continue
    Bs = []
    for n in (n1, n2):
        kd = rng.choice(['blocks', 'blocks', 'tri', 'alpha', 'penta', 'pairs', 'few', 'rand'])
        Bs.append(blocks(n, L3) if kd == 'blocks' else third(n, L3, kd)); kinds['class ' + kd] += 1
    if len(Bs[0]) != n1 or len(Bs[1]) != n2: continue
    (ca, p3, ds), (cb, _, _) = classdata(Bs[0], L3), classdata(Bs[1], L3)
    c1, c2, x1b, x2b, xi1, xi2 = T.c(n1), T.c(n2), T.XB(n1), T.XB(n2), T.xi(n1), T.xi(n2)
    x = [P_(cc_, n, lambda m, s: m and s) for cc_, n in ((ca, n1), (cb, n2))]
    z = [P_(cc_, n, lambda m, s: m and not s) for cc_, n in ((ca, n1), (cb, n2))]
    X3 = [P_(cc_, n, lambda m, s: (m & p3) and s) for cc_, n in ((ca, n1), (cb, n2))]
    tot = 2**(n1 + n2); nZ = nG = nZ3 = nY = nanti = 0
    for (m1, s1), v1_ in ca.items():
        for (m2, s2), v2_ in cb.items():
            if m1 & m2:
                if s1 == 0 and s2 == 0: nZ += v1_*v2_
                else: nG += v1_*v2_
                if s1 + s2 == 0 and s1: nanti += v1_*v2_
                if m1 & m2 & p3:
                    if s1 + s2 == 0: nZ3 += v1_*v2_
                    else: nY += v1_*v2_
    PZ, PG, PZ3, PY = Fr(nZ, tot), Fr(nG, tot), Fr(nZ3, tot), Fr(nY, tot)
    D = (L3, Bs[0], Bs[1])
    for t in (0, 1):
        n = (n1, n2)[t]
        if x[t] > T.XB(n): fail("x > X^B_n", L3, Bs[t])
        if X3[t] > T.xi(n): fail("X > xi(n)", L3, Bs[t])
        if z[t] > T.c(n): fail("z > c", L3, Bs[t])
        note('x, n=%d' % n, x[t], (L3, sorted(Bs[t]))); note('X (powers of 3), n=%d' % n, X3[t], (L3, sorted(Bs[t])))
        stats['classes'] += 1; stats['classes with x > 0'] += (x[t] > 0); stats['classes with x > X at powers of 3'] += (x[t] > X3[t])
    g = x1b*c2 + c1*x2b + x1b*x2b
    if PZ > z[0]*z[1] or PG > x[0]*z[1] + z[0]*x[1] + x[0]*x[1] or PG > g: fail("Lemma G", L3, D)
    h1, h2 = min(Fr(1, 4), c1), min(Fr(1, 4), c2)
    if PZ3 > c1*c2 + xi1*xi2: fail("third text's P(Z) bound", L3, D)
    if PY > max(h1*xi2 + xi1*c2, c1*xi2 + xi1*h2) + xi1*xi2: fail("Lemma 5 bound with the finer xi", L3, D)
    t1v = T.t1(n1, n2); Phi = T.phi(t1v, c1, c2, xi1, xi2)
    lhsI = t1v + PZ3/6 + Fr(7, 6)*PY
    if lhsI > Phi: fail("left side of (I) > Phi", L3, D)
    key = '(%d,%d)' % (min(n1, n2), max(n1, n2))
    note('P(G)/g, sizes ' + key, PG/g, D); note('(I)/Phi, sizes ' + key, lhsI/Phi, D)
    stats['pairs of classes'] += 1; stats['pairs with P(G) > 0'] += (PG > 0); stats['pairs with P(Y_e) > 0'] += (PY > 0)
    stats['pairs with sigma_1 = -sigma_2 != 0, flat at a common d'] += (nanti > 0)
    kinds['sizes ' + key] += 1; kinds['modulus %d' % L3] += 1
print("seed", seed, "seconds", int(time.time() - t0), "failures", fails)
for k_ in sorted(stats): print("  %-70s %d" % (k_, stats[k_]))
for pre in ('sizes', 'modulus', 'class'):
    print("by " + pre + ": " + ", ".join("%s: %d" % (k_[len(pre)+1:], v) for k_, v in sorted(kinds.items()) if k_.startswith(pre + ' ')))
for k_ in sorted(maxes):
    v, D = maxes[k_]; print("largest %-28s %s = %.6f   %s" % (k_, v, float(v), D))
