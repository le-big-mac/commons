"""Test of Corollary Y+ with two cells: L = p^2 q, d = p^2 q, B occupying exactly two classes mod p (the zero cell and one
other, C_1), so that k(d) = 2 and d has the pattern p.q (level 1 of p is not live).  Checks
  P(v_d new at d) <= f_p f_q / 2 (Lemma C)  and  P(v_d new at d, v_d != r mod 2) <= f_p f_q / 4.
Exact, all signings (meet in the middle).  usage: t_k2.py p q seed seconds maxr"""
import sys, time, random
from fractions import Fraction as Fr
from kb import terms_mitm, cells
p, q, seed, secs, maxr = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
rnd = random.Random(seed); L = p * p * q; W = Fr(1, 2**(p + q - 4))
def el(c, x, y):
    a = (c + p * x) % (p * p)
    for k in range(q):
        b = a + p * p * k
        if b % q == y % q: return b
def mult(k):
    return {0: 1, 1: 2, 2: rnd.choice([1, 1, 2, 3]), 3: 3}[k]
def shape(c, kind, through0):
    """a set of places (x, y) with multiplicities inside the cell c"""
    out = []
    x0 = 0 if through0 else rnd.randrange(p); y0 = 0 if through0 else rnd.randrange(q)
    k1, k2 = rnd.choice([(0, 0), (0, 0), (1, 0), (0, 1), (1, 1), (2, 2), (2, 0), (0, 2)])
    if kind == 'point': out += [el(c, x0, y0)] * rnd.choice([0, 1, 2, 2, 4])
    elif kind == 'pline':
        for x in range(p): out += [el(c, x, y0)] * mult(k1)
    elif kind == 'qline':
        for y in range(q): out += [el(c, x0, y)] * mult(k1)
    elif kind == 'cross':
        for x in range(p):
            if x != x0: out += [el(c, x, y0)] * mult(k1)
        for y in range(q):
            if y != y0: out += [el(c, x0, y)] * mult(k2)
        out += [el(c, x0, y0)] * rnd.choice([0, 1, 1, 2])
    else:
        for _ in range(rnd.randrange(1, 7)): out.append(el(c, rnd.randrange(p), rnd.randrange(q)))
    if through0 and kind in ('pline', 'qline', 'cross'):
        z = el(c, 0, 0); n0 = rnd.choice([0, 0, 1, 2]); out = [b for b in out if b != z] + [z] * n0
    if rnd.random() < 0.12: out.append(el(c, rnd.randrange(p), rnd.randrange(q)))
    return out
kinds = ['point', 'pline', 'qline', 'cross', 'rand']
t0 = time.time(); n = 0; fails = 0; seen = set(); best = Fr(0); bestD = None; bestN = Fr(0); npos = nposo = 0; bypair = {}; mr = 0
while time.time() - t0 < secs:
    k0, k1 = rnd.choice(kinds), rnd.choice(kinds); c1 = rnd.randrange(1, p)
    D = shape(0, k0, True) + shape(c1, k1, False)
    if not (2 <= len(D) <= maxr) or cells(D, L) != 2: continue
    key = tuple(sorted(D))
    if key in seen: continue
    seen.add(key); n += 1; mr = max(mr, len(D))
    tm = terms_mitm(D, [L])[L]
    if tm[0] > 0: npos += 1; bypair[(k0, k1)] = bypair.get((k0, k1), 0) + 1
    if tm[1] > 0: nposo += 1
    if tm[0] > W / 2 or tm[1] > W / 4: fails += 1; print('FAIL', D, tm, flush=True)
    if tm[1] > best: best, bestD = tm[1], D
    bestN = max(bestN, tm[0])
print(f'Z_{L}, d = {L}, two cells, seed {seed}: {n} decorations of at most {mr} elements; new value possible in {npos}, of the other parity in {nposo}; '
      f'largest P(new) = {bestN} = {bestN / W} f_p f_q (bound 1/2); largest P(new, other parity) = {best} = {best / W} f_p f_q (bound 1/4); failures {fails}')
print('  largest other-parity share at', bestD)
print('  positive cases by (zero cell, other cell):', dict(sorted(bypair.items())))
