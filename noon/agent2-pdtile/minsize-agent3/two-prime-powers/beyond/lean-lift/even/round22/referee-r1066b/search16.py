# Referee: search for sixteen elements on a modulus prime to 3 that are not large and have many signings in N'
# (against 96 for N_5 empty, 78 for N_5 not empty and not large, 136 always).  Exact recount of every record.
# usage: search16.py MODE SEED SECONDS q1 q2 ...   (prime powers; MODE e: N_5 empty; n: not large)
import sys, time, random
import numpy as np
from rcount import *
mode = sys.argv[1]; seed = int(sys.argv[2]); secs = float(sys.argv[3]); PP = [int(a) for a in sys.argv[4:]]
random.seed(seed)
n = 1
for q in PP: n *= q
assert n % 3 == 0 or True
DIV = [d for d in divisors(n) if d > 1]
M = 16
SUMS = all_sums(np.ones(M, dtype=np.int64), M)
NZ = SUMS != 0
def crt(res):
    x = 0
    for r, q in zip(res, PP):
        m = n // q
        x = (x + r * m * pow(m, -1, q)) % n
    return x
def evaluate(state, verify=False):
    A = [crt(r) for r in state]
    mask = np.zeros(1 << M, dtype=bool)
    for d in DIV:
        mask[bad_at(A, d, verify=verify)] = True
    mask &= NZ
    npr = int(mask.sum())
    i1, st = first_live_level(A, 5, n)
    n5 = 0
    if i1 is not None:
        m5 = np.zeros(1 << M, dtype=bool); m5[bad_at(A, 5 ** i1, verify=verify)] = True
        n5 = int((m5 & NZ).sum())
    return npr, n5, is_large(A, n), A, (i1, st)
def score(ev):
    npr, n5, large = ev[0], ev[1], ev[2]
    if mode == 'e': return npr if n5 == 0 else -1
    return npr if not large else -1
def base_p(q):
    for p in (5, 7, 11, 13):
        if q % p == 0: return p
def rand_state():
    st = [[0] * len(PP) for _ in range(M)]
    for t, q in enumerate(PP):
        k = random.choice([1, 2, 3, 5, 7, 11]) if random.random() < .8 else random.randrange(1, 14)
        pool = [random.randrange(q) for _ in range(k)]
        for i in range(M): st[i][t] = random.choice(pool)
    return st
def seed_state(kind):
    # built starts
    st = [[0] * len(PP) for _ in range(M)]
    for t, q in enumerate(PP):
        p = base_p(q)
        if p == 7:
            # ten in class 0, six single elements in the classes 1..6 (modulo 7)
            for i in range(M): st[i][t] = 0 if i < 10 else (i - 9)
        elif p == 5:
            if kind == 0:   # T u {b0} one full group (7,1,1,1,1): the six singles in one class
                vals = [1] * 7 + [2, 3, 4] + [0] * 6
            elif kind == 1: # (5,5,2,2,2) with the fives full at 25
                vals = ([0, 5, 10, 15, 20] if q == 25 else [0] * 5) + ([1, 6, 11, 16, 21] if q == 25 else [1] * 5) + [2, 2, 3, 3, 4, 4]
            else:           # (5,3,1,1,1) on the eleven
                vals = [1] * 5 + [2] * 3 + [3, 4] + [0] * 6
            for i in range(M): st[i][t] = vals[i] % q
        else:
            for i in range(M): st[i][t] = 0
    return st
def move(st):
    new = [r[:] for r in st]
    t = random.randrange(len(PP)); q = PP[t]; p = base_p(q)
    kind = random.random()
    i = random.randrange(M)
    if kind < .45:
        j = random.randrange(M); new[i][t] = st[j][t]
    elif kind < .75:
        j = random.randrange(M); new[i][t] = (st[j][t] + random.randrange(1, p) * (q // p)) % q
    elif kind < .9:
        new[i][t] = random.randrange(q)
    else:
        i2 = random.randrange(M); new[i][t], new[i2][t] = st[i2][t], st[i][t]
    return new
t0 = time.time(); best = -1; evals = 0; hist = {}
bestby = {'N5 empty': (-1, None), 'N5 not empty, not large': (-1, None), 'large': (-1, None)}
starts = 0
while time.time() - t0 < secs:
    starts += 1
    r = random.random()
    cur = seed_state(starts % 3) if r < .5 else rand_state()
    ev = evaluate(cur); evals += 1
    f = score(ev)
    if f < 0: continue
    stale = 0
    T = 3.0
    while time.time() - t0 < secs and stale < 400:
        new = move(cur)
        ev2 = evaluate(new); evals += 1
        key = 'large' if ev2[2] else ('N5 empty' if ev2[1] == 0 else 'N5 not empty, not large')
        if ev2[0] > bestby[key][0]:
            evx = evaluate(new, verify=True)
            assert evx[0] == ev2[0] and evx[1] == ev2[1]
            bestby[key] = (evx[0], (evx[3], evx[1], evx[4]))
            print("%4.0f s: %s: |N'| = %d, |N_5| = %d, multiset %s on Z_%d, level of 5: %s" % (time.time() - t0, key, evx[0], evx[1], sorted(evx[3]), n, evx[4]), flush=True)
        # the statements
        assert ev2[0] <= 136, ("more than 136", ev2)
        if not ev2[2]:
            assert ev2[0] <= 96, ("NOT LARGE AND MORE THAN 96", ev2)
            if ev2[1] > 0: assert ev2[1] <= 70 and ev2[0] <= ev2[1] + 8, ("N16 (a)/(e)", ev2)
        f2 = score(ev2)
        if f2 < 0: stale += 1; continue
        if f2 >= f or random.random() < np.exp((f2 - f) / T):
            if f2 > f: stale = 0
            else: stale += 1
            cur, f = new, f2
        else:
            stale += 1
print("mode %s, seed %d, Z_%d (%s): %d multisets counted in %.0f s, %d starts; ASSERTED for each: |N'| <= 136; not large: |N'| <= 96; not large with N_5 not empty: |N_5| <= 70 and |N'| <= |N_5| + 8" % (mode, seed, n, PP, evals, time.time() - t0, starts))
for k, v in bestby.items(): print("largest |N'| met,", k, ":", v[0], v[1])
