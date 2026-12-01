"""R18b, after the reports: Lemma H22 (b+) (the second referee's E1) on multisets of EIGHTEEN elements alone that are
B less a class of four, B one full group (6,6,4,4,2) at level 1 of 5: classes modulo 5 of sizes (6,6,4,2), one class
missed; a second level of 5 inside the two classes of six, laid (as the proof asks) so that the union of the large
3-class with a small one holds a full group (1^5) in each class of six.  My own builder (the idea of the lay is the
second referee's hosttest.py, which I read; no code of it is used).  Z and Y from the definition (lib22.z_of).
ASSERTED: |Y(C)| <= 0, 24, 22, 32 in the rows (6,6,6), (8,6,4), (10,4,4), (14,2,2); |Z(C)| <= 8432 in every row;
and the weaker numbers of Lemma H22 (b) and Lemma W22 (84 in the row (10,4,4); the bases).
usage: test_host.py SEED SECONDS"""
import sys, time, random
from collections import Counter
import numpy as np
import lib22

SEED, SECS = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(SEED); T0 = time.time()
STAT = Counter(); MAXV = {}; FAILS = 0
ROWS = [(10, 4, 4), (8, 6, 4), (14, 2, 2), (6, 6, 6)]
CAPY = {(6, 6, 6): 0, (8, 6, 4): 24, (10, 4, 4): 22, (14, 2, 2): 32}
BASE = {(6, 6, 6): 8432, (8, 6, 4): 8400, (10, 4, 4): 8400, (14, 2, 2): 8390}


def check(cond, name, info):
    global FAILS
    STAT['asserted ' + name] += 1
    if not cond:
        FAILS += 1
        print('FAIL %s %s' % (name, info), flush=True)


def mx(k, v):
    if k not in MAXV or v > MAXV[k]:
        MAXV[k] = v


def crt(res, mods):
    n = 1
    for m in mods:
        n *= m
    x = 0
    for r, m in zip(res, mods):
        M = n // m
        x += r * M * pow(M, -1, m)
    return x % n, n


def lay(row):
    """list of (3-class, residue modulo 25) for the eighteen elements"""
    p5 = rng.sample(range(5), 4)            # residues modulo 5 of c, c', d, t; the fifth is missed
    out = []
    if row != (6, 6, 6) and rng.random() < 0.75:
        for c5 in p5[:2]:
            digs = rng.sample(range(5), 5)
            for dg in digs[:4]:
                out.append((0, c5 + 5 * dg))
            for t in (1, 2):
                out.append((t, c5 + 5 * (digs[4] if rng.random() < 0.85 else rng.randrange(5))))
        room = [row[0] - 8, row[1] - 2, row[2] - 2]
        prs = [(p5[2], rng.randrange(5)), (p5[2], rng.randrange(5)), (p5[3], rng.randrange(5))]
        if rng.random() < 0.6:
            prs = [(p5[2], 0), (p5[2], 0), (p5[3], 0)]
        rng.shuffle(prs)
        for c5, dg in prs:
            cand = [t for t in range(3) if room[t] >= 2]
            t = rng.choice(cand)
            room[t] -= 2
            out += [(t, c5 + 5 * dg)] * 2
        assert room == [0, 0, 0]
        return out, 'designed'
    el = []
    for c5, size in zip(p5, (6, 6, 4, 2)):
        if size == 6 and rng.random() < 0.7:
            digs = [0, 1, 2, 3, 4, rng.randrange(5)]
        else:
            dd = rng.randrange(5)
            digs = [dd] * size if rng.random() < 0.6 else [rng.randrange(5) for _ in range(size)]
        el += [c5 + 5 * dg for dg in digs]
    rng.shuffle(el)
    k = 0
    for t, size in enumerate(row):
        for _ in range(size):
            out.append((t, el[k]))
            k += 1
    return out, 'random'


while time.time() - T0 < SECS:
    row = rng.choice(ROWS)
    des, kind = lay(row)
    use7 = rng.random() < 0.5
    perm3 = rng.sample(range(3), 3)
    C = []
    r7c = rng.randrange(7)
    for t, r25 in des:
        r9 = perm3[t] + 3 * (rng.randrange(3) if rng.random() < 0.3 else 0)
        if use7:
            x, n = crt([r9, r25, r7c if rng.random() < 0.8 else rng.randrange(7)], [9, 25, 7])
        else:
            x, n = crt([r9, r25], [9, 25])
        C.append(x)
    j1, parts = lib22.split3(C, n)
    split = tuple(len(p) for p in parts)
    if j1 != 1 or split != row:
        STAT['skipped'] += 1
        continue
    c5 = tuple(sorted(Counter(c % 5 for c in C).values(), reverse=True))
    assert c5 == (6, 6, 4, 2)
    Z, byj, setsC, F0C, badC = lib22.z_of(C, n)
    zc = int(Z.sum())
    yc = 0
    if j1 in byj:
        ar = np.flatnonzero(byj[j1])
        s0 = lib22.ssum(ar, parts[0]); s1 = lib22.ssum(ar, parts[1]); s2 = lib22.ssum(ar, parts[2])
        yc = int((~((s0 == s1) & (s1 == s2))).sum())
    info = (n, C)
    check(yc <= CAPY[row], 'H22 (b+) |Y(C)| <= 0, 24, 22, 32 by row', (info, row, yc))
    check(zc <= 8432, 'H22 (b+) |Z(C)| <= 8432', (info, row, zc))
    check(zc - yc <= BASE[row], 'W22 |Z minus Y| <= base of the row', (info, row, zc, yc))
    if row == (10, 4, 4):
        check(yc <= 84, 'H22 (b) |Y(C)| <= 84 in the row (10,4,4)', (info, yc))
    STAT['multisets'] += 1
    STAT['multisets %s, %s' % (kind, row)] += 1
    if yc:
        STAT['[number] multisets with Y not empty, row %s' % (row,)] += 1
    mx('Y(C) in the row %s (at most %d)' % (row, CAPY[row]), yc)
    mx('Z(C) in the row %s (at most 8432)' % (row,), zc)
print('SUMMARY host seed %d seconds %d: multisets %d, failures of asserted clauses %d' % (SEED, time.time() - T0, STAT['multisets'], FAILS))
for k in sorted(STAT):
    print('STAT %s: %d' % (k, STAT[k]))
for k in sorted(MAXV):
    print('MAX %s: %d' % (k, MAXV[k]))
