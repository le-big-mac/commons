"""Tests of section 6b (the four shapes by the first live level of 3), exact counts over all signings:
 (cells) if the first live level 3^i1 of 3 has k3 cells, every d with 3 | d that has a new value has at least
         G3 + k3 - 1 cells, G3 = 1 + 2 (rank of 3 in d - 1);
 (E5)    first live level 5^i of 5: P(v new at 5^i, = r mod 2) <= 257/32768;
 (E9)    shape (1b) (k3 = 1, not silent): n_1, n_2 >= 2 even after division by 3^(i1-1); at the second live level 3^i2:
         P(v new at 3^i2, = r mod 2) <= 17/512;
 (P')    shape (1b): d = 3^i1 p^j | L, p >= 5: P(v_d new at d, = r mod 2) <= 2^-(k-1) max((5+4(k-1)) 4^-(p-1), [k>=2] 4^-(p-2)/2);
 (T)     K_same <= 1 + the sum of the shape: (0) 0.014670, (1a) 0.223050, (1b) 0.267957, (1c) 0.248952.
usage: test_shapes.py MODE SEED N"""
import sys, random, itertools
from fractions import Fraction as Fr
from dec import values, K, cells, prime_factors, divisors, NOV
import test_lemma as T
import test_planted as TP
ST = dict(n=0, cells=0, failcells=0, E5=0, E5pos=0, failE5=0, E9=0, E9pos=0, failE9=0, P=0, Ppos=0, failP=0, failT=0, failshape=0)
SHAPES = {'0': 0, '1a': 0, '1b': 0, '1c': 0}; MAXK = {}
BOUND = {'0': Fr(14670, 10**6), '1a': Fr(223050, 10**6), '1b': Fr(267957, 10**6), '1c': Fr(248952, 10**6)}
def live_levels(L, D, p):
    B = set(D) | {0}; out = []; i = 1
    while L % p**i == 0:
        occ = {}
        for b in B: occ.setdefault(b % p**(i - 1), set()).add(b % p**i)
        if any(len(s) == p for s in occ.values()): out.append(i)
        i += 1
    return out
def vp(d, p):
    i = 0
    while d % p == 0: d //= p; i += 1
    return i
def boundP(p, k):
    a = (5 + 4 * (k - 1)) * Fr(1, 4**(p - 1)); b = Fr(1, 2 * 4**(p - 2)) if k >= 2 else Fr(0)
    return Fr(1, 2**(k - 1)) * max(a, b)
def test(L, D):
    r = len(D); n2 = 2**r; val = values(L, D); ST['n'] += 1
    def newsame(d):
        v = val[d]; new = v != NOV
        for p in prime_factors(d): new &= val[d // p] != v
        return Fr(int(new.sum()), n2), Fr(int((new & ((v - r) % 2 == 0)).sum()), n2)
    lv3 = live_levels(L, D, 3)
    if not lv3: shape = '0'
    else:
        i1 = lv3[0]; d3 = 3**i1; k3 = cells(L, D, d3); v = val[d3]
        silent = not bool(((v != NOV) & ((v - r) % 2 == 0)).any())
        shape = '1c' if k3 >= 2 else ('1a' if silent else '1b')
        for d in divisors(L):
            if d % 3 == 0 and newsame(d)[0] > 0:
                i = vp(d, 3); ST['cells'] += 1
                if i not in lv3: ST['failcells'] += 1; print("FAIL level", L, D, d); continue
                G3 = 1 + 2 * lv3.index(i)
                if cells(L, D, d) < G3 + k3 - 1: ST['failcells'] += 1; print("FAIL cells", L, D, d)
        if shape == '1b':
            Dt = [b // 3**(i1 - 1) for b in D]
            if any(b % 3**(i1 - 1) for b in D): ST['failshape'] += 1; print("FAIL shape", L, D)
            n1 = sum(1 for b in Dt if b % 3 == 1); n2c = sum(1 for b in Dt if b % 3 == 2)
            if not (n1 >= 2 and n2c >= 2 and n1 % 2 == 0 and n2c % 2 == 0): ST['failshape'] += 1; print("FAIL shape parity", L, D)
            if len(lv3) >= 2:
                sh = newsame(3**lv3[1])[1]; ST['E9'] += 1
                if sh > 0: ST['E9pos'] += 1
                if sh > Fr(17, 512): ST['failE9'] += 1; print("FAIL E9", L, D, sh)
            for p in prime_factors(L):
                if p >= 5:
                    j = 1
                    while L % p**j == 0:
                        d = d3 * p**j; sh = newsame(d)[1]; k = cells(L, D, d); ST['P'] += 1
                        if sh > 0: ST['Ppos'] += 1
                        if sh > boundP(p, k): ST['failP'] += 1; print("FAIL P'", L, D, d, sh)
                        j += 1
    lv5 = live_levels(L, D, 5) if L % 5 == 0 else []
    if lv5:
        sh = newsame(5**lv5[0])[1]; ST['E5'] += 1
        if sh > 0: ST['E5pos'] += 1
        if sh > Fr(257, 32768): ST['failE5'] += 1; print("FAIL E5", L, D, sh)
    ks = K(L, D)[0]; SHAPES[shape] += 1
    if ks - 1 > BOUND[shape]: ST['failT'] += 1; print("FAIL T", L, D, shape, ks)
    if ks > MAXK.get(shape, (Fr(0), None))[0]: MAXK[shape] = (ks, (L, tuple(D)))
if __name__ == '__main__':
    mode = sys.argv[1]; seed = int(sys.argv[2]); N = int(sys.argv[3]); rng = random.Random(seed)
    if mode == 'exh':
        for L, R in [(9, 8), (15, 5), (27, 4), (45, 3), (25, 5), (75, 3)]:
            for r in range(1, R + 1):
                for D in itertools.combinations_with_replacement(range(1, L), r): test(L, list(D))
            print(f"exhaustive Z_{L}, nonzero residues, r <= {R}: {ST['n']} decorations so far", flush=True)
    else:
        for L, R in [(9, 12), (27, 12), (81, 12), (45, 12), (135, 12), (225, 12), (75, 12), (15, 13), (105, 12), (315, 11), (63, 11), (25, 12), (125, 12), (405, 11)]:
            seen = set()
            for it in range(N):
                D = T.shaped(L, rng, R) if it % 2 else TP.planted(L, rng, R)
                if not D or tuple(D) in seen: continue
                seen.add(tuple(D)); test(L, D)
            print(f"Z_{L}: {len(seen)} decorations (shaped and planted)", flush=True)
    print("counts:", ST); print("decorations by shape:", SHAPES)
    for s in sorted(MAXK): print(f"largest K_same in shape ({s}): {MAXK[s][0]} = {float(MAXK[s][0]):.6f} at {MAXK[s][1]}; bound {float(1 + BOUND[s]):.6f}")
