"""Tests on decorations, by exact counts over all signings (dec.py):
 (C)  composite lemma: for every d > 1, d | L:  P(v_d exists and differs from v_(d/p) for every prime p | d)
      <= 2^-(k-1) * prod_(p | d) 2^-(p-2), k = number of classes of D u {0} modulo d/rad(d);
      and the stronger form used in the proof: if that share is positive, P(v_d exists) is at most the same bound;
 (E)  prime powers d = p^i: the share with v_d = r (mod 2) as well is <= 2^-(k-1) * 4^-(p-2); <= 17/128 if p = 3, k = 1;
 (P)  Lemma P: n_1, n_2 even, p >= 5, 3p | L: P(v_3p exists, = r mod 2, differs from v_3) <= 5 * 4^-(p-1);
 (Z)  the parity criterion at the first live level 3^i of 3: n' != n'' (mod 2), or n' = n'' != F_o (mod 2), implies that
      no signing has v_(3^i) existing with the parity of r;
 (T)  K_same against the three bounds: 1.363642 always; 1.241409 if 3 has at most one live level; 1.230830 if the
      first live level of 3 has no signing with v existing of the parity of r.
usage: test_lemma.py MODE SEED"""
import sys, random, itertools
from fractions import Fraction as Fr
import numpy as np
from dec import values, K, cells, weight, prime_factors, divisors, rad, NOV
ST = dict(n=0, pairs=0, pos=0, eqC=0, failC=0, pp=0, pp_pos=0, eqE=0, failE=0, P=0, P_pos=0, failP=0, Z=0, failZ=0, failT=0,
          comp_pos=0, comp=0, eq17=0)
MAXK = {'all': (Fr(0), None), 'one level of 3': (Fr(0), None), 'first level of 3 silent': (Fr(0), None), 'two levels, first not silent': (Fr(0), None)}
BYTYPE = {}
def live_levels3(L, D):
    B = set(D) | {0}; out = []; i = 1
    while L % 3**i == 0:
        occ = {}
        for b in B: occ.setdefault(b % 3**(i - 1), set()).add(b % 3**i)
        if any(len(s) == 3 for s in occ.values()): out.append(i)
        i += 1
    return out
def test(L, D):
    r = len(D); n2 = 2**r; val = values(L, D); ST['n'] += 1
    for d in divisors(L):
        if d == 1: continue
        pf = prime_factors(d); v = val[d]; ex = v != NOV; new = ex.copy()
        for p in pf: new &= val[d // p] != v
        par = (v - r) % 2 == 0
        k = cells(L, D, d); w = Fr(1, 2**((k - 1) + sum(p - 2 for p in pf)))
        ns = Fr(int(new.sum()), n2); pe = Fr(int(ex.sum()), n2); nss = Fr(int((new & par).sum()), n2)
        ST['pairs'] += 1
        if len(pf) > 1: ST['comp'] += 1
        if ns > 0:
            ST['pos'] += 1
            if len(pf) > 1: ST['comp_pos'] += 1
            if pe > w: ST['failC'] += 1; print("FAIL C", L, D, d, k, ns, pe, w)
            if pe == w: ST['eqC'] += 1
        if len(pf) == 1:
            p = pf[0]; ST['pp'] += 1; wE = Fr(1, 2**((k - 1) + 2 * (p - 2)))
            if p == 3 and k == 1: wE = Fr(17, 128)
            if nss > 0: ST['pp_pos'] += 1
            if nss > wE: ST['failE'] += 1; print("FAIL E", L, D, d, k, nss, wE)
            if nss == wE:
                ST['eqE'] += 1
                if p == 3 and k == 1: ST['eq17'] += 1
    n1 = sum(1 for b in D if b % 3 == 1); n2c = sum(1 for b in D if b % 3 == 2)
    if L % 3 == 0 and n1 % 2 == 0 and n2c % 2 == 0:
        for p in prime_factors(L):
            if p >= 5:
                v = val[3 * p]; ev = (v != NOV) & ((v - r) % 2 == 0) & (val[3] != v)
                sh = Fr(int(ev.sum()), n2); ST['P'] += 1
                if sh > 0: ST['P_pos'] += 1
                if sh > 5 * Fr(1, 4**(p - 1)): ST['failP'] += 1; print("FAIL P", L, D, p, sh)
    lv = live_levels3(L, D); silent = True
    if lv:
        i = lv[0]; d3 = 3**i; v = val[d3]
        silent = not bool(((v != NOV) & ((v - r) % 2 == 0)).any())
        zc = [b for b in D if b % 3**(i - 1) == 0]
        na = sum(1 for b in zc if (b // 3**(i - 1)) % 3 == 1); nb = sum(1 for b in zc if (b // 3**(i - 1)) % 3 == 2)
        sizes = {}
        for b in D:
            c = b % 3**(i - 1)
            if c: sizes[c] = sizes.get(c, 0) + 1
        Fo = sum(1 for s in sizes.values() if s % 2)
        pred = (na - nb) % 2 == 1 or (na - Fo) % 2 == 1
        ST['Z'] += 1
        if pred and not silent: ST['failZ'] += 1; print("FAIL Z", L, D, i, na, nb, Fo)
    ks, ko, per = K(L, D)
    key = 'first level of 3 silent' if silent else ('one level of 3' if len(lv) <= 1 else 'two levels, first not silent')
    bound = {'first level of 3 silent': Fr(1230830, 10**6), 'one level of 3': Fr(1241409, 10**6), 'two levels, first not silent': Fr(1363642, 10**6)}[key]
    if silent and len(lv) <= 1: bound = Fr(1230830, 10**6)
    if ks > bound: ST['failT'] += 1; print("FAIL T", L, D, ks, key)
    for kk in ('all', key):
        if ks > MAXK[kk][0]: MAXK[kk] = (ks, (L, tuple(D)))
    t = 'EE' if n1 % 2 == 0 and n2c % 2 == 0 else ('OO' if n1 % 2 and n2c % 2 else 'mixed')
    if L % 3 == 0:
        cur = BYTYPE.setdefault((L, t), {})
        for d, (s, o) in per.items():
            if d > 1 and s > cur.get(d, (Fr(-1), None))[0]: cur[d] = (s, tuple(D))
def shaped(L, rng, rmax):
    pf = prime_factors(L); D = []
    kind = rng.randrange(8)
    if kind == 0:                                   # products: structures of single primes on multiples of L/p^a
        for p in pf:
            if rng.random() < 0.8:
                a = 1
                while L % p**(a + 1) == 0 and rng.random() < 0.5: a += 1
                step = L // p**a * p**rng.randrange(a)
                mult = rng.choice([1, 1, 2])
                for t in range(1, p):
                    if p == 3 or rng.random() < 0.95: D += [step * t % L] * mult
    elif kind == 1:                                 # overlay: pairs or fours at random units
        for _ in range(rng.randint(2, 5)):
            D += [rng.randrange(1, L)] * rng.choice([2, 2, 4, 1])
    elif kind == 2:                                 # chain of 3 (if 3 | L), pairs or singles, with something else
        a = 0
        while L % 3**(a + 1) == 0: a += 1
        for lev in range(a):
            if rng.random() < 0.85:
                m = rng.choice([1, 2, 2, 2, 3, 4]); s = L // 3**(a - lev) if rng.random() < 0.7 else 3**lev
                D += [s % L] * m + [2 * s % L] * rng.choice([m, m, m, 1, 2])
        for _ in range(rng.randint(0, 3)): D.append(rng.randrange(1, L))
    elif kind == 3:                                 # one element in each nonzero class modulo p, residues not 0 mod the rest
        for p in pf:
            if rng.random() < 0.8:
                for t in range(1, p):
                    x = rng.randrange(L)
                    x = (x - x % p + t) % L if True else x
                    D.append((L // p * t) % L if rng.random() < 0.6 else x)
    elif kind == 4:                                 # random residues, biased to multiples of divisors
        for _ in range(rng.randint(3, rmax)):
            d = rng.choice(divisors(L)[:-1]); D.append(d * rng.randrange(1, L // d) % L)
    elif kind == 5:                                 # cosets of subgroups (full cells), with extras
        for _ in range(rng.randint(1, 3)):
            p = rng.choice(pf); y0 = rng.randrange(L); D += [(y0 + L // p * t) % L for t in range(p)]
        for _ in range(rng.randint(0, 3)): D.append(rng.randrange(1, L))
    elif kind == 6:                                 # the record shapes of the brief, perturbed
        base = {15: [3,5,6,9,10,12], 105: [15,30,45,60,75,90,21,42,63,84,35,70], 9: [1,1,2,2,3,3,6,6], 27: [1,2,3,6,9,18],
                45: [5,10,15,30,9,18,27,36], 135: [5,10,15,30,45,90,27,54,81,108], 21: [7,14,3,6,9,12,15,18], 63: [1,2,3,6,9,18,21,42],
                75: [25,50,15,30,45,60], 225: [25,50,75,150,45,90,135,180], 315: [35,70,105,210,63,126,189,252], 35: [7,14,21,28,5,10,15,20,25,30],
                81: [1,1,2,2,3,3,6,6,9,9,18,18], 165: [55,110,33,66,99,132], 33: [11,22]}.get(L, [1, 2])
        D = list(base)
        for _ in range(rng.randint(0, 3)):
            c = rng.randrange(3)
            if c == 0 and D: D.pop(rng.randrange(len(D)))
            elif c == 1: D.append(rng.randrange(1, L))
            elif D: D[rng.randrange(len(D))] = rng.randrange(1, L)
    else:                                           # uniform random, zeros allowed
        D = [rng.randrange(L) for _ in range(rng.randint(2, rmax))]
    D = [b % L for b in D]
    while len(D) > rmax: D.pop(rng.randrange(len(D)))
    return sorted(D)
if __name__ == '__main__':
    mode = sys.argv[1]; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    rng = random.Random(seed)
    if mode == 'exh':
        plan = [(3, 10), (9, 7), (15, 6), (21, 4), (27, 4), (35, 4), (45, 3)]
        for L, R in plan:
            for r in range(1, R + 1):
                for D in itertools.combinations_with_replacement(range(1, L), r): test(L, list(D))
            print(f"exhaustive Z_{L}, nonzero residues, r <= {R}: done, {ST['n']} decorations so far", flush=True)
    else:
        plan = [(9, 12, 600), (15, 12, 1500), (21, 11, 800), (27, 12, 800), (35, 11, 500), (45, 12, 1500), (63, 11, 700), (75, 11, 600), (81, 12, 500),
                (105, 12, 1200), (135, 12, 900), (225, 11, 500), (315, 11, 500), (165, 10, 200), (33, 10, 200)]
        for L, R, N in plan:
            seen = set()
            for _ in range(N):
                D = shaped(L, rng, R)
                if len(D) < 1 or tuple(D) in seen: continue
                seen.add(tuple(D)); test(L, D)
            print(f"shaped/random Z_{L}, up to {R} elements: {len(seen)} distinct decorations", flush=True)
    print("counts:", ST)
    for kk, (v, where) in MAXK.items(): print(f"largest K_same, {kk}: {v} = {float(v):.6f} at {where}")
    for (L, t) in sorted(BYTYPE):
        print(f"  Z_{L} type {t}: largest same-parity contribution by divisor: " + ", ".join(f"d={d}: {s}" for d, (s, _) in sorted(BYTYPE[(L, t)].items()) if s > 0))
