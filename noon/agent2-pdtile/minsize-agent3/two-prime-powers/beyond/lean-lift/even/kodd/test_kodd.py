"""Tests of result.md by exact counts over all signings.  usage: test_kodd.py MODE SEED SECONDS
MODE: exh | exh2 | rand | shaped | U | Y   (exh, exh2: all multisets of the sizes listed in the program)
For every decoration (L, D) the checks are (names as in result.md):
 [TH]  K_other(D) <= the bound of its shape <= X
 [DIV] K is unchanged by the division by 3 (when all elements are = 0 mod 3)
 [P3]  K_other(D mod 3^a) <= b3(shape)                      (third text, by type of the first layer)
 [Q]   K_other(D mod p^b) <= 2^-(p-2) for p >= 5            (Lemma Q)
 [C]   P(v_d new at d) <= 2^-(k(d)-1) prod 2^-(p-2), d > 1  (first text's Lemma C, as used)
 [ACC] K_other(D) <= sum_p K_other(D mod p^b) + sum over d with two primes or more of P(v_d new at d, v_d != r mod 2)
 [Y]   P(v_d new at d, v_d != r mod 2) <= 2^-(max(k(d),2)-1) 2^-(p-2) 2^-(q-2) for d with exactly two primes (Corollary Y)
 [E3]  if a class 1 or 2 mod 3 is empty: no new value at d with 3 || d;  if a class 1 or 2 mod 3 holds one element: no value at d with 9 | d
 [S11] shape (S11): no value at d with 9 | d; the set identity of Lemma T signing by signing;
       K_other(D) <= K_other(D°) + K_same(D*)/2; Lemma X (types agree at e | L''; A_e B_e = 0); the part of each
       prime p >= 5 is <= 2^-(p-2) + h_p; each composite term <= Lemma C's bound; and the accounting of section 5
MODE U: Lemma U: P(T flat at some level and sigma(T) != 0) <= 1/(2^(p-1) - 1) for multisets T on Z_(p^a)."""
import sys, time, random, json, itertools, math, os
from fractions import Fraction as Fr
import numpy as np
from kodd_lib import *
HERE = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(os.path.join(HERE, 'bounds.json')))
A5, C_all, C0, corr, X, H = Fr(B['A5']), Fr(B['C_all']), Fr(B['C0']), Fr(B['corrM0']), Fr(B['X']), Fr(B['H'])
corrS, S0 = Fr(B['corrS']), Fr(B['S0'])
KS0 = Fr(1014671, 10**6)
def reduce3(L, D):
    while L % 3 == 0 and all(b % 3 == 0 for b in D):
        L //= 3; D = [b // 3 for b in D]
    return L, D
def shape(L2, D2):
    if L2 % 3: return 'N', A5 + C0, None
    n1 = sum(1 for b in D2 if b % 3 == 1); n2 = sum(1 for b in D2 if b % 3 == 2); lo = min(n1, n2)
    if n1 == 1 and n2 == 1: return 'S11', Fr(1, 2) + A5 + H + C0 - corrS, Fr(1, 2)
    if n1 % 2 and n2 % 2:
        if lo == 1: return 'S1n', Fr(3, 8) + A5 + C0 + S0 / 2, Fr(3, 8)
        return 'OO', Fr(53, 144) + A5 + C_all, Fr(53, 144)
    if (n1 + n2) % 2:
        even = n2 if n1 % 2 else n1
        if even == 0: return 'M0', Fr(7, 18) + A5 + C_all - corr, Fr(7, 18)
        return 'M2', Fr(7, 36) + A5 + C_all, Fr(7, 36)
    if lo == 0: return 'E0', Fr(1, 4) + A5 + C_all, Fr(1, 4)
    return 'EE', Fr(1, 8) + A5 + C_all, Fr(1, 8)
stat = {}
def bump(k, n=1): stat[k] = stat.get(k, 0) + n
best = {}; fails = []
def fail(tag, L, D, extra=''):
    fails.append((tag, L, list(D), extra)); print("FAIL", tag, L, D, extra, flush=True)
def mean(mask): return Fr(int(mask.sum()), len(mask))
def check(L, D):
    D = [b % L for b in D]; r = len(D)
    vals = values(L, D); ks, ko = K_pair(L, D, vals)
    L2, D2 = reduce3(L, D)
    if L2 != L:
        vals2 = values(L2, D2)
        if K_pair(L2, D2, vals2) != (ks, ko): fail('DIV', L, D)
        bump('DIV checked')
    else: vals2 = vals
    name, bound, b3 = shape(L2, D2)
    bump('decorations'); bump('shape ' + name)
    if not (ko <= bound <= X): fail('TH', L, D, f"{ko} {name}")
    if ko > best.get(name, (Fr(-1),))[0]: best[name] = (ko, L, D)
    par_o = (r + 1) % 2
    # prime parts
    acc = Fr(0)
    for p in prime_factors(L2):
        q = p
        while L2 % (q * p) == 0: q *= p
        kp = K_pair(q, [x % q for x in D2])[1]; acc += kp
        if p == 3:
            bump('P3 checked')
            if kp > b3: fail('P3', L, D, f"{kp} {name}")
            if kp == b3: bump('P3 equality')
        else:
            bump('Q checked (in a decoration)')
            if kp > Fr(1, 2**(p - 2)): fail('Q', L, D, f"{p} {kp}")
            if kp == Fr(1, 2**(p - 2)): bump('Q equality')
    n1 = sum(1 for b in D2 if b % 3 == 1); n2 = sum(1 for b in D2 if b % 3 == 2)
    for d in divisors(L2):
        if d == 1: continue
        nw = new_at(vals2, d); pn = mean(nw)
        pf = prime_factors(d); k = cells(L2, D2, d)
        cb = Fr(1, 2**(k - 1))
        for p in pf: cb /= 2**(p - 2)
        bump('C checked (pairs of a decoration and a divisor)')
        if pn > 0: bump('C with a new value')
        if pn > cb: fail('C', L, D, f"d={d} {pn} > {cb}")
        if pn == cb: bump('C equality')
        if len(pf) >= 2:
            ex, v = vals2[d]
            ao = mean(nw & ((v - par_o) % 2 == 0)); acc += ao
            if len(pf) == 2:
                bump('Y checked (a decoration and a divisor with exactly two primes)')
                yb = Fr(1, 2**(max(k, 2) - 1)) / 2**(pf[0] - 2) / 2**(pf[1] - 2)
                if ao > 0: bump('Y with a new value of the other parity')
                if ao > yb: fail('Y', L, D, f"d={d} {ao} > {yb}")
                if ao == yb: bump('Y equality')
        if L2 % 3 == 0 and (n1 == 1 or n2 == 1) and d % 9 == 0:
            bump('single class: d with 9 | d checked')
            if vals2[d][0].any(): fail('S-9', L, D, f"d={d}")
        if L2 % 3 == 0 and (n1 == 0 or n2 == 0) and d % 3 == 0 and d % 9 != 0:
            bump('E3 checked')
            if pn != 0: fail('E3', L, D, f"d={d}")
    bump('ACC checked')
    if ko > acc: fail('ACC', L, D, f"{ko} > {acc}")
    if name == 'S11':
        bump('S11 checked')
        for d in divisors(L2):
            if d % 9 == 0 and vals2[d][0].any(): fail('S11-9', L, D, f"d={d}")
        a3 = 1
        while L2 % (a3 * 3) == 0: a3 *= 3
        Lp = L2 // a3
        i1 = [i for i, b in enumerate(D2) if b % 3 == 1][0]; i2 = [i for i, b in enumerate(D2) if b % 3 == 2][0]
        Lpp = math.gcd(Lp, D2[i1] - D2[i2])
        E = signs(r)
        Do = [x % Lp for x in D2]; vo = values(Lp, Do, E)
        idx0 = [i for i in range(r) if i not in (i1, i2)]
        Ds = [D2[i] % Lpp for i in idx0] + [D2[i1] % Lpp]
        Es = np.concatenate([E[:, idx0], -E[:, [i1]]], axis=1)
        vs = values(Lpp, Ds, Es)
        same12 = E[:, i1] == E[:, i2]
        cols = [vo[d] for d in sorted(vo)] + [(vs[d][0] & same12, vs[d][1]) for d in sorted(vs)]
        lhs = count_distinct([vals2[d] for d in sorted(vals2)], par_o)
        rhs = count_distinct(cols, par_o)
        if not np.array_equal(lhs, rhs): fail('S11-identity', L, D)
        ko_o = K_pair(Lp, Do)[1]; ks_s = K_pair(Lpp, Ds)[0]
        if ko > ko_o + ks_s / 2: fail('S11-ineq', L, D)
        if ko == ko_o + ks_s / 2: bump('S11 inequality with equality')
        # Lemma X and the joint bound: for e | L'' the types agree; A_e B_e = 0; the part of each prime; the accounting
        par_s = (r - 1) % 2; tot = Fr(1, 2); A = {}; Bq = {}
        for e in divisors(Lp):
            if e == 1: continue
            exo, vvo = vo[e]
            A[e] = mean(new_at(vo, e) & ((vvo - par_o) % 2 == 0))
            if Lpp % e == 0:
                exs, vvs = vs[e]
                Bq[e] = mean(new_at(vs, e) & ((vvs - par_s) % 2 == 0))
                if exo.any() and exs.any():
                    bump('X checked (both decorations have a value at e)')
                    if (int(vvo[exo][0]) - r) % 2 != (int(vvs[exs][0]) - (r - 1)) % 2: fail('X', L, D, f"e={e}")
                    if D2[i1] % e != 0: fail('X-b1', L, D, f"e={e}")
                if A[e] > 0 and Bq[e] > 0: fail('X-AB', L, D, f"e={e}")
            else: Bq[e] = Fr(0)
        for p in prime_factors(Lp):
            q = p
            while Lp % (q * p) == 0: q *= p
            Op = K_pair(q, [x % q for x in Do])[1]
            part = Op + sum(Bq[e] for e in Bq if prime_factors(e) == [p]) / 2
            hp = Fr(1, 2) / 4**(p - 2) / (2**(p - 1) - 1)
            bump('PP checked (a prime part in shape S11)')
            if part > Fr(1, 2**(p - 2)) + hp: fail('PP', L, D, f"p={p} {part}")
            if part > Fr(1, 2**(p - 2)): bump('PP above 2^-(p-2)')
            tot += part
        for e in A:
            if len(prime_factors(e)) >= 2:
                t = A[e] + Bq[e] / 2; tot += t
                k = cells(Lp, Do, e); cb = Fr(1, 2**(k - 1))
                for p in prime_factors(e): cb /= 2**(p - 2)
                if t > cb: fail('S11-comp', L, D, f"e={e}")
                if len(prime_factors(e)) == 2 and t > cb / 2**(max(k, 2) - k): fail('S11-comp-Y', L, D, f"e={e}")
        if ko > tot: fail('S11-ACC', L, D, f"{ko} > {tot}")
def rmax(L): return max(3, min(13, int(math.log2(1.2e6 / L))))
def gen_rand(rng, moduli):
    L = rng.choice(moduli); r = rng.randint(2, rmax(L)); kind = rng.random()
    if kind < 0.35: D = [rng.randrange(L) for _ in range(r)]
    elif kind < 0.6: D = [rng.randrange(1, L) for _ in range(r)]
    else:
        pool = [rng.randrange(L) for _ in range(rng.randint(1, max(1, r // 2)))]
        D = [rng.choice(pool) for _ in range(r)]
    return L, D
def singles(L, p, mult=1, shift=0): return [(shift + (L // p) * t) % L for t in range(1, p) for _ in range(mult)]
def gen_shaped(rng, moduli):
    L = rng.choice(moduli); ps = prime_factors(L); rm = rmax(L); kind = rng.randrange(6); D = []
    if kind == 0:      # singles at some primes, a few extras
        for p in ps:
            if rng.random() < 0.7: D += singles(L, p)
        D += [rng.randrange(L) for _ in range(rng.randint(0, 2))]
    elif kind == 1:    # S11: one element = 1, one = 2 mod 3, the rest multiples of 3 (random or singles of other primes)
        if L % 3: return gen_rand(rng, moduli)
        b1 = rng.choice([x for x in range(L) if x % 3 == 1]); b2 = rng.choice([x for x in range(L) if x % 3 == 2])
        if rng.random() < 0.6:   # b1 = b2 modulo the part prime to 3
            a3 = 1
            while L % (a3 * 3) == 0: a3 *= 3
            Lp = L // a3
            b2 = rng.choice([x for x in range(L) if x % Lp == b1 % Lp and x % 3 == 2])
        D = [b1, b2]
        for p in ps:
            if p != 3 and rng.random() < 0.6: D += [x for x in singles(L, p, rng.choice([1, 1, 2])) if x % 3 == 0]
        D += [3 * rng.randrange(L // 3) for _ in range(rng.randint(0, 4))]
    elif kind == 2:    # chains of pairs for one or two primes
        for p in ps:
            if rng.random() < 0.6:
                q = p
                while L % q == 0:
                    D += [((L // q) * t) % L for t in range(1, p) for _ in range(2)]; q *= p
    elif kind == 3:    # product of small random decorations on the prime powers
        for p in ps:
            q = p
            while L % (q * p) == 0: q *= p
            D += [((L // q) * rng.randrange(q)) % L for _ in range(rng.randint(0, 4))]
    elif kind == 4:    # first layer of 3 with given sizes on few residues, the rest multiples of 3
        if L % 3: return gen_rand(rng, moduli)
        n1, n2 = rng.choice([(1, 1), (1, 3), (3, 3), (3, 0), (5, 0), (2, 1), (2, 3), (2, 2), (4, 0), (1, 5), (3, 5)])
        for cls, n in ((1, n1), (2, n2)):
            pool = [rng.choice([x for x in range(L) if x % 3 == cls]) for _ in range(rng.randint(1, 3))]
            D += [rng.choice(pool) for _ in range(n)]
        D += [3 * rng.randrange(L // 3) for _ in range(rng.randint(0, 4))]
    else:              # odd classes for a prime p >= 5 (top classes of 1, 3 or 5 elements), plus extras
        p = rng.choice(ps)
        for t in range(1, p):
            pool = [x for x in range(L) if x % p == t]
            c = rng.choice(pool); D += [c] * rng.choice([1, 1, 1, 3]) if rng.random() < 0.8 else [rng.choice(pool) for _ in range(rng.choice([1, 3]))]
        D += [p * rng.randrange(L // p) for _ in range(rng.randint(0, 3))]
    D = D[:rm]
    if len(D) < 1: return gen_rand(rng, moduli)
    return L, D
def run_Y(rng, t_end):
    """Lemma Y on Z_(pq): P(v_pq exists, != v_p, != v_q, v_pq != r mod 2) <= 2^-(p+q-3); random occupancy of the p x q grid"""
    worst = {}
    def one(p, q, D):
        L = p * q; r = len(D); vals = values(L, D); ex, v = vals[L]
        ev = ex & ~(vals[p][0] & (vals[p][1] == v)) & ~(vals[q][0] & (vals[q][1] == v)) & ((v - r) % 2 != 0)
        pr = mean(ev); bump('Y checked (decorations on Z_pq)')
        if pr > 0: bump('Y positive')
        if pr > Fr(1, 2**(p + q - 3)): fail('Y', L, D, str(pr))
        if pr == Fr(1, 2**(p + q - 3)): bump('Y equality')
        if pr > worst.get(L, (Fr(-1),))[0]: worst[L] = (pr, sorted(D))
    while time.time() < t_end:
        p, q = rng.choice([(3, 5), (3, 5), (3, 7), (5, 7), (3, 11), (5, 3), (7, 3)])
        L = p * q; kind = rng.randrange(4); D = []
        crt = lambda s, t: next(x for x in range(L) if x % p == s and x % q == t)
        if kind == 0:      # random places, sizes 1 to 3
            for s in range(p):
                for t in range(q):
                    if rng.random() < rng.choice([0.2, 0.4, 0.6]): D += [crt(s, t)] * rng.choice([1, 1, 2, 3])
        elif kind == 1:    # a row and a column (the 'axes'), through a random point, sizes 1 or 2, a few places removed or added
            s0, t0 = rng.randrange(p), rng.randrange(q); a, b = rng.choice([(1, 2), (2, 1), (1, 1), (2, 2), (1, 4), (3, 2)])
            D = [crt(s0, t) for t in range(q) if t != t0 for _ in range(a)] + [crt(s, t0) for s in range(p) if s != s0 for _ in range(b)]
            if rng.random() < 0.5: D += [crt(s0, t0)] * rng.choice([1, 2])
            if rng.random() < 0.3: D += [rng.randrange(L)]
        elif kind == 2:    # two blocks: rows R x columns C and the complement rows x complement columns, sizes 1 or 2
            R = [s for s in range(p) if rng.random() < 0.5]; C = [t for t in range(q) if rng.random() < 0.5]
            a, b = rng.choice([(1, 1), (1, 2), (2, 1), (2, 2)])
            D = [crt(s, t) for s in R for t in C for _ in range(a)] + [crt(s, t) for s in range(p) if s not in R for t in range(q) if t not in C for _ in range(b)]
            if rng.random() < 0.3 and D: D.pop(rng.randrange(len(D)))
        else:              # few residues with repetition
            pool = [rng.randrange(L) for _ in range(rng.randint(2, 7))]; D = [rng.choice(pool) for _ in range(rng.randint(3, 12))]
        if 1 <= len(D) <= 14: one(p, q, D)
    for L in sorted(worst): print(f"Z_{L}: largest share {worst[L][0]} at {worst[L][1]}")
def run_U(rng, t_end):
    cases = [(3, 9, 8), (3, 27, 5), (5, 5, 9), (5, 25, 4), (7, 7, 8)]
    worst = {}
    def one(p, q, T):
        vals = values(q, T); sig = vals[1][1] != 0
        fl = np.zeros(len(sig), bool)
        for d in divisors(q):
            if d > 1: fl |= vals[d][0] & (vals[d][1] == 0)
        pr = mean(fl & sig); bump('U checked')
        if pr > Fr(1, 2**(p - 1) - 1): fail('U', q, T, str(pr))
        if pr > worst.get(p, (Fr(-1),))[0]: worst[p] = (pr, q, list(T))
    for p, q, rm in cases:
        for r in range(1, rm + 1):
            for T in itertools.combinations_with_replacement(range(q), r):
                if 0 not in T: continue      # translation does not change flatness
                one(p, q, T)
                if time.time() > t_end: break
    while time.time() < t_end:
        p, q = rng.choice([(3, 27), (3, 81), (5, 25), (5, 125), (7, 49), (3, 243)])
        r = rng.randint(3, 13)
        pool = [rng.randrange(q) for _ in range(rng.randint(2, r))]
        one(p, q, [rng.choice(pool) for _ in range(r)])
    for p in sorted(worst): print(f"p = {p}: largest P(flat at some level, sigma != 0) = {worst[p][0]} at Z_{worst[p][1]} {worst[p][2]}; bound 1/{2**(p-1)-1}")
if __name__ == '__main__':
    mode, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    rng = random.Random(seed); t_end = time.time() + secs
    if mode == 'U': run_U(rng, t_end)
    elif mode == 'Y': run_Y(rng, t_end)
    elif mode in ('exh', 'exh2'):
        LIST = [(3, 10), (5, 9), (7, 7), (9, 7), (15, 5), (25, 4), (21, 4), (27, 4), (35, 3), (45, 3), (75, 3), (105, 2)] if mode == 'exh' else [(15, 6), (9, 8), (45, 4), (21, 5), (25, 5), (63, 3), (135, 3)]
        for L, rm in LIST:
            for r in range(1 if mode == 'exh' else rm, rm + 1):
                nd = 0; stopped = False
                for D in itertools.combinations_with_replacement(range(L), r):
                    check(L, list(D)); nd += 1
                    if nd % 500 == 0 and time.time() > t_end: stopped = True; break
                if stopped: print(f"Z_{L}, r = {r}: STOPPED by the clock after the first {nd} multisets (in the order of itertools)", flush=True); break
            if stopped: break
            print(f"Z_{L}: all multisets of {1 if mode == 'exh' else rm} to {r} elements done", flush=True)
            if time.time() > t_end: break
    else:
        moduli = [15, 15, 45, 45, 105, 135, 75, 21, 63, 315, 225, 35, 165, 405, 1155, 175, 25, 9, 27, 495]
        while time.time() < t_end:
            L, D = (gen_rand if mode == 'rand' else gen_shaped)(rng, moduli)
            check(L, D)
    print(f"mode {mode}, seed {seed}, {secs:.0f} s")
    for k in sorted(stat): print(f"  {k}: {stat[k]}")
    for k in sorted(best): print(f"  largest K_other in shape {k}: {best[k][0]} = {float(best[k][0]):.6f} at Z_{best[k][1]} {sorted(best[k][2])}")
    print("FAILURES:", len(fails))
