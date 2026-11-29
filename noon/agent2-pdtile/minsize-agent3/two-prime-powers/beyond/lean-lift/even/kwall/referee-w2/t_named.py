# 1. validation of the method by cells against the direct method; 2. the named decorations of W2's statements 2 and 7;
# 3. Proposition 1 (iii) with n_1 odd.
import random, sys
from ev import *
from chk import *

rng = random.Random(20261128)
print('== validation: by cells against all signings ==')
nv = Counter()
for d, tries in ((75, 400), (147, 120), (15, 200), (21, 100), (105, 100), (175 * 3, 40)):
    m = d // 3
    m0 = m // rad(m)
    for _ in range(tries):
        r = rng.randint(4, 13)
        # shaped: few cells, pairs likely, so that events are not always empty
        cs = rng.sample(range(m0), min(m0, rng.randint(1, 3))) if m0 > 1 else [0]
        if rng.random() < 0.7 and 0 not in cs:
            cs[0] = 0
        D = []
        while len(D) < r:
            c = rng.choice(cs)
            y = (c + m0 * rng.randrange(m // m0)) % m
            b = crt3(rng.randrange(3), y, m)
            D.append(b)
            if rng.random() < 0.6 and len(D) < r:
                D.append(b)
        a = direct(D, d)
        b2 = by_cells(D, d)
        assert a[1:] == b2, (D, d, a, b2)
        F = [x % m for x in D if x % 3 != 2]
        assert pnew_direct(F, m) == by_cells(F, m, layer=False)[0], (F, m)
        nv[d] += 1
        nv[(d, 'E>0')] += a[0] > 0
print('agree on', dict(nv))

print('== named decorations ==')
named = [
    ('Fact (statement 2), layers (2,8)', [2, 2, 8, 8, 11, 11, 14, 14, 10, 10], 15),
    ('minus it, layers (8,2)', [(-b) % 15 for b in [2, 2, 8, 8, 11, 11, 14, 14, 10, 10]], 15),
    ('7(A)', [1, 1, 4, 4, 7, 7, 13, 13, 5, 5], 15),
    ('7(C)', [1, 10, 16, 20, 31, 40, 45, 46, 50, 55, 61], 75),
    ('7(D) from facts.out', [10, 10, 40, 40, 50, 50, 51, 51, 55, 55, 70, 70], 75),
    ('7(E) from facts.out', [1, 1, 4, 4, 10, 10, 13, 13, 14, 14, 16, 16, 19, 19], 21),
    ('7(F) from facts.out', [1, 2, 3, 4, 6, 7, 8, 9, 10, 10, 11, 12, 13, 14], 15),
    ('G of facts.out (e1 referee, layers (2,2))', [5, 6, 10, 15, 21, 35, 36, 45, 51, 55, 66], 75),
]
for name, D, d in named:
    m = d // 3
    r = len(D)
    tot, e0, e1 = direct(D, d)
    F = [b % m for b in D if b % 3 != 2]
    pF = Fr(pnew_direct(F, m), 2 ** len(F))
    n = [sum(1 for b in D if b % 3 == t) for t in range(3)]
    fails, stats = [], {}
    rec = check(D, d, fails, stats, 'named', use_cells=False)
    print(name, 'D =', sorted(D), 'on Z_%d' % d, 'r =', r, 'layers', (n[1], n[2]))
    print('    P(E) =', Fr(tot, 2 ** r), ' P(E0) =', Fr(e0, 2 ** r), ' P(E1) =', Fr(e1, 2 ** r),
          ' P(v_m(F) new, parity) =', pF, ' k =', rec['k'], ' odd cells:', rec.get('odd'), ' cand:', rec.get('cand'),
          ' failures of W2 checks:', [f[0] for f in fails])

print('== Proposition 1 (iii) read with n_1 odd (the statement says "n_1 arbitrary") ==')
for D in ([1, 7, 13, 14, 5, 3, 6, 12], [1, 7, 13, 14, 5, 3, 6, 12, 0, 0]):
    d = 15
    r = len(D)
    n = [sum(1 for b in D if b % 3 == t) for t in range(3)]
    tot, e0, e1 = direct(D, d)
    print('D =', D, 'on Z_15, r =', r, 'n_0, n_1, n_2 =', n, ': P(E) =', Fr(tot, 2 ** r), 'P(E0) =', Fr(e0, 2 ** r),
          'P(E1) =', Fr(e1, 2 ** r))
# every decoration on Z_15 with n_2 even, n_1 odd, n_1 + n_2 <= 7, n_0 <= 5, by the counts at the places: random sample
cnt = Counter()
for _ in range(3000):
    n1 = rng.choice([1, 3, 5])
    n2 = rng.choice([x for x in (0, 2, 4, 6) if n1 + x <= 7])
    n0 = rng.randint(0, 6)
    D = [crt3(1, rng.randrange(5), 5) for _ in range(n1)] + [crt3(2, rng.randrange(5), 5) for _ in range(n2)] + \
        [crt3(0, rng.randrange(5), 5) for _ in range(n0)]
    tot, e0, e1 = direct(D, 15)
    cnt['decorations'] += 1
    cnt['E1>0'] += e1 > 0
    cnt['E0>0'] += e0 > 0
print('random on Z_15 with n_1 odd, n_2 even, n_1 + n_2 <= 7:', dict(cnt))
