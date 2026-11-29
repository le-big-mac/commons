"""Two aimed tests (all checks of test_w1.analyse run on every multiset):
 ns7 M n SEED COUNT      full groups of 7 WITHOUT single elements (rules (E2), (P) of Theorem 6 for q = 7), 21 | M
 ypairs M n1 n2 SEED COUNT   Lemma D on pairs in which the classes have depth >= 1 and are flat away from 3 with a
                             nonzero sum (five pairs modulo 5), so that the last term (c_s - h_s) y_d is in play; 45 | M"""
import sys, random
from fractions import Fraction as Fr
import test_w1 as t
import w1_bounds as w
w.XBAR.update({2: Fr(0), 4: Fr(0), 6: Fr(1, 32), 8: Fr(1, 32)})
for n in range(10, 17, 2):
    tot = w.xi(n)
    for q in w.primes_upto(n):
        pv, _ = w.psi(q, n); lev = (n - 1) // (q - 1)
        tot += pv + ((lev - 1) * Fr(1, 2 ** (q - 1)) * w.top(q, n - 2 * (q - 1)) if lev >= 2 and n - 2 * (q - 1) >= q else 0)
    w.XBAR[n] = tot
mode = sys.argv[1]
if mode == 'ns7':
    M = int(sys.argv[2]); n = int(sys.argv[3]); rng = random.Random(int(sys.argv[4])); cnt = int(sys.argv[5])
    pk3 = 3 ** t.v_p(M, 3); met = 0; pos = 0; eq = 0; big = (Fr(0), None)
    for _ in range(cnt):
        b0 = rng.randrange(pk3); st = 3 ** rng.randrange(t.v_p(M, 3)); pool3 = [b0, (b0 + st) % pk3, (b0 + 2 * st) % pk3]
        sizes = [2] * 7
        for _ in range(n - 14): sizes[rng.choice([0, 0, 1, rng.randrange(7)])] += 1
        base = rng.randrange(7); r3 = []; r7 = []
        for k in range(7):
            v = b0 if rng.random() < 0.85 else rng.choice(pool3)
            for _ in range(sizes[k]):
                r3.append(v if rng.random() < 0.9 else rng.choice(pool3)); r7.append((base + k) % 7)
        comps = [(pk3, r3), (7, r7)]
        for p in t.prime_factors(M):
            if p not in (3, 7):
                pk = p ** t.v_p(M, p); v = rng.randrange(pk); comps.append((pk, [v] * n))
        B = t.crt(M, comps, n); I = t.analyse(B, M)
        assert I.xbar <= w.XBAR[n]
        for (q, i, shape, R, pLs, pL) in I.levels:
            if q == 7 and min(shape) >= 2:
                met += 1; pos += pL > 0
                rule = w.lam(shape, 7, R, False); eq += (pL == rule)
                if pL > big[0]: big = (pL, (shape, R, 'rule', rule, 'with sigma', pLs, 'rule with sigma', w.lam(shape, 7, R, True)))
    print('ns7: Z_%d, n = %d, seed %s: %d multisets, no failure; full groups of 7 without single elements: %d, with P(L) > 0: %d, equal to the rule: %d; largest P(L) = %s at %s'
          % (M, n, sys.argv[4], cnt, met, pos, eq, big[0], big[1]))
else:
    M = int(sys.argv[2]); n1 = int(sys.argv[3]); n2 = int(sys.argv[4]); rng = random.Random(int(sys.argv[5])); cnt = int(sys.argv[6])
    pk3 = 3 ** t.v_p(M, 3); pk5 = 5 ** t.v_p(M, 5)
    def gen_y(n):
        b0 = rng.randrange(pk3)
        c = rng.random()
        if c < 0.6: r3 = [b0] * n                                        # depth = a
        else:
            st = 3 ** rng.randrange(1, t.v_p(M, 3)) if t.v_p(M, 3) > 1 else 1   # branches below the first level if possible
            r3 = [(b0 + rng.choice([0, 0, 1, 2]) * st) % pk3 for _ in range(n)]
        base = rng.randrange(pk5); stq = 5 ** rng.randrange(t.v_p(M, 5))
        if n >= 10:
            r5 = []
            for k in range(5): r5 += [(base + k * stq) % pk5] * 2
            while len(r5) < n: r5.append(rng.choice(r5))
        else:
            v = [(base + k * stq) % pk5 for k in range(rng.choice([1, 1, 2]))]
            r5 = [rng.choice(v) for _ in range(n)]
        return t.crt(M, [(pk3, r3), (pk5, r5)], n)
    pool = {}
    for n in set((n1, n2)):
        pool[n] = []
        for _ in range(50):
            I = t.analyse(gen_y(n), M); I.hist = t.masks(I); pool[n].append(I)
    done = 0; pos = 0; eq = 0; yterm = 0; mx = (Fr(-1), None)
    for _ in range(cnt):
        I1 = rng.choice(pool[n1]); I2 = rng.choice(pool[n2]); num = 0
        for (m1, z1), c1 in I1.hist.items():
            if m1 == 0: continue
            for (m2, z2), c2 in I2.hist.items():
                if m1 & m2 and not (z1 and z2): num += c1 * c2
        pG = Fr(num, I1.N * I2.N)
        def bound(s, d): return s.h * d.x + s.x * (d.z + d.x) + (w.c(s.n) - s.h) * d.y * (1 if s.depth >= 1 else 0)
        s, d = (I1, I2) if I1.depth <= I2.depth else (I2, I1)
        bd = bound(s, d)
        if I1.depth == I2.depth: bd = min(bd, bound(d, s))
        assert pG <= bd, ('D', I1.B, I2.B, M, pG, bd)
        done += 1; pos += pG > 0; eq += (pG == bd and pG > 0); yterm += (s.depth >= 1 and d.y > 0)
        if pG > mx[0]: mx = (pG, bd)
    print('ypairs: Z_%d, sizes (%d, %d), seed %s: pools of 50 (with y > 0: %d, %d; depth >= 1: %d, %d); %d pairs, no failure; P(G) > 0 in %d; equality in %d; pairs in which the last term of Lemma D is positive: %d; largest P(G) = %s (bound %s)'
          % (M, n1, n2, sys.argv[5], sum(1 for I in pool[n1] if I.y > 0), sum(1 for I in pool[n2] if I.y > 0), sum(1 for I in pool[n1] if I.depth >= 1), sum(1 for I in pool[n2] if I.depth >= 1), done, pos, eq, yterm, mx[0], mx[1]))
