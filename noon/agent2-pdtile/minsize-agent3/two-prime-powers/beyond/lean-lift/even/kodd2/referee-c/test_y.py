# Referee: shape (S11) on squarefree moduli where D° has Lemma Y's structures at two primes p, q >= 5 of L'
# (a row of odd cells, a column of even cells, and changes of it), so that A_pq can be positive; and product
# decorations (the family's members) with b_1, b_2 moved.  Every check of test_c2.check.  usage: test_y.py seed seconds
import sys, time, random
from collections import defaultdict
from test_c2 import *

def gen_y(rng, L, rmax):
    Lp = L // 3; Q = pf(Lp)
    p, q = rng.sample(Q, 2)
    rest = [x for x in Q if x not in (p, q)]
    s0 = rng.randrange(p); t0 = rng.randrange(q)
    cells = []     # (s, t) residues modulo p, q
    a = rng.choice([1, 1, 1, 3]); b = rng.choice([2, 2, 2, 4, 1])
    if rng.random() < 0.5: a, b = b, a
    for t in range(q):
        if t != t0 and (s0, t) != (0, 0): cells += [(s0, t)]*a
    for s in range(p):
        if s != s0 and (s, t0) != (0, 0): cells += [(s, t0)]*b
    if (s0, t0) != (0, 0) and rng.random() < 0.5: cells += [(s0, t0)]*rng.choice([1, 2, 3])
    for _ in range(rng.choice([0, 0, 0, 1, 2])): cells.append((0, 0))
    k = rng.choice([0, 0, 0, 1, 1, 2])
    for _ in range(k):
        m = rng.randrange(3)
        if m == 0 and cells: cells.pop(rng.randrange(len(cells)))
        elif m == 1: cells.append((rng.randrange(p), rng.randrange(q)))
        elif cells: cells.append(rng.choice(cells))
    if len(cells) < 2 or len(cells) > rmax: return None
    rng.shuffle(cells)
    # two of the elements are b1, b2: at random, or two elements of one cell (then L'' contains pq)
    i1, i2 = 0, 1
    if rng.random() < 0.6:
        same = [(i, j) for i in range(len(cells)) for j in range(i+1, len(cells)) if cells[i] == cells[j]]
        if same: i1, i2 = rng.choice(same)
    D = []
    for i, (s, t) in enumerate(cells):
        three = 1 if i == i1 else 2 if i == i2 else 0
        res = {p: s, q: t}
        for x in rest: res[x] = 0 if rng.random() < 0.9 else rng.randrange(x)
        D.append(crt([three] + [res[x] for x in Q], [3] + Q))
    return D

def gen_prod(rng, L, rmax):
    Lp = L // 3; Q = pf(Lp)
    use = [x for x in Q if rng.random() < 0.8] or [rng.choice(Q)]
    D0 = [crt([0] + [t if x == y else 0 for y in Q], [3] + Q) for x in use for t in range(1, x)]
    mode = rng.randrange(4)
    if mode == 0: r1 = [0]*len(Q); r2 = [0]*len(Q)
    elif mode == 1:
        r1 = [rng.randrange(x) if rng.random() < 0.5 else 0 for x in Q]; r2 = list(r1)
    elif mode == 2:
        r1 = [rng.randrange(x) if rng.random() < 0.5 else 0 for x in Q]; r2 = [a if rng.random() < 0.6 else rng.randrange(x) for a, x in zip(r1, Q)]
    else:   # b1, b2 take the place of two singles
        r1 = [0]*len(Q); r2 = [0]*len(Q)
        for which in (r1, r2):
            if D0:
                e = D0.pop(rng.randrange(len(D0)))
                for j, x in enumerate(Q): which[j] = e % x
    D = [crt([1] + r1, [3] + Q), crt([2] + r2, [3] + Q)] + D0
    for _ in range(rng.choice([0, 0, 1, 1, 2])):
        m = rng.randrange(4)
        i = rng.randrange(2, len(D)) if len(D) > 2 else None
        if m == 0 and i: D[i] = 3*rng.randrange(Lp)
        elif m == 1 and i: D.append(D[i])
        elif m == 2 and i: D.pop(i)
        else: D.append(3*rng.randrange(Lp))
    return D if len(D) <= rmax else None

if __name__ == '__main__':
    seed, secs = int(sys.argv[1]), float(sys.argv[2])
    rng = random.Random(seed); stats = defaultdict(int); t0 = time.time(); nf = 0
    while time.time() - t0 < secs:
        if rng.random() < 0.6:
            L, rmax = rng.choice([(105, 16), (165, 16), (195, 16), (231, 16), (1155, 14), (1365, 14)])
            D = gen_y(rng, L, rmax); kind = 'y'
        else:
            L, rmax = rng.choice([(15, 12), (21, 12), (105, 15), (165, 16), (195, 16), (231, 16), (1155, 14)])
            D = gen_prod(rng, L, rmax); kind = 'prod'
        if D is None: continue
        stats['n_' + kind] += 1
        ko, fails = check(D, L, stats)
        if fails: nf += 1; print("FAIL", kind, L, D, fails, flush=True)
    print("seed", seed, "seconds", secs)
    for k in sorted(stats):
        print(" ", k, stats[k] if not k.startswith('best') else (str(stats[k][0]), float(stats[k][0]), 'U=' + str(stats[k][1]), stats[k][2]))
    print("failures:", nf)
