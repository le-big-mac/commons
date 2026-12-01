# Referee: second search for sixteen elements that are not large with many signings in N' (N_5 empty: against 96 and 100).
# Built starts with the structures that carry the terms of 16 + 70 + 8 + 2; the residues at the primes of the start are kept
# for the first half of each climb (only the other primes move), then all move.  Every multiset counted goes through the
# assertions; every record is recounted with the full verification.
# usage: search16b.py SEED SECONDS q1 q2 ...
import sys, time, random
import numpy as np
from rcount import *
seed = int(sys.argv[1]); secs = float(sys.argv[2]); PP = [int(a) for a in sys.argv[3:]]
random.seed(seed)
n = 1
for q in PP: n *= q
DIV = [d for d in divisors(n) if d > 1]
M = 16
SUMS = all_sums(np.ones(M, dtype=np.int64), M); NZ = SUMS != 0
def crt(res):
    x = 0
    for r, q in zip(res, PP):
        m = n // q
        x = (x + r * m * pow(m, -1, q)) % n
    return x
def evaluate(state, verify=False):
    A = [crt(r) for r in state]
    mask = np.zeros(1 << M, dtype=bool)
    for d in DIV: mask[bad_at(A, d, verify=verify)] = True
    mask &= NZ
    i1, st = first_live_level(A, 5, n)
    n5 = 0
    if i1 is not None:
        m5 = np.zeros(1 << M, dtype=bool); m5[bad_at(A, 5 ** i1, verify=verify)] = True
        n5 = int((m5 & NZ).sum())
    return int(mask.sum()), n5, is_large(A, n), A, (i1, st)
def base_p(q):
    for p in (5, 7, 11, 13):
        if q % p == 0: return p
SEEDS = {
 # name: {prime: residues of the sixteen elements}
 'N7x 70, (10,1^6) at 7, the eleven (7,1,1,1,1) at 5': {5: [1] * 7 + [2, 3, 4] + [0] * 6, 7: [0] * 10 + [1, 2, 3, 4, 5, 6]},
 'N7x 70, (7,4,1^5) at 7': {7: [0] * 7 + [1] * 4 + [2, 3, 4, 5, 6], 5: [1, 1, 1, 1, 2, 3, 4] + [0, 0, 0, 0] + [0] * 5},
 'E5 16, (5,5,2,2,2) with the fives full at 25': {5: 'e5'},
 'N7x 60, (8,3,1^5) at 7': {7: [0] * 8 + [1] * 3 + [2, 3, 4, 5, 6], 5: [1, 1, 1, 1, 1, 2, 3, 4] + [1, 1, 2] + [0] * 5},
 'N11 8, (6,1^10) at 11': {11: [0] * 6 + list(range(1, 11)), 5: [1, 1, 1, 2, 3, 4] + [0] * 10, 7: [1, 2, 3, 4, 5, 6] + [0] * 10},
 'two odd groups (7,1,1,1,1), (1^5) at 25 (N_5 = 70; not large)': {5: 'odd'},
}
def seed_state(name):
    spec = SEEDS[name]
    st = [[0] * len(PP) for _ in range(M)]
    frozen = set()
    for t, q in enumerate(PP):
        p = base_p(q)
        if p in spec:
            v = spec[p]
            if v == 'e5': v = ([0, 5, 10, 15, 20, 1, 6, 11, 16, 21] if q == 25 else [0] * 5 + [1] * 5) + [2, 2, 3, 3, 4, 4]
            if v == 'odd': v = ([0] * 7 + [5, 10, 15, 20] + [1, 6, 11, 16, 21]) if q == 25 else [0] * 11 + [1] * 5
            perm = list(range(M))
            for i in range(M): st[i][t] = v[i] % q
            frozen.add(t)
        else:
            k = random.choice([1, 1, 2, 3])
            pool = [random.randrange(q) for _ in range(k)]
            for i in range(M): st[i][t] = random.choice(pool)
    return st, frozen
def move(st, frozen):
    new = [r[:] for r in st]
    free = [t for t in range(len(PP)) if t not in frozen]
    if not free: free = list(range(len(PP)))
    t = random.choice(free); q = PP[t]; p = base_p(q)
    kind = random.random(); i = random.randrange(M)
    if kind < .45:
        j = random.randrange(M); new[i][t] = st[j][t]
    elif kind < .75:
        j = random.randrange(M); new[i][t] = (st[j][t] + random.randrange(1, p) * (q // p)) % q
    elif kind < .9:
        new[i][t] = random.randrange(q)
    else:
        i2 = random.randrange(M); new[i][t], new[i2][t] = st[i2][t], st[i][t]
    return new
t0 = time.time(); evals = 0; starts = 0; diffmax = -1
bestby = {'N5 empty': (-1, None), 'N5 not empty, not large': (-1, None), 'large': (-1, None)}
names = list(SEEDS)
def look(ev2, state):
    global evals
    evals += 1
    key = 'large' if ev2[2] else ('N5 empty' if ev2[1] == 0 else 'N5 not empty, not large')
    if ev2[0] > bestby[key][0]:
        evx = evaluate(state, verify=True)
        if evx[0] == ev2[0] and evx[1] == ev2[1]:
            bestby[key] = (evx[0], (evx[3], evx[1], evx[4]))
            print("%4.0f s: %s: |N'| = %d, |N_5| = %d, %s on Z_%d, level of 5: %s" % (time.time() - t0, key, evx[0], evx[1], sorted(evx[3]), n, evx[4]), flush=True)
        ev2 = evx
    assert ev2[0] <= 136, ("more than 136", ev2)
    if not ev2[2]:
        if ev2[0] > 96:
            evx = evaluate(state, verify=True)
            assert evx[0] <= 96, ("NOT LARGE AND MORE THAN 96", evx)
            ev2 = evx
        if ev2[1] > 0: assert ev2[1] <= 70 and ev2[0] <= ev2[1] + 8, ("N16 (a)/(e)", ev2)
    if ev2[1] > 0 and ev2[0] > ev2[1] + 8:
        evx = evaluate(state, verify=True)
        assert evx[0] <= evx[1] + 8, ("N_5 NOT EMPTY AND MORE THAN 8 OUTSIDE IT", evx)
    if ev2[1] > 0:
        global diffmax
        diffmax = max(diffmax, ev2[0] - ev2[1])
    return ev2
while time.time() - t0 < secs:
    name = names[starts % len(names)]; starts += 1
    cur, frozen = seed_state(name)
    ev = look(evaluate(cur), cur)
    f = ev[0] if not ev[2] else -1
    if starts <= len(names): print("start '%s': |N'| = %d, |N_5| = %d, large: %s" % (name, ev[0], ev[1], ev[2]), flush=True)
    steps = 0; stale = 0
    while time.time() - t0 < secs and stale < 500:
        steps += 1
        fr = frozen if steps < 600 else set()
        new = move(cur, fr)
        ev2 = look(evaluate(new), new)
        f2 = ev2[0] if not ev2[2] else -1
        if f2 < 0: stale += 1; continue
        if f2 >= f or random.random() < np.exp((f2 - f) / 2.0):
            stale = 0 if f2 > f else stale + 1
            cur, f = new, f2
        else: stale += 1
print("seed %d, Z_%d (%s): %d multisets of sixteen elements counted in %.0f s, %d starts; ASSERTED for each: |N'| <= 136; not large: |N'| <= 96; not large with N_5 not empty: |N_5| <= 70 and |N'| <= |N_5| + 8" % (seed, n, PP, evals, time.time() - t0, starts))
for k, v in bestby.items(): print("largest |N'| met,", k, ":", v[0], v[1])
print("ASSERTED for every multiset with N_5 not empty (large or not): |N'| <= |N_5| + 8; the largest |N'| - |N_5| met:", diffmax)
