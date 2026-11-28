"""Exact counts in the setting of Proposition S on L' = p^2 q (p, q >= 5): what the divisors pq and p^2 q carry, and tests of
 [TP]  sum over e in {pq, p^2 q} of (A_e + B_e/2) <= f_p f_q / 2          (Theorem P)
 [Y+]  A_e <= f_p f_q / 4 for both e                                        (Corollary Y+)
 [J]   if levels 1, 2 of p are live, B_pq > 0 and (A_(p^2 q) > 0 or B_(p^2 q) > 0): B_pq <= (9/16) f_p f_q   (Lemma J)
 [ROW] in the case of [J]: every class c != 0 mod p holds at least 2 elements of D*, but for at most one class
 [X]   A_e B_e = 0
D° has r elements on Z_L', its last two are b_1, b_2; L'' = gcd(L', b_1 - b_2); D* = D° without b_2, modulo L''.
A_e = P(v_e(D°) new at e, != r mod 2); B_e = P(v_e(D*) new at e, == r - 1 mod 2), 0 if e does not divide L''.
usage: t_pairs.py p q seed seconds maxr"""
import sys, time, random
from math import gcd
from fractions import Fraction as Fr
from kb import terms_mitm, terms_mult, live_levels
if len(sys.argv) > 7 and sys.argv[7] == 'mult': terms_mitm = terms_mult      # the grouped counter, for more elements
PLINE = len(sys.argv) > 8 and sys.argv[8] == 'pline'                              # mostly p-lines in the classes c != 0
p, q, seed, secs, maxr = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
rnd = random.Random(seed); L = p * p * q; W = Fr(1, 2**(p + q - 4))
def el(c, x, y):
    """the residue b mod p^2 q with b = c + p x (mod p^2), b = y (mod q)"""
    a = (c + p * x) % (p * p)
    for k in range(q):
        b = a + p * p * k
        if b % q == y % q: return b
def zero_cell(kind):
    out = []
    if kind == 'fam':
        out += [el(0, x, 0) for x in range(1, p)] + [el(0, 0, y) for y in range(1, q)]
    elif kind == 'famm':
        m1, m2 = rnd.choice([(1, 2), (2, 1), (2, 2), (1, 3), (3, 1)])
        for x in range(1, p): out += [el(0, x, 0)] * m1
        for y in range(1, q): out += [el(0, 0, y)] * m2
    elif kind == 'shift':
        x0, y0 = rnd.randrange(p), rnd.randrange(q)   # a cross with centre (x0, y0) passing through (0, 0)
        if rnd.random() < 0.5: x0 = 0
        else: y0 = 0
        out += [el(0, x, y0) for x in range(p) if (x, y0) != (0, 0)] + [el(0, x0, y) for y in range(q) if y != y0 and (x0, y) != (0, 0)]
    elif kind == 'one':
        out += [el(0, 0, y) for y in range(1, q)]
    else:
        for _ in range(rnd.randrange(0, 6)): out.append(el(0, rnd.randrange(p), rnd.randrange(q)))
    return out
def unit(c, t0):
    y = t0 if t0 is not None else rnd.randrange(q)
    k = rnd.choice(['pair'] * 6 + ['pair2', 'pline', 'qline', 'single', 'triple', 'none'])
    x = rnd.randrange(p)
    if k == 'pair': return [el(c, x, y)] * 2
    if k == 'pair2': return [el(c, x, y)] * 2 + [el(c, rnd.randrange(p), rnd.randrange(q))] * 2
    if k == 'pline': return [el(c, xx, y) for xx in range(p)]
    if k == 'qline': return [el(c, x, yy) for yy in range(q)]
    if k == 'single': return [el(c, x, y)]
    if k == 'triple': return [el(c, x, y)] * 3
    return []
def gen():
    zk = rnd.choice(['fam', 'fam', 'fam', 'famm', 'shift', 'one', 'rand'])
    base = zero_cell(zk)
    t0 = rnd.randrange(q) if rnd.random() < 0.6 else None
    for c in range(1, p): base += unit(c, t0)
    if rnd.random() < 0.15: base.append(rnd.randrange(L))
    if len(base) < 2: return None
    mode = rnd.choice(['dup', 'dup', 'dupin', 'shiftpq', 'shiftpp', 'free'])
    if mode == 'dup':
        b1 = rnd.choice(base); rest = list(base); rest.remove(b1); D = rest + [b1, b1]
    elif mode == 'dupin':
        dups = [b for b in set(base) if base.count(b) >= 2]
        if not dups: return None
        b1 = rnd.choice(dups); rest = list(base); rest.remove(b1); rest.remove(b1); D = rest + [b1, b1]
    elif mode == 'shiftpq':
        b1 = rnd.choice(base); rest = list(base); rest.remove(b1); D = rest + [b1, (b1 + p * q * rnd.randrange(1, p)) % L]
    elif mode == 'shiftpp':
        b1 = rnd.choice(base); rest = list(base); rest.remove(b1); D = rest + [b1, (b1 + p * p * rnd.randrange(1, q)) % L]
    else:
        b1 = rnd.choice(base); rest = list(base); rest.remove(b1); D = rest + [b1, rnd.randrange(L)]
    return zk + '/' + mode, D
def genJ():
    """aimed at Lemma J: a cross at the level pq whose column arm lies in the classes c != 0 mod p, each class a union of
    cells of p^2 q that can vanish (pairs, fours, p-lines), with at most one class spoilt"""
    base = []
    if rnd.random() < 0.7:      # centre (0, 0): the row arm is the q-arm of the zero cell
        m2 = rnd.choice([1, 1, 1, 2, 3])
        for y in range(1, q): base += [el(0, 0, y)] * m2
        if rnd.random() < 0.7: base += [el(0, x, 0) for x in range(1, p)]
        rows = list(range(1, p))
    else:                       # centre (s0, 0), s0 != 0: the row arm is a q-line inside the cell s0
        s0 = rnd.randrange(1, p); x0 = rnd.randrange(p)
        base += [el(s0, x0, y) for y in range(q)]
        if rnd.random() < 0.7: base += [el(0, x, 0) for x in range(1, p)]
        rows = [c for c in range(1, p) if c != s0]
    spoil = rnd.choice(rows + [None, None])
    uk = rnd.choice(['pair', 'pair', 'pline', 'four', 'mix'])
    if PLINE: uk = rnd.choice(['pline', 'pline', 'pline', 'mix'])
    for c in rows:
        k = uk if uk != 'mix' else rnd.choice(['pair', 'pline', 'four', 'pp'])
        x = rnd.randrange(p)
        if c == spoil: k = rnd.choice(['single', 'triple', 'pair'])
        if k == 'pair': base += [el(c, x, 0)] * 2
        elif k == 'four': base += [el(c, x, 0)] * 4
        elif k == 'pp': base += [el(c, x, 0)] * 2 + [el(c, (x + 1) % p, 0)] * 2
        elif k == 'pline': base += [el(c, xx, 0) for xx in range(p)]
        elif k == 'single': base += [el(c, x, 0)]
        else: base += [el(c, x, 0)] * 3
    mode = rnd.choice(['dup', 'dup', 'dupin', 'shiftpq'])
    if mode == 'dup':
        b1 = rnd.choice(base); rest = list(base); rest.remove(b1); D = rest + [b1, b1]
    elif mode == 'dupin':
        dups = [b for b in set(base) if base.count(b) >= 2]
        if not dups: return None
        b1 = rnd.choice(dups); rest = list(base); rest.remove(b1); rest.remove(b1); D = rest + [b1, b1]
    else:
        b1 = rnd.choice(base); rest = list(base); rest.remove(b1); D = rest + [b1, (b1 + p * q * rnd.randrange(1, p)) % L]
    return 'J/' + mode, D
def analyse(D):
    r = len(D); b1, b2 = D[-2], D[-1]; L2 = gcd(L, b1 - b2) if b1 != b2 else L
    tO = terms_mitm(D, [p * q, p * p * q]); Ds = [b % L2 for b in D[:-1]]
    tS = terms_mitm(Ds, [e for e in (p * q, p * p * q) if L2 % e == 0])
    A = {e: tO[e][1] for e in (p * q, p * p * q)}
    B = {e: (tS[e][2] if e in tS else Fr(0)) for e in (p * q, p * p * q)}
    NO = {e: tO[e][0] for e in (p * q, p * p * q)}
    return L2, Ds, A, B, NO
if __name__ == '__main__':
    t0 = time.time(); n = 0; fails = 0; seen = set(); table = {}; bestT = Fr(0); bestTh = Fr(0); bestThD = None; nhigh = 0; nJ = 0; bestJ = Fr(0)
    bykind = {}; maxr_seen = 0; bestA = Fr(0); npos = 0
    colmax = [Fr(0)] * 4
    while time.time() - t0 < secs:
        g = genJ() if (len(sys.argv) > 6 and rnd.random() < float(sys.argv[6])) else gen()
        if g is None: continue
        kind, D = g
        if not (3 <= len(D) <= maxr): continue
        key = tuple(D)
        if key in seen: continue
        seen.add(key); n += 1; bykind[kind] = bykind.get(kind, 0) + 1; maxr_seen = max(maxr_seen, len(D))
        try: L2, Ds, A, B, NO = analyse(D)
        except MemoryError:
            n -= 1; continue
        e1, e2 = p * q, p * p * q
        T = sum(A[e] + B[e] / 2 for e in (e1, e2))
        if T > 0: npos += 1
        bad = []
        if T > W / 2: bad.append('TP')
        if max(A.values()) > W / 4: bad.append('Y+')
        if any(A[e] * B[e] != 0 for e in A): bad.append('X')
        lv = live_levels(L, D, p)
        high = (A[e2] > 0 or B[e2] > 0) and lv == [1, 2]
        if high:
            nhigh += 1
            tup = (A[e1] / W, B[e1] / W, A[e2] / W, B[e2] / W)
            colmax = [max(a, b) for a, b in zip(colmax, tup)]
            table[tup] = table.get(tup, 0) + 1
            if T > bestTh: bestTh, bestThD = T, (D, L2)
            if B[e1] > 0:
                nJ += 1; bestJ = max(bestJ, B[e1])
                if B[e1] > Fr(9, 16) * W: bad.append('J')
                rows = [sum(1 for b in Ds if b % p == c) for c in range(1, p)]
                if sum(1 for x in rows if x < 2) > 1: bad.append('ROW')
        bestT = max(bestT, T); bestA = max(bestA, max(A.values()))
        if bad:
            fails += 1; print('FAIL', bad, D, L2, A, B, flush=True)
    print(f"L' = {L} = {p}^2*{q}, seed {seed}: {n} decorations of {min(len(k) for k in seen)} to {maxr_seen} elements; a positive term at pq or p^2q in {npos}; failures {fails}")
    print(f"  kinds (zero cell/how b_2 is chosen): {dict(sorted(bykind.items()))}")
    print(f"  largest sum T = {bestT} = {bestT / W} f_p f_q (bound 1/2 f_p f_q); largest A_e = {bestA} = {bestA / W} f_p f_q (bound 1/4)")
    print(f"  p^2 q of rank 2 with a positive term: {nhigh} decorations; largest T among them = {bestTh} = {bestTh / W} f_p f_q; at {bestThD}")
    print(f"  of these with B_pq > 0: {nJ}; largest B_pq = {bestJ} = {bestJ / W} f_p f_q (bound 9/16)")
    print('  largest values among them, in units of f_p f_q: A_pq', colmax[0], ' B_pq', colmax[1], ' A_p2q', colmax[2], ' B_p2q', colmax[3], '; different rows in the table below:', len(table))
    print("  what the divisors carry when p^2 q (rank 2) has a positive term, in units of f_p f_q: (A_pq, B_pq, A_p2q, B_p2q): count")
    for tup, c in sorted(table.items(), key=lambda kv: -kv[1])[:40]:
        print('   ', tuple(str(x) for x in tup), c)
