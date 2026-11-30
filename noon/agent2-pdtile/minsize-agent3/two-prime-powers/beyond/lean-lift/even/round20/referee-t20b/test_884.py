# Referee's test of its own claims for the row (8,8,4) (section E of the report), exact counts from the definition:
#   |III \ F_0| <= 4512 = 6 * 752;  under H (B one full group (4,4,4,4,4) at a level of 5): |S'| <= 1056;
#   bad outside F_0 <= 34402.     usage: test_884.py SEED SECONDS
import sys, time, random
import exactlib as X
import buildcls as G

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
E884 = 26656

def tmpl8(depth, rng):
    r = rng.random()
    a = rng.randrange(depth)
    if r < 0.45:
        return [0] * 4 + [3 ** a] * 2 + [2 * 3 ** a] * 2
    if r < 0.6:
        bq = rng.randrange(depth)
        six = [0, 0, 3 ** bq, 3 ** bq, 2 * 3 ** bq, 2 * 3 ** bq] if bq > a else [0] * 6
        return six + [3 ** a] * 2
    if r < 0.7:
        return [0] * 8
    half = G.tree(4, 0, depth, rng)
    return [t for t in half for _ in (0, 1)]

def tmpl4(depth, rng):
    r = rng.random()
    if r < 0.6:
        return [0] * 4
    a = rng.randrange(depth)
    return [0, 0, 3 ** a, 3 ** a]

def heavy5(rng, by_pairs):
    if by_pairs:
        res = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
        rng.shuffle(res)
        return [r for r in res for _ in (0, 1)]
    res = [k for k in range(5) for _ in range(4)]
    rng.shuffle(res)
    return res

def seven(rng):
    r = rng.random()
    if r < 0.5:
        res = [0, 0, 1, 1, 2, 2, 3, 4, 5, 6]
        rng.shuffle(res)
        return [x for x in res for _ in (0, 1)]
    if r < 0.7:
        return [0] * 20
    pal = rng.sample(range(7), rng.choice([2, 3, 7]))
    res = [rng.choice(pal) for _ in range(10)]
    return [x for x in res for _ in (0, 1)]

def isH(B, n):
    # one full group (4,4,4,4,4) at a level of 5
    i = 1
    while n % 5 ** i == 0:
        if len({b % 5 ** (i - 1) for b in B}) == 1:
            cl = {}
            for b in B:
                cl[b % 5 ** i] = cl.get(b % 5 ** i, 0) + 1
            if sorted(cl.values()) == [4, 4, 4, 4, 4]:
                return True
        i += 1
    return False

def build(ts, r5, r7, depth):
    B = []
    p3 = 3 ** (depth + 1)
    for k in range(20):
        c = 0 if k < 8 else (1 if k < 16 else 2)
        B.append(G.crt(c + 3 * ts[k], r5[k], r7[k], p3, True, True))
    return B, p3 * 35

stat = {'n': 0, 'H': 0, 'maxIII': -1, 'maxout': -1, 'maxS_H': -1, 'maxS_notH': -1, 'maxSN': -1, 'maxN_notH': -1}
where = {}
def check(B, n):
    a = X.analyse(B, n)
    if a['split'] != (8, 8, 4) or a['j0'] != 1:
        return None
    stat['n'] += 1
    S = a['IIout'] - E884
    assert S >= 0, (a, B, n)
    h = isH(B, n)
    assert a['IIIout'] <= 4512, ('III ABOVE 4512', a, n, B)
    assert a['out'] <= 34402, ('ROW ABOVE 34402', a, n, B)
    assert a['Np'] <= 2178, ('N ABOVE 2178', a, n, B)
    if h:
        stat['H'] += 1
        assert S <= 1056, ('S ABOVE 1056 UNDER H', a, n, B)
    else:
        assert a['Np'] <= 2076, ('N ABOVE 2076 OUTSIDE H', a, n, B)
    for key, v in (('maxIII', a['IIIout']), ('maxout', a['out']), ('maxS_H' if h else 'maxS_notH', S), ('maxSN', S + a['Np']),
                   ('maxN_notH', -1 if h else a['Np'])):
        if v > stat[key]:
            stat[key] = v
            where[key] = (n, list(B), a)
    if a['bad'] > 219190:
        print('ABOVE 219190:', a, n, B, flush=True)
    return a

nstart = 0
while time.time() - t0 < secs:
    depth = rng.choice([1, 2, 2, 3])
    ts = tmpl8(depth, rng) + tmpl8(depth, rng) + tmpl4(depth, rng)
    if rng.random() < 0.3:
        ts = [0] * 20            # level 1 only: the search is then for S' + N'
    r5 = heavy5(rng, rng.random() < 0.7) if rng.random() < 0.8 else [rng.randrange(5) for _ in range(20)]
    r7 = seven(rng)
    B, n = build(ts, r5, r7, depth)
    a = check(B, n)
    nstart += 1
    if a is None:
        continue
    target = rng.choice(['out', 'S', 'SN'])
    f = (lambda a: a['out']) if target == 'out' else ((lambda a: a['IIout']) if target == 'S' else (lambda a: a['IIout'] + a['Np']))
    for step in range(25):
        if time.time() - t0 > secs:
            break
        ts2, r52, r72 = list(ts), list(r5), list(r7)
        m = rng.random()
        i, j = rng.sample(range(20), 2)
        if m < 0.35:
            r52[i], r52[j] = r52[j], r52[i]
        elif m < 0.5:
            # swap the residues of two pairs (elements 2k, 2k+1)
            p, q = rng.sample(range(10), 2)
            for arr in (r52,):
                arr[2 * p], arr[2 * p + 1], arr[2 * q], arr[2 * q + 1] = arr[2 * q], arr[2 * q + 1], arr[2 * p], arr[2 * p + 1]
        elif m < 0.7:
            r72[i], r72[j] = r72[j], r72[i]
        elif m < 0.8:
            r72[i] = rng.randrange(7)
        elif m < 0.9:
            r52[i] = rng.randrange(5)
        else:
            lv = rng.randrange(depth)
            dg = (ts2[i] // 3 ** lv) % 3
            ts2[i] += (rng.choice([x for x in range(3) if x != dg]) - dg) * 3 ** lv
        B2, n2 = build(ts2, r52, r72, depth)
        a2 = check(B2, n2)
        if a2 is not None and f(a2) >= f(a):
            ts, r5, r7, a = ts2, r52, r72, a2
print('row (8,8,4), seed %d: %d starts, %d multisets counted exactly (2^20 signings, all divisors) in %d seconds, %d of them under H; NO ASSERTION FAILED'
      % (seed, nstart, stat['n'], time.time() - t0, stat['H']))
print('   largest |III \\ F_0| %d (claimed bound 4512); largest bad outside F_0 %d (claimed 34402; 34434 is the number to reach)' % (stat['maxIII'], stat['maxout']))
print('   largest |S\'| under H %d (claimed 1056); outside H %d (rule 1120); largest |S\'| + |N\'| %d; largest |N\'| outside H %d (Lemma N20 (c): 2076)'
      % (stat['maxS_H'], stat['maxS_notH'], stat['maxSN'], stat['maxN_notH']))
for k in ('maxout', 'maxS_H', 'maxSN', 'maxIII'):
    print('   ', k, where.get(k))
