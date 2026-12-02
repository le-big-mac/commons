# Referee: an assertion for my own remark (the like of T22's Remark P146' for the top cases of P166 and P148):
#   C sixteen with 3-split (12,2,2), O_K not empty, j_K > j_C:  pairs <= 51432 if j_K > j_X, <= 49168 if j_K <= j_X;
#   C fourteen with 3-split (10,2,2), O_K not empty, j_K > j_C: pairs <= 47972 if j_K > j_X, <= 46068 if j_K <= j_X
# (X the class of twelve, of ten).  Every pair also goes through refpairs.one (the text's case numbers and facts).
import sys, time, random
import numpy as np
import refcount as rc
import refpairs as rp

INF = 10 ** 9


def top_class(rng, n, size):
    a3 = rc.factorize(n).get(3, 0)
    e = n // 3 ** a3
    big = size - 4
    kind = rng.choice(['T', 'T', 'tree', 'tree', 'tree'])
    if kind == 'T' and ((size == 16 and (n // 3) % 45 == 0) or (size == 14 and (n // 3) % 45 == 0)):
        base = rp.T12 if size == 16 else [2, 9, 15, 18, 20, 21, 22, 31, 33, 39]
        f = (n // 3) // 45
        k = rng.choice([c for c in (1, 3, 9) if f % c == 0])
        X = [(3 * c * k * (f // k if rng.random() < 0.5 else 1)) % n for c in base]
        if rc.split3(X, n)[0] is None:
            X = [(3 * c) % n for c in base]
    else:
        Xs = rp.palette_class(rng, n // 3, big, ['tree'])
        X = [(3 * x) % n for x in Xs]
    pal = sorted(set(x % e for x in X)) if e > 1 else [0]

    def el(r3):
        if e == 1:
            return (r3 + 3 * rng.randrange(n // 3)) % n
        re_ = rng.choice(pal) if rng.random() < 0.8 else rng.randrange(e)
        t = rng.randrange(3 ** (a3 - 1))
        r = (r3 + 3 * t) % 3 ** a3
        return next(v for v in range(r, n, 3 ** a3) if v % e == re_)
    a = el(1)
    b = el(2)
    P = [a, a] if rng.random() < 0.85 else [a, el(1)]
    Q = [b, b] if rng.random() < 0.85 else [b, el(2)]
    return X + P + Q


def run(size, seed, seconds, moduli):
    rng = random.Random(seed)
    t0 = time.time()
    ksz = 6 if size == 16 else 8
    cnts = {'j_K > j_X': 0, 'j_K <= j_X': 0, 'other case': 0}
    best = {'j_K > j_X': (-1, None), 'j_K <= j_X': (-1, None)}
    caps = {16: (51432, 49168), 14: (47972, 46068)}[size]
    want = (12, 2, 2) if size == 16 else (10, 2, 2)
    while time.time() - t0 < seconds:
        n = rng.choice(moduli)
        C = top_class(rng, n, size)
        jC, sC, parts = rc.split3(C, n)
        if sC != want:
            continue
        X = [C[k] for k in parts[0]]
        jX = rc.split3(X, n)[0]
        jX = INF if jX is None else jX
        for _ in range(8):
            K = rp.small_class(rng, n, ksz)
            r = rng.random()
            if r < 0.4:
                K = sorted((x - K[0] + rng.choice(C)) % n for x in K)
            elif r < 0.7:
                # K in one class with X modulo the part of n prime to 3, at a level above j_C
                K = sorted((x - K[0] + rng.choice(X)) % n for x in K)
            cnt = rp.one(C, K, n)
            tK = rc.bad_table(K, n)
            fk = rc.facts(K, n, tK)
            jK = INF if fk['j'] is None else fk['j']
            if fk['O'] == 0 or jK <= jC:
                cnts['other case'] += 1
                continue
            word = 'j_K > j_X' if jK > jX else 'j_K <= j_X'
            cap = caps[0] if jK > jX else caps[1]
            assert cnt <= cap, ('REMARK FAILS', C, K, n, cnt, cap, word)
            cnts[word] += 1
            if cnt > best[word][0]:
                best[word] = (cnt, (n, C, K, jC, jX, jK, fk['s']))
    print('reftop.py: C with 3-split %s, sizes (%d, %d), seed %d, moduli %s: %s pairs counted in %d seconds; the two numbers %s asserted in the case (3); no assertion failed'
          % (want, size, ksz, seed, moduli, cnts, time.time() - t0, caps))
    for w, (c, arg) in best.items():
        print('   %s: the largest count %d at %s' % (w, c, arg))


if __name__ == '__main__':
    run(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), [int(x) for x in sys.argv[4].split(',')])
