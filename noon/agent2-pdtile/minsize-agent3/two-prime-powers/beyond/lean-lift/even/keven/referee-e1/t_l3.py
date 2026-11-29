# Referee's test of Lemma 3 (i), (ii) and of the steps of its proof, signing by signing.  usage: t_l3.py seed seconds
import sys, time, random
import numpy as np
from fractions import Fraction as Fr
from ev import *

Q7CELLS = len(sys.argv) > 3 and sys.argv[3] == 'q7cells'
def crt3(t, y, m):
    # residue modulo 3m that is t mod 3 and y mod m (3 does not divide m)
    for b in range(y % m, 3*m, m):
        if b % 3 == t: return b

def lift(t, y, m, L, rng):
    return (crt3(t, y, m) + 3*m*rng.randrange(L // (3*m))) % L

def check(D, L, kind, st):
    D0 = [b for b in D if b % 3 == 0]; D1 = [b for b in D if b % 3 == 1]; D2 = [b for b in D if b % 3 == 2]
    assert len(D1) in (2, 4) and len(D2) in (2, 4)
    D = D0 + D1 + D2; F = D0 + D1; r = len(D); n0, n1, n2 = len(D0), len(D1), len(D2)
    S = signs(r)
    vals = all_values(D, L)
    Sf = S[:, :n0+n1] * np.array([1]*n0 + [-1]*n1, dtype=np.int32)   # F with the signs of D_1 reversed, on the signings of D
    valsF = all_values(F, L)                                          # F as a decoration of its own
    st['dec', kind] = st.get(('dec', kind), 0) + 1
    for d in divisors(L):
        if d % 3 or d % 9 == 0 or d == 3: continue
        m = d // 3
        st['pair', kind] = st.get(('pair', kind), 0) + 1
        # the layer event against the equality of the class sums
        T = powtable(m)
        A12 = ((S[:, n0:n0+n1] @ T[[b % m for b in D1]] - S[:, n0+n1:] @ T[[b % m for b in D2]]) == 0).all(axis=1)
        eq = np.ones(1 << r, dtype=bool); s1nz = np.zeros(1 << r, dtype=bool)
        for y in set(b % m for b in D1 + D2):
            s1 = sum((S[:, n0+i] for i, b in enumerate(D1) if b % m == y), np.zeros(1 << r, dtype=np.int32))
            s2 = sum((S[:, n0+n1+i] for i, b in enumerate(D2) if b % m == y), np.zeros(1 << r, dtype=np.int32))
            eq &= (s1 == s2); s1nz |= (s1 != 0)
        if not (A12 == eq).all(): st['FAIL layer event'] = (D, L, d); return
        # values of D at 3m' against those of F~ at m', on the layer event, for m' = m and m/p
        Ft = {}
        for mp in [m] + [m // p for p in primes_of(m)]:
            exF, vF = value_at(F, mp, Sf); Ft[mp] = (exF, vF)
            exD, vD = vals[3*mp]
            if not ((exD == exF) | ~A12).all() or not ((vD == vF) | ~(A12 & exD)).all():
                st['FAIL identification'] = (D, L, d, mp); return
        # v_m(D) = v_d(D) iff D_1 flat at m, on {v_d exists}
        exd, vd = vals[d]; exm, vm = vals[m]
        flat1 = ((S[:, n0:n0+n1] @ T[[b % m for b in D1]]) == 0).all(axis=1)
        if not (((exm & (vm == vd)) == flat1) | ~exd).all(): st['FAIL new with respect to 3'] = (D, L, d); return
        ED = new_at(vals, d) & ((vd - r) % 2 == 0)
        newF = Ft[m][0].copy()
        for p in primes_of(m):
            newF &= ~(Ft[m // p][0] & (Ft[m // p][1] == Ft[m][1]))
        EP = A12 & ~flat1 & newF & ((Ft[m][1] - len(F)) % 2 == 0)
        if not (ED == EP).all(): st['FAIL event of the proof'] = (D, L, d); return
        if not (~ED | s1nz).all(): st['FAIL s1 not 0'] = (D, L, d); return
        lhs = frac(ED)
        # right side of (i), from F alone
        exFm, vFm = valsF[m]
        rhsF = frac(new_at(valsF, m) & ((vFm - len(F)) % 2 == 0))
        m0 = m // rad(m)
        cl = cells(D, d); k = len(cl)
        occF = set([b % m0 for b in F] + [0])
        e = sum(1 for c in cl if c not in occF)
        assert k - e == len(cells(F, m))
        bi = Fr(1, 4) * Fr(1, 2**e) * rhsF
        if lhs > bi: st['FAIL (i)'] = (D, L, d, str(lhs), str(bi)); return
        ps = primes_of(m)
        if len(ps) == 1:
            bii = Fr(1, 2**(k-1)) * Fr(1, 4**(ps[0]-1))
            if ps[0] == 5: bii = min(bii, Fr(257, 131072))
        else:
            bii = Fr(1, 2**(k-1)) * Fr(1, 4)
            for p in ps: bii *= Fr(1, 2**(p-2))
        if lhs > bii: st['FAIL (ii)'] = (D, L, d, str(lhs), str(bii)); return
        if lhs > 0:
            st['pos', kind] = st.get(('pos', kind), 0) + 1
            if e >= 1: st['pos e>=1', kind] = st.get(('pos e>=1', kind), 0) + 1
            if lhs == bi: st['eq (i)', kind] = st.get(('eq (i)', kind), 0) + 1
            if lhs == bii: st['eq (ii)', kind] = st.get(('eq (ii)', kind), 0) + 1
            key = ('max', kind, d, k)
            if lhs > st.get(key, (Fr(0),))[0]: st[key] = (lhs, bii)
        elif rhsF > 0:
            st['rhs pos, lhs 0', kind] = st.get(('rhs pos, lhs 0', kind), 0) + 1

def gen_random(rng):
    L = rng.choice([15, 21, 33, 45, 63, 75, 105, 147, 165, 195, 225, 315, 375, 525, 735])
    n1, n2 = rng.choice([2, 4]), rng.choice([2, 4])
    r0 = rng.randrange(0, 15 - n1 - n2 - 2)
    pool = [rng.randrange(L) for _ in range(rng.choice([2, 3, 4, 6, 20]))]
    def pick(t):
        b = rng.choice(pool); b -= (b % 3 - t); return b % L
    D = [pick(1) for _ in range(n1)] + [pick(2) for _ in range(n2)] + [pick(0) for _ in range(r0)]
    if rng.random() < .5:   # doubled elements
        D = D[:n1+n2] + [b for b in D[n1+n2:n1+n2+r0//2] for _ in (0, 1)]
    return D, L

def gen_planted(rng, m, cap=16):
    # F on Z_m built from blocks that can give v_m(F) new with the parity; then D_1 chosen inside F and D_2 matched to it
    ps = primes_of(m); m0 = m // rad(m)
    L = 3*m*rng.choice([1, 1, 1, 3])
    F = []
    style = rng.choice(['pairs', 'singles', 'mixed', 'axes'])
    cellsF = [0] + rng.sample(range(1, m0), min(m0-1, rng.choice([0, 0, 1, 1, 2]))) if m0 > 1 else [0]
    for c in cellsF:
        q = rng.choice(ps)
        if style == 'axes' and len(ps) >= 2:
            pts = set()
            for p in ps: pts |= set((c + (m // p)*y) % m for y in range(1, p))
            if c: pts.add(c)
            mult = 1
        else:
            pts = set((c + (m // q)*y) % m for y in range(q))
            if c == 0: pts.discard(0)
            mult = 2 if style == 'pairs' else 1 if style == 'singles' else rng.choice([1, 2])
            if c and rng.random() < .3: pts = set([rng.choice(sorted(pts))]); mult = 2
        for y in sorted(pts): F += [y]*mult
    if rng.random() < .4: F += [0]*rng.choice([1, 2])
    if rng.random() < .3 and F: F.remove(rng.choice(F))
    if rng.random() < .3: F += [rng.randrange(m)]*rng.choice([1, 2])
    n1, n2 = rng.choice([2, 2, 4]), rng.choice([2, 2, 4])
    if len(F) < n1: F += [rng.randrange(m) for _ in range(n1)]
    while len(F) + n2 > cap:
        F.remove(rng.choice(F))
    rng.shuffle(F)
    how = rng.random()
    if how < .5:      # D_1: elements at one or two residues of F (pairs if there are)
        ys = sorted(set(F)); y = rng.choice(ys); cand = [i for i, b in enumerate(F) if b == y]
        idx = cand[:n1]
        while len(idx) < n1:
            j = rng.randrange(len(F))
            if j not in idx: idx.append(j)
    else:
        idx = rng.sample(range(len(F)), n1)
    D1 = [F[i] for i in idx]; D0 = [F[i] for i in range(len(F)) if i not in idx]
    D2 = list(D1)
    while len(D2) < n2: D2 += [rng.choice(D1 + D1 + [rng.randrange(m)])]*2
    D2 = D2[:n2] if len(D2) > n2 else D2
    u = rng.random()
    if u < .15: D2[rng.randrange(len(D2))] = rng.randrange(m)
    elif u < .3 and m0 > 1:   # a pair of D_2 in a cell of its own
        y = rng.randrange(m); D2[0] = y; D2[1] = y
    elif u < .4 and len(D2) == 4:
        y = rng.randrange(m); D2[2] = y; D2[3] = y
    D = [lift(0, y, m, L, rng) for y in D0] + [lift(1, y, m, L, rng) for y in D1] + [lift(2, y, m, L, rng) for y in D2]
    return D, L

def gen_overlay(rng, q):
    # Proposition O of the third text, and variants: several cells (m = q^2), fours, chains of 3 below, perturbed
    j = rng.choice([1, 1, 2]) if q == 5 else (2 if Q7CELLS else 1)
    m = q**j; L = 3*m*(1 if (q == 7 and j == 2) else rng.choice([1, 1, 3])) * (rng.choice([1, 1, 7]) if q == 5 and j == 1 else 1)
    A = rng.randrange(1, q); sc = m // q
    mult1 = 2
    D1 = [A*sc]*mult1; D2 = [A*sc]*rng.choice([2, 2, 4]); D0 = []
    for B in range(1, q):
        if B != A: D0 += [B*sc]*rng.choice([2, 2, 2, 4] if q == 5 else [2])
    if j == 2:
        for _ in range(1 if q == 7 else rng.choice([0, 1, 1, 2])):
            c = rng.randrange(1, q); y = rng.randrange(q); t = rng.choice([0, 0, 2, 2, 1])
            if t == 0: D0 += [c + q*y]*2
            elif t == 2: D2 += [c + q*y]*2
            else: D1 += [c + q*y]*2; D2 += [c + q*y]*2
    if len(D2) not in (2, 4): D2 = D2[:4]
    if len(D1) not in (2, 4): D1 = D1[:4]
    u = rng.random()
    if u < .2 and D0: D0[rng.randrange(len(D0))] = rng.randrange(m)
    elif u < .3: D0 += [0]*rng.choice([1, 2])
    elif u < .4: D0 += [rng.randrange(m)]*2
    while len(D0) + len(D1) + len(D2) > 16: D0.pop()
    M = L // 3
    D = [lift(0, y, m, L, rng) for y in D0] + [lift(1, y, m, L, rng) for y in D1] + [lift(2, y, m, L, rng) for y in D2]
    return D, L

if __name__ == "__main__":
    seed = int(sys.argv[1]); secs = float(sys.argv[2]); rng = random.Random(seed)
    st = {}; t0 = time.time()
    kinds = [('random', gen_random), ('overlay q=5', lambda g: gen_overlay(g, 5)), ('overlay q=7', lambda g: gen_overlay(g, 7)),
             ('planted m=5', lambda g: gen_planted(g, 5)), ('planted m=7', lambda g: gen_planted(g, 7)),
             ('planted m=25', lambda g: gen_planted(g, 25)), ('planted m=35', lambda g: gen_planted(g, 35)),
             ('planted m=49', lambda g: gen_planted(g, 49, 15)), ('planted m=55', lambda g: gen_planted(g, 55)),
             ('planted m=65', lambda g: gen_planted(g, 65, 15))]
    if Q7CELLS: kinds = [('overlay q=7, m=49, two cells', lambda g: gen_overlay(g, 7)), kinds[6], kinds[8], kinds[5]]
    i = 0
    while time.time() - t0 < secs and not any(str(k).startswith('FAIL') for k in st):
        kind, g = kinds[i % len(kinds)]; i += 1
        D, L = g(rng)
        n1 = sum(1 for b in D if b % 3 == 1); n2 = sum(1 for b in D if b % 3 == 2)
        if n1 not in (2, 4) or n2 not in (2, 4) or len(D) > 16: continue
        check(D, L, kind, st)
    for k in sorted(st, key=str): print(k, st[k] if not isinstance(st[k], tuple) else tuple(str(x) for x in st[k]))
    print("failures:", [k for k in st if str(k).startswith('FAIL')])
