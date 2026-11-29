"""Second set of generators for t6 (aimed: events of each rule made large). usage: gen2.py KIND N COUNT SEED"""
import sys, random
import t6
from t6 import crt
from fractions import Fraction as Fr

def comp(n, q, rng, even, lo=2, hi=8):
    while True:
        s = [rng.choice(range(lo, hi + 1, 2) if even else range(lo, hi + 1)) for _ in range(q)]
        if sum(s) == n: return s

def resid(style, r0, t, rng):
    if t == 1: return 0
    step = t // 3 if t % 3 == 0 else 1
    if style == 'free': return r0
    if style == 'cube': return (r0 + rng.randrange(3) * step) % t
    return r0 if rng.random() < .7 else (r0 + rng.randrange(1, 3) * step) % t

def make(kind, n, rng):
    if kind in ('ns5', 'ns7'):
        q = 5 if kind == 'ns5' else 7
        even = rng.random() < .6
        sizes = comp(n, q, rng, even, 2, 6 if q == 7 else 8)
        t = rng.choice([1, 3, 9] if q == 5 else [1, 3, 5, 9, 15])
        style = rng.choice(['free', 'free', 'cube', 'mixed'])
        r0 = rng.randrange(t)
        B = []
        for cl, r in enumerate(sizes):
            for _ in range(r): B.append(crt([cl, resid(style, r0, t, rng)], [q, t]))
        return q * t, B
    if kind == 'two':                 # 5 and 7 live at once, both events possible
        t = rng.choice([1, 1, 3])
        s7 = comp(n, 7, rng, True, 2, 6); s5 = comp(n, 5, rng, True, 2, 8)
        a7 = [c for c, r in enumerate(s7) for _ in range(r)]
        a5 = [c for c, r in enumerate(s5) for _ in range(r)]
        if rng.random() < .5: rng.shuffle(a5)
        else:
            # keep pairs together: equal elements in pairs
            pairs5 = [a5[i] for i in range(0, n, 2)]; rng.shuffle(pairs5)
            a5 = [p for p in pairs5 for _ in range(2)]
        style = rng.choice(['free', 'free', 'mixed'])
        r0 = rng.randrange(t)
        return 35 * t, [crt([a, b, resid(style, r0, t, rng)], [5, 7, t]) for a, b in zip(a5, a7)]
    if kind == 'deep2':               # two live levels of 5: four classes mod 5 are equal pairs (or four equal), the fifth a full group at level 2
        t = rng.choice([1, 3, 3, 9])
        M = 25 * t; B = []
        r0 = rng.randrange(t)
        big = rng.choice([0, 0, 1]) if n >= 18 else 0       # one class with four equal elements
        for c1 in range(1, 5):
            e = crt([c1 + 5 * rng.randrange(5), rng.randrange(t)], [25, t])
            B += [e, e] * (2 if (big and c1 == 1) else 1)
        rest = n - len(B)
        k = rng.choice([4, 4, 3, 0])
        if k == 0: sizes = comp(rest, 5, rng, True, 2, 8) if rest % 2 == 0 and rest >= 10 else None
        if k == 0 and sizes is None: k = 4
        if k == 4: sizes = [rest - 4, 1, 1, 1, 1]
        if k == 3: sizes = [rest - 5, 2, 1, 1, 1]
        step = t // 3 if t > 1 else 0
        for c2, r in enumerate(sizes):
            for j in range(r):
                if r == 1 or t == 1: rr = r0
                elif k == 0: rr = r0
                else:
                    # heavy subclass: mostly r0, the last two at the two other cube classes (the shape of Theorem A's equality)
                    rr = (r0 + (j - r + 3) * step) % t if j >= r - 2 and rng.random() < .8 else r0
                B.append(crt([5 * c2, rr], [25, t]))
        return M, B
    if kind == 'deep3':               # three live levels of 5 on Z_375
        t = 3; M = 125 * t; B = []
        r0 = rng.randrange(t)
        for c1 in range(1, 5):
            e = crt([c1 + 5 * rng.randrange(25), rng.randrange(t)], [125, t]); B += [e, e]
        for c2 in range(1, 5):
            e = crt([5 * c2 + 25 * rng.randrange(5), rng.randrange(t)], [125, t]); B += [e, e]
        rest = n - 16
        sizes = [rest - 4, 1, 1, 1, 1]
        for c3, r in enumerate(sizes):
            for j in range(r):
                rr = r0 if r == 1 else (r0 + 1 + (j % 2)) % 3
                B.append(crt([25 * c3, rr], [125, t]))
        return M, B
    if kind == 'heavy':               # (n-4,1,1,1,1) and (n-6,1,..,1), (n-5,2,1,1,1): heavy subclass in the shape of Theorem A's equality
        q = rng.choice([5, 5, 7])
        t = rng.choice([3, 9, 27])
        r0 = rng.randrange(t); step = t // 3
        B = [crt([cl, r0], [q, t]) for cl in range(1, q)]
        two = (q == 5 and rng.random() < .5)
        if two:
            B.pop(); B += [crt([q - 1, (r0 + step) % t], [q, t]), crt([q - 1, (r0 + 2 * step) % t], [q, t])]
        heavy = n - len(B)
        sty = rng.choice(['A', 'A', 'B', 'C'])
        for j in range(heavy):
            if sty == 'A': rr = r0 if j < heavy - 2 else (r0 + (j - heavy + 3) * step) % t
            elif sty == 'B': rr = (r0 + rng.choice([0, 0, 0, 1, 2]) * step) % t
            else: rr = (r0 + rng.choice([0, 0, 0, 0, step, 2 * step, t // 9 if t >= 9 else 0])) % t
            B.append(crt([0, rr], [q, t]))
        return q * t, B
    raise ValueError(kind)

if __name__ == '__main__':
    kind, n, count, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    rng = random.Random(seed)
    best = (Fr(-1), None); npos = 0
    for it in range(count):
        M, B = make(kind, n, rng)
        assert len(B) == n, (kind, n, len(B))
        xbar, x3, info = t6.check(M, B, rng, kind)
        if xbar > 0: npos += 1
        if xbar > best[0]: best = (xbar, (M, sorted(B), 'x3=' + str(x3), info))
    R = t6.rules
    print('kind %s  n = %d  multisets %d  xbar > 0 in %d  largest xbar = %s = %.6f (bound xbar* = %s = %.6f) at %s' % (
        kind, n, t6.STAT['multisets'], npos, best[0], float(best[0]), R.XBAR.get(n), float(R.XBAR.get(n, 0)), best[1]))
    print('  counts:', t6.STAT)
    for key in sorted(t6.MAXR, key=str):
        r = t6.MAXR[key]
        print('  largest P/bound for (q, rule, no single) = %s: %.4f  (P = %s, bound = %s, sizes %s, R = %s, n = %s)' % (key, float(r[0]), r[1], r[2], r[3], r[4], r[5]))
    print('DONE failures = %d' % t6.STAT['fail'])
