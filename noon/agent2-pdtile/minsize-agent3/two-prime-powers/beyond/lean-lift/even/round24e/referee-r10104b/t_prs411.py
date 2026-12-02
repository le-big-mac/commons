# Statement 1R on pairs in which the class of six of X has 3-split (4,1,1) or (3,3) with O(X_6) not empty
# ((4,1,1): the four in four classes modulo 5, the two single elements in the fifth), Y by random 3-splits. usage: SEED SECONDS
import sys, time, random
from rfb import *
from prs import analyse
seed = int(sys.argv[1]); budget = float(sys.argv[2]); random.seed(seed)
def crtn(res, mods):
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(res, mods):
        Mq = n // q
        x += r * Mq * pow(Mq, -1, q)
    return x % n
SPL = [(6, 2, 2), (6, 2, 2), (4, 4, 2), (7, 3), (4, 3, 3), (5, 5), (8, 2), (6, 4), (5, 3, 2), (8, 1, 1), (6, 3, 1), (5, 4, 1)]
t0 = time.time(); k = 0; by = {}
while time.time() - t0 < budget:
    K = random.choice([4, 5])
    qs = random.choice([[5], [5, 7], [5, 7, 11]])
    n = 3 ** K
    for q in qs: n *= q
    kind = random.choice(['411', '411', '33'])
    j6 = random.randint(2, K - 1 if kind == '33' else K)
    if kind == '411':
        X6 = [0, 0, 0, 0, 3 ** (j6 - 1), 2 * 3 ** (j6 - 1)]; v6 = j6
        x5 = [1, 2, 3, 4, 0, 0]
    else:
        w = random.randint(j6 + 1, K); v6 = w
        X6 = [g * 3 ** (j6 - 1) + t * 3 ** (w - 1) for g in (0, 1) for t in (0, 1, 2)]
        x5 = random.choice([[0] * 6, [0, 0, 0, 0, 0, 1], [0, 1, 2, 0, 1, 2]])
    X3 = X6 + [1, 1, 2, 2]
    x5 = x5 + random.choice([[0, 0, 0, 0], [0, 1, 0, 1], [0, 0, 0, 1]])
    jy = random.randint(2, v6)
    pre = sum(random.choice([0, 1, 2]) * 3 ** (t - 1) for t in range(1, jy))
    sizes = random.choice(SPL); dg = random.sample([0, 1, 2], len(sizes)); Y3 = []
    for s, g in zip(sizes, dg):
        w2 = random.randint(jy, K)
        mode = random.choice(['flat', 'pairs', 'spread'])
        for i in range(s):
            d2 = 0 if (mode == 'flat' or w2 == jy) else (((i // 2) % 3) if mode == 'pairs' else (i % 3)) * 3 ** (w2 - 1)
            Y3.append(pre + g * 3 ** (jy - 1) + (d2 if w2 > jy else 0))
    comps = [(X3, Y3)]; mods = [3 ** K]
    for q in qs:
        if q == 5:
            ry = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4] if random.random() < 0.6 else [0] * 10
            if random.random() < 0.5: random.shuffle(ry)
            rx = x5
        else:
            ry = [0] * 10
            rx = [0] * 10
            if random.random() < 0.7:
                rx[random.randrange(6)] = 1; rx[random.choice([6, 7])] = 1; rx[random.choice([8, 9])] = 1
        comps.append((rx, ry)); mods.append(q)
    X = [crtn([c[0][i] for c in comps], mods) for i in range(10)]
    Y = [crtn([c[1][i] for c in comps], mods) for i in range(10)]
    o = analyse(X, Y, n)
    k += 1
    key = (kind, o['case'].split(' Y=')[0], 'N\'(Y) not empty' if o['nY'] else 'N\'(Y) empty')
    v = by.setdefault(key, [0, 0]); v[0] += 1; v[1] = max(v[1], o['pi'])
print('seed %d: %d pairs with the class of six of X of 3-split (4,1,1) or (3,3); no assertion failed' % (seed, k))
for key in sorted(by): print('  X_6 %s; case %s; %s: %d pairs, largest |Pi| %d' % (key + tuple(by[key])))
print('seconds %.0f' % (time.time() - t0))
