# A search against W2's GUESS (not a claim): "e1's weights (ii) hold for all even layers", and against the bounds
# (N), (C) of Theorem 2, on Z_75 with larger decorations than all signings allow (method by cells; cells of at most
# 16 elements).  Random moves from planted decorations; a move is kept when P(E)/[e1's weight] does not fall.
# usage: t_climb.py SEED SECONDS
import random, sys, time
from ev import *
from chk import *

seed, budget = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
d, m, m0, q = 75, 25, 5, 5
starts = [
    [1, 10, 16, 20, 31, 40, 45, 46, 50, 55, 61],                     # W2's fact C (case N, two cells, 1/512)
    [0, 3, 3, 15, 28, 30, 33, 43, 45, 48, 53, 60, 63, 68],           # 3/2048, case N, two cells (my run)
    [0, 7, 12, 15, 22, 27, 30, 32, 42, 45, 47, 60, 72, 72],          # 3/2048, case N, two cells (my run)
    [5, 6, 10, 15, 21, 35, 36, 45, 51, 55, 66],                      # e1's referee's eleven elements (1/512 through E0)
    [10, 10, 40, 40, 50, 50, 51, 51, 55, 55, 70, 70],                # W2's fact D (case C, two cells, 1/1024)
    [0, 0, 5, 15, 15, 20, 24, 24, 30, 30, 30, 45, 55, 60, 60, 70],   # 1/1024 through E0, case C, two cells (my run)
    [0, 0, 5, 5, 20, 20, 25, 25, 35, 35, 65, 65],                    # one cell, 1/512 through E1
    [0, 0, 15, 15, 20, 20, 30, 30, 60, 60, 70, 70],                  # one cell, 1/512 through E0
]


def e1w(k):
    lam = Fr(1, 2 ** (k - 1)) * Fr(1, 4 ** (q - 1))
    return min(lam, Fr(257, 131072))


def ok(D):
    n1 = sum(1 for b in D if b % 3 == 1)
    n2 = sum(1 for b in D if b % 3 == 2)
    if n1 % 2 or n2 % 2 or n1 == 0 or n2 == 0 or len(D) > 34:
        return False
    cnt = Counter(b % m0 for b in D)
    return max(cnt.values()) <= 16


def move(D):
    D = list(D)
    for _ in range(rng.choice([1, 1, 1, 2, 2, 3])):
        u = rng.random()
        i = rng.randrange(len(D))
        t, y = D[i] % 3, D[i] % m
        cells = sorted(set(b % m0 for b in D) | {0})
        if u < 0.25:
            D[i] = crt3(rng.randrange(3), y, m)
        elif u < 0.45:
            c = rng.choice(cells)
            D[i] = crt3(t, (c + m0 * rng.randrange(q)) % m, m)
        elif u < 0.65:
            D.append(D[i])
        elif u < 0.8 and len(D) > 6:
            D.pop(i)
        elif u < 0.9:
            c = rng.choice(cells)
            D.append(crt3(rng.randrange(3), (c + m0 * rng.randrange(q)) % m, m))
        else:
            c = rng.choice(cells)
            b = crt3(rng.randrange(3), (c + m0 * rng.randrange(q)) % m, m)
            D += [b, b]
    return D


fails, stats = [], {}
seen = {}
top = Counter()
examples = {}
above = []
while time.time() - t0 < budget:
    cur = list(rng.choice(starts))
    rec = check(cur, d, fails, stats, 'climb', do_i=False)
    val = (rec['pE0'] + rec['pE1']) / e1w(rec['k'])
    for step in range(400):
        if time.time() - t0 > budget:
            break
        new = move(cur)
        if not ok(new):
            continue
        key = tuple(sorted(new))
        if key in seen:
            v2 = seen[key]
        else:
            rec = check(new, d, fails, stats, 'climb', do_i=False)
            pE = rec['pE0'] + rec['pE1']
            v2 = pE / e1w(rec['k'])
            seen[key] = v2
            if pE > 0:
                lab = (rec['k'], 'N' if rec['odd'] else 'C', str(pE), str(v2))
                top[lab] += 1
                examples.setdefault(lab, (list(key), str(rec['pE0']), str(rec['pE1'])))
            if v2 > 1:
                above.append((list(key), rec['k'], str(rec['pE0']), str(rec['pE1'])))
        if v2 >= val:
            cur, val = new, v2
print('seed', seed, 'seconds', round(time.time() - t0), 'different decorations on Z_75:', len(seen))
show(stats, fails)
print('P(E) above e1\'s weight (ii):', len(above), above[:10])
print('largest ratios P(E)/[e1 weight] met, by (k, case, P(E), ratio): number of decorations, one example')
for lab in sorted(top, key=lambda l: -Fr(l[3]))[:14]:
    print('  ', lab, top[lab], examples[lab])
