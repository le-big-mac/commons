"""Test of Lemma Y+ (one cell): for D on Z_pq, p, q >= 5: P(v_pq new at pq, v_pq != r mod 2) <= f_p f_q / 8,
and of Lemma C2 (no parity) P(new) <= f_p f_q.  Exact, all signings (half, by symmetry).
usage: t_yplus.py p q seed seconds maxr"""
import sys, time, random
from fractions import Fraction as Fr
from kb import values, terms
p, q, seed, secs, maxr = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
rnd = random.Random(seed); L = p * q
def res(s, t):
    for b in range(L):
        if b % p == s % p and b % q == t % q: return b
RES = {(s, t): res(s, t) for s in range(p) for t in range(q)}
def mult(kind):
    if kind == 0: return 1
    if kind == 1: return 2
    if kind == 2: return rnd.choice([1, 1, 2, 3])
    return rnd.choice([1, 2])
def gen():
    typ = rnd.choice(['II', 'II', 'I', 'rand', 'blocks', 'blocks', 'blocks', 'IIx'])
    occ = {}
    if typ in ('II', 'I', 'IIx'):
        tau = rnd.random() < 0.7
        if tau:
            w = rnd.choice(['c', 'r', 'k'])
            if w == 'c': s0, t0 = 0, 0
            elif w == 'r': s0, t0 = 0, rnd.randrange(1, q)
            else: s0, t0 = rnd.randrange(1, p), 0
        else: s0, t0 = rnd.randrange(1, p), rnd.randrange(1, q)
        ka, kb_ = rnd.choice([(0, 0), (0, 1), (1, 0), (2, 0), (0, 2), (2, 2), (1, 1), (3, 0), (0, 3)])
        for t in range(q):
            if t != t0: occ[(s0, t)] = mult(ka)
        for s in range(p):
            if s != s0: occ[(s, t0)] = mult(kb_)
        if typ != 'I': occ[(s0, t0)] = rnd.choice([1, 1, 2, 3])
        if typ == 'IIx' or rnd.random() < 0.25:
            for _ in range(rnd.choice([1, 1, 2])):
                c = (rnd.randrange(p), rnd.randrange(q)); occ[c] = occ.get(c, 0) + rnd.choice([1, 2])
    elif typ == 'rand':
        for _ in range(rnd.randrange(4, 14)):
            c = (rnd.randrange(p), rnd.randrange(q)); occ[c] = occ.get(c, 0) + 1
    else:
        a = rnd.randrange(1, 3); c = rnd.randrange(1, 4)      # blocks R1 x C2 and R2 x C1, |R1| = a, |C1| = c
        if rnd.random() < 0.5: a, c = rnd.randrange(1, p), rnd.randrange(1, q)
        R1 = rnd.sample(range(p), a); C1 = rnd.sample(range(q), c)
        C2 = [t for t in range(q) if t not in C1]; R2 = [s for s in range(p) if s not in R1]
        m1, m2 = rnd.choice([(1, 1), (1, 1), (1, 2), (2, 1), (3, 1), (1, 3)])
        for s in R1:
            for t in C2: occ[(s, t)] = m1
        for s in R2:
            for t in C1: occ[(s, t)] = m2
        if rnd.random() < 0.6: occ.pop((0, 0), None)
        if rnd.random() < 0.2:
            cc = (rnd.randrange(p), rnd.randrange(q)); occ[cc] = occ.get(cc, 0) + 1
    if rnd.random() < 0.3: occ[(0, 0)] = occ.get((0, 0), 0) + rnd.choice([0, 1, 2])
    D = []
    for c, n in occ.items(): D += [RES[c]] * n
    return typ, D
fp, fq = Fr(1, 2**(p - 2)), Fr(1, 2**(q - 2)); W = fp * fq
t0 = time.time(); n = npos = nposo = 0; best = Fr(0); bestD = None; bestN = Fr(0); fail = 0; bytyp = {}
seen = set()
while time.time() - t0 < secs:
    typ, D = gen()
    if not (2 <= len(D) <= maxr): continue
    key = tuple(sorted(D))
    if key in seen: continue
    seen.add(key)
    tm = terms(L, D, [L], values(L, D, [1, p, q, L]))[L]
    n += 1; bytyp[typ] = bytyp.get(typ, 0) + 1
    if tm[0] > 0: npos += 1
    if tm[1] > 0: nposo += 1
    if tm[0] > W or tm[1] > W / 8:
        fail += 1; print('FAIL', L, D, tm, flush=True)
    if tm[1] > best: best, bestD = tm[1], D
    bestN = max(bestN, tm[0])
print(f'Z_{L} seed {seed}: {n} decorations (by kind {bytyp}), new value possible in {npos}, of the other parity in {nposo}; '
      f'largest P(new) = {bestN} (bound {W}); largest P(new, other parity) = {best} = {best / W} f_p f_q (bound 1/8 f_p f_q = {W / 8}); '
      f'largest r {max(len(k) for k in seen)}; failures {fail}')
print('  largest other-parity share at', bestD)
