# usage: t_prs.py built | t_prs.py rand SEED SECONDS
import sys, re, time, random, glob
from rfb import *
from prs import analyse, TAB
def crtn(res, mods):
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(res, mods):
        Mq = n // q
        x += r * Mq * pow(Mq, -1, q)
    return x % n
if sys.argv[1] == 'built':
    A = '/home/agent3/lean/lift-check/even/round24e/referee-r10104a/'
    seen = {}
    for f in ('built-a.out', 'built-b.out', 'built-c.out', 'built2.out'):
        L = open(A + f).read().split('\n')
        for i, l in enumerate(L):
            m = re.match(r"(\w+) \(referee's.*?\): Z_(\d+): \|Pi\| = (\d+)", l)
            if not m: continue
            src = l if 'X = [' in l else (L[i + 1] if i + 1 < len(L) else '')
            mm = re.search(r"X = \[([^\]]*)\],?\s+Y = \[([^\]]*)\]", src)
            if not mm: continue
            name = m.group(1)
            if name in seen: continue
            seen[name] = (int(m.group(2)), int(m.group(3)), [int(x) for x in mm.group(1).split(',')], [int(x) for x in mm.group(2).split(',')])
    order = sorted(seen, key=lambda k: seen[k][0])
    for name in order:
        n, pi, X, Y = seen[name]
        t0 = time.time()
        o = analyse(X, Y, n)
        print('%s on Z_%d (%d divisors): |Pi| = %d by my counter, the referee\'s output has %d: %s; type B %d; case %s, its number %d; |N\'(Y)| = %d; partners in step (b): %s  [%.0f s]'
              % (name, n, len(divisors(n)), o['pi'], pi, 'EQUAL' if o['pi'] == pi else 'DIFFERENT', o['B'], o['case'], o['bound'], o['nY'], o.get('partners_b'), time.time() - t0), flush=True)
        assert o['pi'] == pi
    sys.exit()
seed = int(sys.argv[2]); budget = float(sys.argv[3]); random.seed(seed)
def deep(k, lo, K, kind):
    """digits lo+1..K (as a number times 3^lo) for k elements of one class"""
    if kind == 'flat' or lo >= K: return [0] * k
    w = random.randint(lo + 1, K)
    if kind == 'pairs':      # pairs spread over the three digits at level w
        return [((i // 2) % 3) * 3 ** (w - 1) for i in range(k)]
    if kind == 'triples':    # (3,3,..) at level lo+1, each triple (1,1,1) at level w
        if w == lo + 1: w = min(K, w + 1)
        return [((i // 3) % 3) * 3 ** lo + ((i % 3) * 3 ** (w - 1) if w > lo + 1 else 0) for i in range(k)]
    if kind == 'spread':
        return [(i % 3) * 3 ** (w - 1) for i in range(k)]
    return [sum(random.choice([0, 0, 1, 2]) * 3 ** (t - 1) for t in range(lo + 1, K + 1)) for _ in range(k)]
SPL = [(6, 2, 2), (6, 2, 2), (6, 2, 2), (4, 4, 2), (4, 4, 2), (7, 3), (7, 3), (4, 3, 3), (4, 3, 3), (5, 5), (8, 2), (6, 4), (5, 3, 2), (8, 1, 1), (6, 3, 1), (5, 4, 1), (7, 2, 1), (9, 1)]
def cls3(sizes, j, K, prefix):
    out = []
    dg = random.sample([0, 1, 2], len(sizes))
    for s, g in zip(sizes, dg):
        kind = random.choice(['flat', 'pairs', 'pairs', 'triples', 'spread', 'rand'] if s >= 3 else ['flat', 'flat', 'rand'])
        if s == 6: kind = random.choice(['pairs', 'pairs', 'pairs', 'triples', 'flat', 'spread', 'rand'])
        out += [prefix + g * 3 ** (j - 1) + x * 3 ** 0 for x in [y for y in deep(s, j, K, kind)]]
    return out
t0 = time.time(); k = 0
by = {}; top = {}
while time.time() - t0 < budget:
    K = random.choice([4, 5, 5, 6])
    qs = random.choice([[5], [5], [5, 7], [5, 7], [5, 11], [5, 7, 11], [5, 7, 11], [5, 7, 13], [5, 7, 11, 13], [7], []])
    n = 3 ** K
    for q in qs: n *= q
    jx = random.choice([1, 1, 2])
    # X: (6,2,2) at level jx; the class of six mostly with O not empty at a level v6
    X3 = cls3((6, 2, 2), jx, K, 0)
    jy = random.randint(jx + 1, K)
    pre = sum(random.choice([0, 1, 2]) * 3 ** (t - 1) for t in range(1, jy))
    if random.random() < 0.08:
        Y3 = [pre + 3 ** (jy - 1) * 0] * 10            # no split level
    else:
        Y3 = cls3(random.choice(SPL), jy, K, pre)
    comps = [(X3, Y3)]; mods = [3 ** K]
    for q in qs:
        if q == 5 and random.random() < 0.65:
            ry = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
            if random.random() < 0.5: random.shuffle(ry)
        elif random.random() < 0.8: ry = [0] * 10
        else: ry = [random.choice([0, 0, 1]) for _ in range(10)]
        t = random.random()
        if t < 0.3: rx = [0] * 10
        elif t < 0.8:
            rx = [0] * 10
            rx[random.randrange(6)] = 1; rx[random.choice([6, 7])] = 1; rx[random.choice([8, 9])] = 1
        else: rx = [random.choice([0, 0, 1]) for _ in range(10)]
        comps.append((rx, ry)); mods.append(q)
    X = [crtn([c[0][i] for c in comps], mods) for i in range(10)]
    Y = [crtn([c[1][i] for c in comps], mods) for i in range(10)]
    o = analyse(X, Y, n)
    k += 1
    key = (o['case'], 'N\'(Y) not empty' if o['nY'] else 'N\'(Y) empty')
    v = by.setdefault(key, [0, 0, 0])
    v[0] += 1
    if o['pi'] > v[1]: v[1] = o['pi']; v[2] = o['bound']
print('seed %d: %d pairs of classes of ten, each from the definition (every divisor, all 1024 x 1024 pairs of signings); no assertion failed' % (seed, k))
print('  case; N\'(Y); pairs of classes; largest |Pi| met; the number of its case for it')
for key in sorted(by):
    print('  %s; %s; %d; %d; %d' % (key[0], key[1], by[key][0], by[key][1], by[key][2]))
print('seconds %.0f' % (time.time() - t0))
