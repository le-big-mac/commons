"""Referee r10b, second look: (1) the vectors of Lemma H by structure, counted; (2) the factors f(x, y, z) of the proof of
Lemma S+ by brute force and the products that the proof lists; (3) the first referee's four multisets with my counter."""
from itertools import product
from math import comb
from row import analyse, FAIL

def N(r, s):
    return comb(r, (r + s) // 2) if (r + s) % 2 == 0 and abs(s) <= r else 0

def f(x, y, z, u=1):
    # brute force over the signs of the x + y + z elements: sigma_C - sigma_Y = 2u = sigma_C - sigma_Z
    n = 0
    for e in product((1, -1), repeat=x + y + z):
        sc, sy, sz = sum(e[:x]), sum(e[x:x + y]), sum(e[x + y:])
        if sc - sy == 2 * u and sc - sz == 2 * u: n += 1
    assert n == sum(N(x, s) * N(y, s - 2 * u) * N(z, s - 2 * u) for s in range(-x, x + 1))
    return n

print("(1) vectors k (four elements removed) by structure and kind of a = s - k:")
for s in ((4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2)):
    ks = [k for k in product(*[range(min(4, x) + 1) for x in s]) if sum(k) == 4]
    even = [k for k in ks if all((a - b) % 2 == 0 and a - b > 0 for a, b in zip(s, k))]
    zero = [k for k in ks if tuple(sorted((a - b for a, b in zip(s, k)), reverse=True)) in ((5, 5, 2, 2, 0), (10, 2, 2, 0, 0))]
    odd = [k for k in ks if tuple(sorted((a - b for a, b in zip(s, k)), reverse=True)) in ((6, 3, 3, 1, 1), (8, 3, 1, 1, 1), (6, 5, 1, 1, 1), (10, 1, 1, 1, 1))]
    print("   s = %s: all even: %d %s; the exceptions of (b): %d %s; the exceptions of (c): %d %s" % (s, len(even), even, len(odd), odd, len(zero), zero))

print("(2) factors: class of two inside C:", f(2, 0, 0), "; class of four by (y, z):", {(y, z): f(4 - y - z, y, z) for y in (0, 2) for z in (0, 2)},
      "; class of six by (y, z):", {(y, z): f(6 - y - z, y, z) for y in (0, 2, 4) for z in (0, 2, 4) if y + z <= 6}, "; f(2,4,4) =", f(2, 4, 4), "; f(u = -1) equal:", all(f(6 - y - z, y, z, -1) == f(6 - y - z, y, z) for y in (0, 2, 4) for z in (0, 2, 4) if y + z <= 6))
def prod_for(s, kY, kZ):
    p = 1
    for t in range(5):
        x = s[t] - kY[t] - kZ[t]
        if x < 0: return None
        p *= f(x, kY[t], kZ[t])
    return p
for s, evens in (((4, 4, 4, 4, 2), None), ((6, 4, 4, 2, 2), [(2, 2, 0, 0, 0), (2, 0, 2, 0, 0), (4, 0, 0, 0, 0), (0, 2, 2, 0, 0)]), ((6, 6, 2, 2, 2), [(2, 2, 0, 0, 0), (4, 0, 0, 0, 0), (0, 4, 0, 0, 0)]), ((10, 2, 2, 2, 2), [(4, 0, 0, 0, 0)])):
    if evens is None:
        evens = [k for k in product(*[range(min(4, x) + 1) for x in s]) if sum(k) == 4 and all((a - b) % 2 == 0 and a - b > 0 for a, b in zip(s, k))]
        vals = sorted({prod_for(s, a, b) for a in evens for b in evens})
        print("   s = %s: %d ordered pairs of even vectors, products for each u: %s" % (s, len(evens) ** 2, vals))
    else:
        out = []
        for i, a in enumerate(evens):
            for b in evens[i:]:
                out.append("{%s, %s}: %s" % (a, b, prod_for(s, a, b)))
        print("   s = %s: unordered pairs of even vectors, product for each u: %s" % (s, "; ".join(out)))

print("(3) the first referee's four multisets, by my counter:")
for n, B in ((105, [12, 13, 20, 20, 24, 24, 33, 42, 42, 55, 57, 58, 78, 81, 81, 86, 86, 100]),
             (735, [6, 100, 100, 101, 102, 147, 153, 246, 249, 294, 296, 393, 395, 590, 640, 640, 642, 642]),
             (315, [9, 15, 15, 21, 21, 45, 81, 105, 105, 108, 117, 153, 180, 207, 246, 246, 261, 279]),
             (1365, [50, 50, 85, 85, 213, 396, 520, 520, 549, 795, 810, 987, 1083, 1176, 1182, 1220, 1220, 1329])):
    r = analyse(B, n)
    print("   Z_%d: heavy %s, split level of B %s; |S'| = %d, |N'| = %d, |S' u N'| = %d, W = %s, Bad outside F_0 = %d" % (n, r["heavy"], r["j0"], r["S"], r["N"], r["SuN"], r["W"], r["out"]))
print("failures of my assertions on these four:", len(FAIL), FAIL[:3])
