# chain.py : the steps of the argument followed by numbers on REAL perfect packings (where the argument must find no contradiction).
# For a packing c and a prime p it computes, from the definitions alone,
#   l(x, z) = (centres among the cells p steps off along each generator, same layer) + c~(x, z+p) + c~(x, z-p) + c(x, z)
# and checks: (i) c is a perfect packing; (ii) l(x, z) = (M^(p-1) 1)(z) mod p; (iii) for p > (a+2)(a+3): l does not depend on x and
# M l = a 1 + v_p exactly; (iv) then l = 1 everywhere when p = +1 or -1 mod 2(h+1).
import itertools, sys
def w(z, m):
    t = z % (2 * m); return 0 if t in (0, m) else (1 if t < m else -1)
def run(name, elems, add, mul, S, h, c):
    k = len(S); a = k + 1; m = h + 1; ok = True; cset = set(c)
    val = lambda g, z: 1 if (g, z) in cset else 0
    def odd(g, zz):
        t = zz % (2 * m)
        if t in (0, m): return 0
        return val(g, t) if t < m else -val(g, 2 * m - t)
    for g in elems:                                                     # (i)
        for z in range(1, h + 1):
            tot = val(g, z) + sum(val(add(g, s), z) for s in S) + (val(g, z - 1) if z > 1 else 0) + (val(g, z + 1) if z < h else 0)
            assert tot == 1, ('not a packing', name, g, z)
    primes = [p for p in range(3, 200) if all(p % d for d in range(2, int(p ** 0.5) + 1))]; exact = 0; cong = 0
    for p in primes:
        y = [1] * h                                                     # M^(p-1) 1, whole numbers
        for _ in range(p - 1): y = [a * y[i] + (y[i - 1] if i else 0) + (y[i + 1] if i < h - 1 else 0) for i in range(h)]
        ell = {}
        for g in elems:
            for z in range(1, h + 1):
                ell[(g, z)] = sum(val(add(g, mul(p, s)), z) for s in S) + odd(g, z + p) + odd(g, z - p) + val(g, z)
                assert -2 <= ell[(g, z)] <= a + 2
                assert (ell[(g, z)] - y[z - 1]) % p == 0, ('(ii) fails', name, p, g, z); cong += 1
        if p > (a + 2) * (a + 3):
            for z in range(1, h + 1): assert len(set(ell[(g, z)] for g in elems)) == 1, ('(iii) l depends on x', name, p, z)
            l = [ell[(elems[0], z)] for z in range(1, h + 1)]
            Ml = [a * l[i] + (l[i - 1] if i else 0) + (l[i + 1] if i < h - 1 else 0) for i in range(h)]
            assert Ml == [a + w(z + p, m) + w(z - p, m) for z in range(1, h + 1)], ('(iii) M l', name, p); exact += 1
            if p % (2 * m) in (1, 2 * m - 1): assert l == [1] * h, ('(iv)', name, p)
    print('%-34s h = %d, degree %d, %4d centres: a packing; (ii) held at %d cells-and-primes; (iii) and (iv) held for %d primes' % (name, h, k, len(c), cong, exact))
# one layer and two layers on tori, by the two classical rules; and the ladders (pairs of points times a path of odd length)
for n in (1, 2, 3):
    for h in (1, 2):
        L = 2 * n + h; el = list(itertools.product(range(L), repeat=n))
        S = [tuple((sg if i == j else 0) % L for i in range(n)) for j in range(n) for sg in (1, -1)]
        add = lambda g, s, L=L: tuple((x + y) % L for x, y in zip(g, s)); mul = lambda p, s, L=L: tuple((p * x) % L for x in s)
        c = [(g, z) for g in el for z in range(1, h + 1) if (sum((i + 1) * x for i, x in enumerate(g)) + (n + 1) * z) % L == 0]
        run('torus of side %d, %d directions' % (L, n), el, add, mul, S, h, c)
for h in (3, 5, 7, 9):
    c = [(((z // 2) % 2), z) for z in range(1, h + 1, 2)]
    run('two points (a ladder)', [0, 1], (lambda g, s: (g + s) % 2), (lambda p, s: (p * s) % 2), [1], h, c)
