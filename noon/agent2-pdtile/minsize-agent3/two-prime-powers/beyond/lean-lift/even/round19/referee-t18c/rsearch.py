# Referee's search inside one first split (held), by annealing on nine pairs or on eighteen free elements.
# Objective: the number of bad signings (hash screen only while searching; every record is recounted exactly with
# the whole integer vectors, and its parts are held against the columns of the row by rcheck.check).
# usage: rsearch.py SPLIT(a,b,c) MODE(pairs|free) A(power of 3) SECONDS SEED [OBJ(bad|III)] [START(json list)]
import sys, time, json, random
import numpy as np
from rcount import Counter, parts, split3, v3
from rcheck import check

sp = tuple(int(t) for t in sys.argv[1].split(','))
mode = sys.argv[2]
A = int(sys.argv[3])
secs = float(sys.argv[4])
seed = int(sys.argv[5])
obj = sys.argv[6] if len(sys.argv) > 6 else 'bad'
start = json.loads(sys.argv[7]) if len(sys.argv) > 7 else None
rnd = random.Random(seed)
P3 = 3 ** A
n = P3 * 35
fast = Counter(n, seed=seed, exact=False)
slow = Counter(n, seed=seed + 1, exact=True)
# CRT
c3 = (35 * pow(35, -1, P3)) % n
c5 = ((n // 5) * pow(n // 5, -1, 5)) % n
c7 = ((n // 7) * pow(n // 7, -1, 7)) % n


def elem(t):
    return (t[0] * c3 + t[1] * c5 + t[2] * c7) % n


def value(B):
    if obj == 'bad':
        return fast.count(B)
    j0, cls = split3(B, n)
    tot = None
    f0 = fast.bad_at(B, 1)
    for d in fast.divs:
        if j0 is not None and ((obj == 'III' and v3(d) > j0) or (obj == 'II' and v3(d) == j0)):
            a = fast.bad_at(B, d)
            tot = a if tot is None else (tot | a)
    if tot is None:
        return 0
    if obj == 'II':  # all of II, as the columns of (R5), (R6) bound it
        return 2 * int(tot.sum())
    return 2 * int((tot & ~f0).sum())


# state: units (pairs: 9 units of weight 2; free: 18 units), each a triple [r3, r5, r7]; the residue modulo 3 is held
def units_of_split():
    cl = []
    for k, s in enumerate(sp):
        cl += [k] * s
    if mode == 'pairs':
        assert all(s % 2 == 0 for s in sp)
        return cl[::2]
    return cl


cls_of = units_of_split()
U = len(cls_of)


def expand(st):
    B = [elem(t) for t in st]
    return sorted(B + B) if mode == 'pairs' else sorted(B)


def random_state():
    st = []
    for u in range(U):
        r3 = cls_of[u]
        # a random 3-adic tail, biased to few values (deep trees)
        for k in range(1, A):
            r3 += 3 ** k * rnd.choice([0, 0, 1, 2])
        st.append([r3, rnd.randrange(5), rnd.randrange(7)])
    return st


def state_from(B):
    B = sorted(B)
    if mode == 'pairs':
        assert all(B[2 * i] == B[2 * i + 1] for i in range(9))
        B = B[::2]
    st = [[b % P3, b % 5, b % 7] for b in B]
    return st


def move(st):
    st = [t[:] for t in st]
    r = rnd.random()
    u = rnd.randrange(U)
    if r < 0.30:
        st[u][1] = rnd.randrange(5)
    elif r < 0.55:
        st[u][2] = rnd.randrange(7)
    elif r < 0.80:
        k = rnd.randrange(1, A)
        dig = (st[u][0] // 3 ** k) % 3
        st[u][0] += 3 ** k * (rnd.choice([x for x in range(3) if x != dig]) - dig)
    elif r < 0.90:
        w = rnd.randrange(U)
        c = rnd.randrange(1, 3)
        st[u][c] = st[w][c]
    else:
        w = rnd.randrange(U)
        if cls_of[w] == cls_of[u]:
            st[u][0] = st[w][0]
        else:
            st[u][0] = cls_of[u] + (st[w][0] - cls_of[w])
    return st


# cooling: 3338 steps a start for runs of a minute or more (rate 0.9985, as in the first runs); short runs cool
# faster, so that at least one start is cooled to the end (added during the loop over the 37 splits: its first
# splits, up to about (12,6), ran with the slow rate and ended hot)
NSTEPS = max(300, min(3338, int(secs * 60)))
RATE = (2.0 / 300.0) ** (1.0 / NSTEPS)
t0 = time.time()
best = (-1, None)
records = {}
nstart = 0
ncount = 0
while time.time() - t0 < secs:
    nstart += 1
    if start is not None and nstart % 2 == 1:
        st = state_from(start)
        for _ in range(rnd.randrange(0, 4)):
            st = move(st)
    else:
        st = random_state()
    cur = value(expand(st)); ncount += 1
    T = 300.0
    steps = 0
    lbest = (cur, st)
    while T > 2.0 and time.time() - t0 < secs:
        st2 = move(st)
        B2 = expand(st2)
        j2, c2 = split3(B2, n)
        if j2 != 1 or tuple(len(c) for c in c2) != sp:
            continue  # the first split is held (corrected: the first version tested the level only, and a start
            # from a given multiset, whose units are not in the order of the classes, could leave its split)
        v = value(B2); ncount += 1
        if v >= cur or rnd.random() < np.exp((v - cur) / T):
            st, cur = st2, v
            if cur > lbest[0]:
                lbest = (cur, st)
        steps += 1
        T *= RATE
    if lbest[0] > best[0]:
        best = lbest
    records[lbest[0]] = records.get(lbest[0], 0) + 1
    B = expand(lbest[1])
    p = parts(slow, B)
    fails = check(p)
    print('start', nstart, 'steps', steps, 'value', lbest[0], 'exact bad', p['bad'], 'split', p['split'],
          'E', p.get('Eevent'), 'S', p.get('Sprime'), 'IIIout', p['IIIout'], 'Np', p['Nprime'], 'badout', p['badout'],
          'B', B, 'FAILS' if fails else 'ok', fails, flush=True)
    if p['bad'] > 57604:
        print('ABOVE 57604:', p, B, flush=True)
print('split', sp, 'mode', mode, 'modulus', n, 'objective', obj, 'seed', seed, 'starts', nstart, 'counts', ncount,
      'seconds %.0f' % (time.time() - t0))
print('local bests (value: number of starts):', sorted(records.items(), reverse=True)[:12])
B = expand(best[1])
p = parts(slow, B)
print('BEST', p['bad'], 'exact;', p, 'on Z_%d' % n, B)
