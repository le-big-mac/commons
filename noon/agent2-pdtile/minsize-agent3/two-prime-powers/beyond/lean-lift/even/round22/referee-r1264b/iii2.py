"""Referee, second look: |III°| on multisets of twenty-two elements with first split (12,6,4), split level 1, built so
that the case is (C2a) (Y three pairs split at level 2, each pair with one residue modulo 3^K; X in one class modulo 9),
with a GENERAL class Z (its elements may differ modulo the other primes).  Lemma A22+ says |III°| <= 18288 there, and
Remark E2 (2) says |III°| <= 18192 whenever 81 does not divide n (mode few: K = 3, any structure of X and Y).
Counter cnt.py; III° = bad at some d with 9 | d, outside sum 0 and not bad at any divisor prime to 3.
usage: iii2.py seed seconds mode(c2a|few)"""
import sys, time, random
import numpy as np
import cnt
from w16 import crt_list


def iii0(B, n):
    m = len(B)
    N = np.zeros(1 << m, bool); III = np.zeros(1 << m, bool)
    f0 = cnt.bad_at(B, 1)
    for d in cnt.divisors(n):
        v = cnt.v3(d)
        if v == 1:
            continue
        idx = cnt.bad_at(B, d)
        if v == 0:
            N[idx] = True
        else:
            III[idx] = True
    III[f0] = False
    return int((III & ~N).sum())


def gen(rnd, mode):
    K = 3 if mode == 'few' else rnd.choice((3, 4, 4))
    ps = rnd.choice(([5], [5], [5, 7], [5, 7], [5, 11], [7], [5, 7, 11]))
    xd = [[0] * K for _ in range(6)]; yd = [[1] + [0] * (K - 1) for _ in range(3)]; zd = [[2] + [0] * (K - 1) for _ in range(2)]
    if mode == 'c2a':
        for t in range(3):
            yd[t][1] = t
        lv = list(range(2, K))
        if K == 4:
            a = [0, 0, 0, 0, 1, 2]; b = [0, 0, 1, 2]
            if rnd.random() < 0.7:
                for t in range(6):
                    xd[t][2] = a[t]
                for t in range(4):
                    xd[t][3] = b[t]
            else:
                for l in lv:
                    pal = rnd.choice(([0, 0, 0, 0, 1, 2], [0, 0, 1, 1, 2, 2], [0, 0, 0, 1, 1, 2], [0] * 6))[:]
                    rnd.shuffle(pal)
                    for t in range(6):
                        xd[t][l] = pal[t]
        else:
            pal = rnd.choice(([0, 0, 0, 0, 1, 2], [0, 0, 1, 1, 2, 2], [0, 0, 0, 1, 1, 2], [0] * 6))[:]
            rnd.shuffle(pal)
            for t in range(6):
                xd[t][2] = pal[t]
        if rnd.random() < 0.2:      # j_X = v_Y = 2
            pal = rnd.choice(([0, 0, 0, 0, 1, 2], [0, 0, 1, 1, 2, 2]))[:]
            for t in range(6):
                xd[t][1] = pal[t]
    else:
        for l in (1, 2):
            pal = rnd.choice(([0, 0, 0, 0, 1, 2], [0, 0, 1, 1, 2, 2], [0, 0, 0, 1, 1, 2], [0] * 6, [0, 0, 0, 0, 0, 1]))[:]
            rnd.shuffle(pal)
            for t in range(6):
                xd[t][l] = pal[t]
        jl = rnd.choice((1, 2))
        ysh = rnd.choice(([0, 1, 2], [0, 1, 2], [0, 0, 1]))
        for t in range(3):
            yd[t][jl] = ysh[t]
            if jl == 1:
                yd[t][2] = rnd.choice((0, 0, rnd.randrange(3)))
    for t in range(2):
        for l in range(1, K):
            zd[t][l] = rnd.choice((0, 0, 0, rnd.randrange(3)))
    val = lambda row: sum(dg * 3 ** l for l, dg in enumerate(row))
    x3 = [val(r) for r in xd]; y3 = [val(r) for r in yd]; z3 = [val(r) for r in zd]
    mods = [3 ** K] + ps
    X = [[v] for v in x3]; Ya = [[v] for v in y3]; Yb = [[v] for v in y3]; Za = [[v] for v in z3]; Zb = [[v] for v in z3]
    for p in ps:
        m = rnd.random()
        if p == 5 and m < 0.65:
            a = rnd.sample(range(5), 5); v = a + [rnd.choice(a)]; rnd.shuffle(v)
        elif m < 0.85:
            v = [rnd.randrange(p)] * 6
        else:
            v = [rnd.randrange(p) for _ in range(6)]
        for t in range(6):
            X[t].append(v[t])
        m = rnd.random()
        if m < 0.35:
            c = rnd.randrange(p); ya = [c] * 3; yb = [c] * 3
        elif m < 0.8:
            al, be = rnd.sample(range(p), 2)
            pat = rnd.choice(((1, 1, 1), (1, 1, 1), (1, 1, -1), (1, -1, 1)))
            ya = [al if s > 0 else be for s in pat]; yb = [be if s > 0 else al for s in pat]
        else:
            ya = [rnd.randrange(p) for _ in range(3)]; yb = ya[:]
        for t in range(3):
            Ya[t].append(ya[t]); Yb[t].append(yb[t])
        m = rnd.random()
        if m < 0.3:
            c = rnd.randrange(p); za = [c, c]; zb = [c, c]
        elif m < 0.7:
            al, be = rnd.sample(range(p), 2); za = [al, al]; zb = [be, be]      # each pair of Z with two residues
        else:
            za = [rnd.randrange(p) for _ in range(2)]; zb = [rnd.randrange(p) for _ in range(2)]
        for t in range(2):
            Za[t].append(za[t]); Zb[t].append(zb[t])
    n = 1
    for q in mods:
        n *= q
    B = []
    for t in range(6):
        b = crt_list(X[t], mods); B += [b, b]
    for t in range(3):
        B += [crt_list(Ya[t], mods), crt_list(Yb[t], mods)]
    for t in range(2):
        B += [crt_list(Za[t], mods), crt_list(Zb[t], mods)]
    return B, n, K


if __name__ == '__main__':
    seed, secs, mode = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
    rnd = random.Random(seed)
    t0 = time.time()
    best = {}
    nn = 0
    while time.time() - t0 < secs:
        B, n, K = gen(rnd, mode)
        assert sorted([sum(1 for b in B if b % 3 == c) for c in range(3)], reverse=True) == [12, 6, 4]
        v = iii0(B, n)
        nn += 1
        bound = 18192 if K == 3 else (18288 if mode == 'c2a' else 18672)
        if v > bound:
            print('ABOVE THE BOUND', bound, ':', v, 'Z_%d' % n, B, flush=True)
        key = 'K=%d' % K
        if v > best.get(key, (-1,))[0]:
            best[key] = (v, n, B)
    print('multisets checked:', nn, 'in', round(time.time() - t0), 's, mode', mode)
    for k in sorted(best):
        print('   largest |III°| with', k, ':', best[k][0], 'on Z_%d' % best[k][1], best[k][2])
