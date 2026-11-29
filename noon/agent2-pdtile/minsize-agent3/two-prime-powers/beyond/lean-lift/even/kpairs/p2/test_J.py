"""Test of Lemma J (this text) by exact counts over all signings.
For a decoration D on Z_L, primes p != q of L, levels a, b (p^a q^b | L), d = p^a q^b:
 property NS(p, a) read off D:  blocks = classes of B = D + {0} modulo p^(a-1); every block other than the zero block
   has its p subclasses modulo p^a of one parity; the p - 1 nonzero subclasses of the zero block have counts = F_o mod 2
   (F_o = number of blocks other than the zero block with an odd number of elements).
 (i)  if NS fails: no signing has v_{p^a} existing with the parity of r.
 (ii) if NS holds: cells of d = classes of B modulo d_0 = p^(a-1) q^(b-1); a cell is 'constant' if its p rows (subclasses
   modulo p^a) have counts of one parity (zero cell: r added to the row of 0).  Then
     some block with exactly one nonconstant cell  ->  P(v_d exists, = r mod 2) = 0;
     all cells constant  ->  P(N_d) <= W_alpha(k);     otherwise  ->  P(N_d) <= W_beta(k)."""
import sys, random
from fractions import Fraction as Fr
from eng import *
def W_alpha(p, q, k):
    e = Fr(1, 2**(p - 2))
    return (p - 1) * e * Fr(1, 4**(q - 2)) * Fr(1, 2**(k - 1)) * (1 + (e if k >= 2 else 0) + (k - 1) * (1 + e) / 2)
def W_beta(p, q, k):
    return Fr(1, 2**(k - 1)) * Fr(1, 2**(2 * (q - 2))) * Fr(1, 2**(p - 2)) if k >= 2 else Fr(0)
def lemmaC(p, q, k): return Fr(1, 2**(k - 1)) * Fr(1, 2**(p - 2)) * Fr(1, 2**(q - 2))
def NS(D, L, p, a):
    m0, m1 = p**(a - 1), p**a
    blocks = {}
    for b in D: blocks.setdefault(b % m0, {}).setdefault(b % m1, 0); blocks[b % m0][b % m1] += 1
    Fo = sum(1 for c, sub in blocks.items() if c != 0 and sum(sub.values()) % 2)
    for c, sub in blocks.items():
        if c != 0:
            par = {sub.get((c + m0 * t) % m1, 0) % 2 for t in range(p)}
            if len(par) > 1: return False
    z = blocks.get(0, {})
    return all(z.get((m0 * t) % m1, 0) % 2 == Fo % 2 for t in range(1, p))
def cells_class(D, L, p, a, q, b):
    """returns k, kind in {'one', 'allconst', 'two+'}"""
    r = len(D); m0, m1 = p**(a - 1), p**a; d0 = p**(a - 1) * q**(b - 1)
    cells = {0: {}}
    for x in D: cells.setdefault(x % d0, {}); cells[x % d0][x % m1] = cells[x % d0].get(x % m1, 0) + 1
    k = len(cells); nonconst = {}
    for c, rows in cells.items():
        blk = c % m0
        par = set()
        for t in range(p):
            sub = (blk + m0 * t) % m1; n = rows.get(sub, 0)
            if c == 0 and sub == 0: n += r
            par.add(n % 2)
        nonconst[blk] = nonconst.get(blk, 0) + (1 if len(par) > 1 else 0)
    if any(v == 1 for v in nonconst.values()): return k, 'one'
    if all(v == 0 for v in nonconst.values()): return k, 'allconst'
    return k, 'two+'
STAT = {}
def bump(key, n=1): STAT[key] = STAT.get(key, 0) + n
def check(D, L, tag):
    r = len(D); n = 1 << r; vals = values(D, L); pf = prime_factors(L); bump('decorations'); bump('decorations ' + tag)
    worst = []
    for p in pf:
        A = 1
        while L % p**A == 0:
            ns = NS(D, L, p, A); ex, v = vals[p**A]; live = int((ex & ((v - r) % 2 == 0)).sum())
            bump('(i) pairs (D, p^a)')
            if not ns:
                bump('(i) pairs with NS false')
                if live: print("FAIL (i)", D, L, p, A); bump('FAIL')
            else:
                if live: bump('(i) pairs with NS true and the level not silent')
                for q in pf:
                    if q == p: continue
                    B = 1
                    while L % q**B == 0:
                        d = p**A * q**B; k, kind = cells_class(D, L, p, A, q, B)
                        ex_d, v_d = vals[d]; par = int((ex_d & ((v_d - r) % 2 == 0)).sum()); new = int(new_event(vals, d, r).sum())
                        bump('(ii) cases (D, p^a, q^b) with NS'); bump('(ii) kind ' + kind)
                        if kind == 'one':
                            if par: print("FAIL one", D, L, p, A, q, B); bump('FAIL')
                            bound = Fr(0)
                        elif kind == 'allconst': bound = W_alpha(p, q, k)
                        else: bound = W_beta(p, q, k)
                        if par: bump('(ii) cases with a value of the parity of r at d')
                        if new:
                            bump('(ii) cases with P(N_d) > 0'); bump('(ii) P(N_d) > 0, kind ' + kind + ', k = %d' % k)
                            share = Fr(new, n)
                            if share > bound: print("FAIL (ii)", D, L, p, A, q, B, kind, k, share, bound); bump('FAIL')
                            worst.append((share / bound, share, bound, (p, A, q, B), kind, k))
                            if share > lemmaC(p, q, k) / 2: bump('(ii) cases above half of Lemma C')
                        B += 1
            A += 1
    return worst
def crt_place(i, x, p, q):
    for y in range(p * q):
        if y % p == i and y % q == x: return y
def planted(rng, L, p, a, q, b, rmax, kmax):
    d = p**a * q**b; d0 = d // (p * q)
    k = rng.randint(1, min(kmax, d0)); reps = [0] + rng.sample(range(1, d0), k - 1) if d0 > 1 else [0]
    D = []
    for c in reps:
        mode = rng.choice(['even', 'even', 'even', 'mixed', 'pair'])
        if mode == 'pair' and c != 0:
            y = rng.randrange(p * q); D += [(c + d0 * y + d * rng.randrange(L // d)) % L] * 2; continue
        if mode == 'even':
            de = [0] * p; ga = [0] * q
            for _ in range(rng.choice([1, 1, 2])): de[rng.randrange(p)] = rng.choice([2, -2])
            if rng.random() < .7: ga[rng.randrange(q)] = rng.choice([2, -2, 2, -2, 1, -1])
            if rng.random() < .15: ga = [g + 1 for g in ga]
        else:
            de = [rng.choice([0, 0, 0, 1, -1, 2]) for _ in range(p)]; ga = [rng.choice([0, 0, 0, 0, 1, -1]) for _ in range(q)]
        for i in range(p):
            for x in range(q):
                if c == 0 and i == 0 and x == 0: continue
                m = abs(de[i] + ga[x])
                if m and rng.random() < .04: m += 2
                y = crt_place(i, x, p, q)
                D += [(c + d0 * y + d * rng.randrange(L // d)) % L for _ in range(m)]
    if rng.random() < .3: D += [rng.randrange(L)] * 2
    if rng.random() < .2: D += [0] * rng.randint(1, 2)
    return D if 0 < len(D) <= rmax else None
if __name__ == "__main__":
    mode = sys.argv[1]; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1; rng = random.Random(seed)
    allworst = []
    if mode == 'exh':
        from itertools import combinations_with_replacement as cwr
        for L, rmax in ((35, 3), (25, 4), (55, 2), (175, 2)):
            for r in range(1, rmax + 1):
                for D in cwr(range(1, L), r): allworst += check(list(D), L, 'exhaustive Z_%d' % L)
    if mode == 'planted':
        cnt = int(sys.argv[3]); rmax = int(sys.argv[4])
        confs = [(35, 5, 1, 7, 1), (35, 7, 1, 5, 1), (175, 5, 2, 7, 1), (175, 5, 1, 7, 1), (245, 5, 1, 7, 2), (245, 7, 2, 5, 1), (55, 5, 1, 11, 1), (175, 7, 1, 5, 2), (1225, 5, 2, 7, 2)]
        done = 0
        while done < cnt:
            L, p, a, q, b = rng.choice(confs); D = planted(rng, L, p, a, q, b, rmax, 3)
            if D is None: continue
            allworst += check(D, L, 'planted Z_%d' % L); done += 1
    if mode == 'hand':
        # built by hand to have large P(N_d) under NS: see the text
        def pl(i, x): return crt_place(i, x, 5, 7)
        D1 = [pl(1, x) for x in range(1, 7) for _ in range(2)] + [pl(j, 0) for j in (2, 3, 4) for _ in range(2)]
        D2 = D1 + [pl(1, 0)] * 2
        D3 = [pl(0, x) for x in range(1, 7) for _ in range(2)] + [pl(j, 0) for j in (1, 2, 3, 4) for _ in range(2)]
        for D in (D1, D2, D3): allworst += check(D, 35, 'hand Z_35')
    for kk in sorted(STAT): print(f"{kk}: {STAT[kk]}")
    allworst.sort(reverse=True)
    print("largest ratios share/bound:", [(str(w[0]), str(w[1]), str(w[2]), w[3], w[4], w[5]) for w in allworst[:8]])
