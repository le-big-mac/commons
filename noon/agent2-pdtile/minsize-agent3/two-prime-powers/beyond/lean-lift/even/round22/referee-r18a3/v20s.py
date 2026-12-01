# Referee, second look: Remark V20' (twenty elements in one group of 5 with classes (5,4,4,4,3) or (6,4,4,3,3)):
#   if some signing of N'(A) lies outside E(A), then E(A) is empty and |N'(A)| <= 12; otherwise N'(A) = E(A); so |N'(A)| <= 128.
# Exact counts over all signings and all divisors (cnt22.bad_at); built starts and a search that pushes both sets up.
# usage: v20s.py SECONDS SEED Q7 QS...     modulus 5 * Q7 * prod QS   (Q7 = 7 or 49)
import sys, time, random
import numpy as np
import cnt22 as L

secs = float(sys.argv[1])
rng = random.Random(int(sys.argv[2]))
Q7 = int(sys.argv[3])
QS = [int(x) for x in sys.argv[4:]]
mods = [5, Q7] + QS
n = 1
for m in mods:
    n *= m
coef = []
for mm in mods:
    o = n // mm
    coef.append(o * pow(o, -1, mm) % n)
divs = [d for d in L.divisors(n) if d > 1]


def elems(st):
    return [sum(c * r for c, r in zip(coef, row)) % n for row in st]


def count(A):
    F0 = L.bad_at(A, 1, 10)
    N = np.zeros_like(F0)
    E = np.zeros_like(F0)
    for d in divs:
        b = L.bad_at(A, d, 10)
        N |= b
        if d % 5:
            E |= b
    N &= ~F0
    E &= ~F0
    return int(N.sum()), int(E.sum()), int((N & ~E).sum())


LISTS = [(5, 4, 4, 4, 3), (6, 4, 4, 3, 3)]


def start():
    lst = rng.choice(LISTS)
    r5 = [c for c, s in enumerate(lst) for _ in range(s)]
    st = [[r5[t]] + [0] * (len(mods) - 1) for t in range(20)]
    kind = rng.random()
    cls = [[t for t in range(20) if r5[t] == c] for c in range(5)]
    threes = [c for c in cls if len(c) == 3]
    fours = [c for c in cls if len(c) == 4]
    big = [c for c in cls if len(c) >= 5][0]
    R = rng.sample(range(7), 3)
    Rc = [r for r in range(7) if r not in R]
    lift = rng.randrange(7) if Q7 == 49 else 0

    def put(t, r, hi=None):
        if Q7 == 49:
            st[t][1] = lift + 7 * r if hi is None else hi
        else:
            st[t][1] = r
    if kind < 0.45:
        # the structure of the proof's case k = i: a class of three with a class of four is (1^7)
        for c in threes:
            for t, r in zip(c, R):
                put(t, r)
        for c in fours:
            for t, r in zip(c, Rc):
                put(t, r)
        if len(big) == 6:
            rho = rng.randrange(7)
            for t, r in zip(big, Rc + [rho, rho]):
                put(t, r) if rng.random() < 0.9 or Q7 == 7 else put(t, r, rng.randrange(49))
        else:
            # five elements: sum 3t on them; several shapes
            rho = rng.randrange(7)
            shape = rng.choice([R + [rho, rho], R + [rho, rho], R + [rng.randrange(7), rng.randrange(7)], Rc + [rng.randrange(7)]])
            for t, r in zip(big, shape):
                put(t, r) if rng.random() < 0.9 or Q7 == 7 else put(t, r, rng.randrange(49))
    elif kind < 0.8:
        # a full group of 7 with even sizes, dealt at random against the classes of 5
        sizes = rng.choice([(4, 4, 4, 2, 2, 2, 2), (6, 4, 2, 2, 2, 2, 2), (4, 4, 4, 4, 2, 2, 0), (8, 2, 2, 2, 2, 2, 2), (6, 6, 2, 2, 2, 2, 0)])
        res = [c for c, s in enumerate(sizes) for _ in range(s)]
        rng.shuffle(res)
        for t in range(20):
            put(t, res[t])
    else:
        for t in range(20):
            st[t][1] = rng.randrange(Q7)
    for qi, q in enumerate(QS):
        mode = rng.random()
        base = [rng.randrange(q) for _ in range(20)]
        for t in range(20):
            if mode < 0.4:
                st[t][2 + qi] = 0
            elif mode < 0.7:
                st[t][2 + qi] = base[t // 2]
            else:
                st[t][2 + qi] = base[t] if rng.random() < 0.5 else 0
    return st


def mutate(st):
    new = [row[:] for row in st]
    t = rng.randrange(20)
    j = rng.randrange(1, len(mods))
    if rng.random() < 0.5:
        new[t][j] = rng.randrange(mods[j])
    else:
        new[t][j] = new[rng.randrange(20)][j]
    return new


def score(c):
    N, E, X = c
    return N + (5 * min(E, 40) + 5 * X if X > 0 else 0)


t0 = time.time()
num = 0
fails = 0
mxN = 0
mxX = 0
both = 0
withX = 0
best = None
while time.time() - t0 < secs:
    st = start()
    cur = count(elems(st))
    curs = score(cur)
    it = 0
    while time.time() - t0 < secs and it < 25:
        it += 1
        num += 1
        N, E, X = cur
        if N > mxN:
            mxN = N
            best = (cur, elems(st))
        mxX = max(mxX, X)
        if X > 0:
            withX += 1
            if E > 0:
                both += 1
        if N > 128 or (X > 0 and (E > 0 or N > 12)):
            fails += 1
            print('FAILURE of Remark V20\':', cur, elems(st), 'n', n, flush=True)
        new = mutate(st)
        c = count(elems(new))
        s = score(c)
        if s >= curs - rng.expovariate(1 / 3.0):
            st, cur, curs = new, c, s
print('done: n', n, 'multisets counted', num, 'failures', fails, 'largest |N\'(A)|', mxN, 'largest |N\'(A) minus E(A)|', mxX,
      'multisets with a signing of N\' outside E:', withX, 'of them with E not empty:', both, 'seconds', round(time.time() - t0))
print('   the multiset with the largest |N\'|: (N\', E, outside E) =', best)
