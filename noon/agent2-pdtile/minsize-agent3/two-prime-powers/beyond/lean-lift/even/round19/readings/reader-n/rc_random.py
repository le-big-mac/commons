"""Item 2 of the brief, "try to break it" beyond the lists: multisets with the structures (17,1,1), (15,1^4), (13,1^6) at
3, 5, 7 on twelve different single elements, and at 11, 13, 17 one class of nine, seven, three with single elements, where
the three large classes are drawn at random (with chance 1/2 each the classes of 11 and of 13 are made to contain S_3 and
S_5; otherwise they are any nine and any seven elements).  For each: the count on Z_255255 from the definition (rc_lib,
exact), the least overlap with a twist (transform), so the largest lift to Z_510510: 2*count - least; lifts above 131000
are counted from the definition too.   usage: rc_random.py SEED SECONDS"""
import sys, time, random, json
import numpy as np
import rc_lib as L
import rc_kinds as K

M = 19
seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
n = 255255
best = 0
while time.time() - t0 < secs:
    U, S5 = K.U, K.S5
    rest = list(range(6, 19))
    if rng.random() < 0.5:
        T11 = U + S5 + rng.sample(rest, 3)
    else:
        T11 = rng.sample(range(M), 9)
    if rng.random() < 0.5:
        T13 = U + S5 + rng.sample(rest, 1)
    else:
        T13 = rng.sample(range(M), 7)
    T17 = rng.sample(range(M), 3)
    res, mods = [], [3, 5, 7, 11, 13, 17]
    for p, big in ((3, [j for j in range(M) if j not in U]), (5, [j for j in range(M) if j not in S5]),
                   (7, [j for j in range(M) if j not in K.S7]), (11, T11), (13, T13), (17, T17)):
        others = [j for j in range(M) if j not in big]
        perm = list(range(1, p))
        rng.shuffle(perm)
        r = [0] * M
        for j, v in zip(others, perm):
            r[j] = v
        res.append(r)
    B = [K.crt([r[j] for r in res], mods)[0] for j in range(M)]
    mask, per = L.bad_mask(B, n)
    cnt = int(mask.sum())
    v5 = set(U + S5) <= set(T11)
    v6 = set(U + S5) <= set(T13)
    rec = {'T11': sorted(T11), 'T13': sorted(T13), 'T17': sorted(T17), 'v': v5, 'vi': v6, 'count': cnt}
    if 2 * cnt > 131008:
        ov = L.overlaps(mask)
        ov[0] = ov[K.ALL1] = 1 << 40
        least = int(ov.min())
        rec['least'] = least
        rec['top'] = 2 * cnt - least
        best = max(best, rec['top'])
        if rec['top'] > 131000:
            t = int(np.argmin(ov))
            B2 = K.lift(B, n, t)
            m2, p2 = L.bad_mask(B2, 2 * n)
            rec['lift'] = B2
            rec['liftcount'] = int(m2.sum())
    print(json.dumps(rec))
    sys.stdout.flush()
print('END: the largest 2*count - least overlap met: %d; %.0f s' % (best, time.time() - t0))
