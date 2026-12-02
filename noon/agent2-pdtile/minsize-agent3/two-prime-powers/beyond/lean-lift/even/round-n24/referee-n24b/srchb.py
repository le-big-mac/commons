# Referee n24b: searches with exact counts (cntb.py), single elements moved.
# usage: srchb.py heavy LISTINDEX SECONDS SEED START      (the list at 5 is kept; residues modulo 7 and 11 move)
#        srchb.py nh SECONDS SEED START                    (every residue moves; a heavy multiset is rejected)
import random, sys, time, math
import numpy as np
import cntb, buildb

MODS = [25, 7, 11]
N = 25 * 7 * 11

def value(res):
    B, n = buildb.combine(res, MODS)
    return B, n

def is_heavy(r25):
    first = [r % 5 for r in r25]
    c1 = {}
    for f in first:
        c1[f] = c1.get(f, 0) + 1
    if len(c1) == 5:
        return all(v % 2 == 0 for v in c1.values())
    if len(c1) == 1:
        c2 = {}
        for r in r25:
            c2[r] = c2.get(r, 0) + 1
        return len(c2) == 5 and all(v % 2 == 0 for v in c2.values())
    return False

def struct5(r25):
    first = [r % 5 for r in r25]
    c1 = {}
    for f in first:
        c1.setdefault(f, []).append(0)
    lvl1 = sorted((len(v) for v in c1.values()), reverse=True)
    lv2 = []
    for f in sorted(c1, key=lambda f: -len(c1[f])):
        c2 = {}
        for r in r25:
            if r % 5 == f:
                c2[r] = c2.get(r, 0) + 1
        lv2.append(tuple(sorted(c2.values(), reverse=True)))
    return tuple(lvl1), tuple(lv2)

def sizes(rl):
    c = {}
    for r in rl:
        c[r] = c.get(r, 0) + 1
    return tuple(sorted(c.values(), reverse=True))

def anneal(res, movable, seconds, rng, heavy_wanted, t0=400.0, t1=10.0, tag=''):
    """res: list of residue lists (one per modulus in MODS); movable: indices of the moduli whose residues move;
    heavy_wanted: True (keep heavy: the list at 5 does not move) or False (reject heavy multisets)"""
    def score(rs):
        if not heavy_wanted and is_heavy(rs[0]):
            return -1, None
        B, n = buildb.combine(rs, MODS)
        r = cntb.analyse(B, n)
        return r['Nprime'], B
    cur = [list(x) for x in res]
    cv, cB = score(cur)
    best, bestB, bestres = cv, cB, [list(x) for x in cur]
    start = time.time()
    counts = 1
    while time.time() - start < seconds:
        frac = (time.time() - start) / seconds
        T = t0 * (t1 / t0) ** frac
        new = [list(x) for x in cur]
        mi = rng.choice(movable)
        q = MODS[mi]
        kind = rng.random()
        if kind < 0.45:
            a, b = rng.sample(range(24), 2)
            if new[mi][a] == new[mi][b]:
                continue
            new[mi][a], new[mi][b] = new[mi][b], new[mi][a]
        elif kind < 0.85:
            a = rng.randrange(24)
            b = rng.randrange(24)
            if new[mi][a] == new[mi][b]:
                continue
            if q == 25 and rng.random() < 0.5:
                # change one digit only
                if rng.random() < 0.5:
                    new[mi][a] = new[mi][a] - new[mi][a] % 5 + new[mi][b] % 5
                else:
                    new[mi][a] = new[mi][a] % 5 + 5 * (new[mi][b] // 5)
            else:
                new[mi][a] = new[mi][b]
        else:
            a = rng.randrange(24)
            new[mi][a] = rng.randrange(q)
        nv, nB = score(new)
        counts += 1
        if nv < 0:
            continue
        if nv >= cv or rng.random() < math.exp((nv - cv) / T):
            cur, cv, cB = new, nv, nB
            if cv > best:
                best, bestB, bestres = cv, cB, [list(x) for x in cur]
    return best, bestB, bestres, counts

def start_heavy(lst, start, rng):
    first = buildb.classes(lst, 5, rng)
    sp = {}
    if lst[0] >= 10:
        cnt = {}
        for f in first:
            cnt[f] = cnt.get(f, 0) + 1
        big = [r for r, c in cnt.items() if c == lst[0]][0]
        sp[big] = buildb.SPLIT[lst[0]]
    r25 = buildb.second_digits(first, sp, rng)
    if start == 'record':
        r7 = buildb.classes(buildb.R7, 7, rng)
        r11 = buildb.classes(buildb.R11, 11, rng)
    elif start == 'tfriendly':
        # D (largest class of 5) with one class Q of two elements: two of them in each class modulo 7 as far as
        # they go (the structure that a signing of the kind T'' needs at 7); the others at random among few classes
        cnt = {}
        for f in first:
            cnt[f] = cnt.get(f, 0) + 1
        big = [r for r, c in cnt.items() if c == lst[0]][0]
        small = [r for r, c in cnt.items() if c == 2][0]
        idx = [j for j in range(24) if first[j] in (big, small)]
        rng.shuffle(idx)
        r7 = [rng.randrange(7) for _ in range(24)]
        for k, j in enumerate(idx):
            r7[j] = k % 7
        qres = [r7[j] for j in range(24) if first[j] == small]
        for j in range(24):
            if first[j] not in (big, small):
                r7[j] = rng.choice(qres + [rng.randrange(7)])
        r11 = buildb.classes(buildb.R11, 11, rng) if rng.random() < 0.5 else [rng.randrange(3) for _ in range(24)]
    else:
        r7 = [rng.randrange(7) for _ in range(24)]
        r11 = [rng.randrange(11) for _ in range(24)]
    return [r25, r7, r11]

def start_nh(start, rng):
    if start == 'e2':      # ((6,4,4,4,4); 2) at the second level of 5, the record's lists at 7 and 11
        first = [0] * 22 + [1] * 2
        r25 = buildb.second_digits(first, {0: (6,4,4,4,4)}, rng)
        r7 = buildb.classes(buildb.R7, 7, rng); r11 = buildb.classes(buildb.R11, 11, rng)
    elif start == 'o24':   # (1^5) and (15,1^4) at the second level of 5
        first = [0] * 19 + [1] * 5
        r25 = buildb.second_digits(first, {0: (15,1,1,1,1), 1: (1,1,1,1,1)}, rng)
        r7 = buildb.classes(buildb.R7, 7, rng); r11 = buildb.classes(buildb.R11, 11, rng)
    elif start == 'odd2':  # (1^5) and (13,3,1^3)
        first = [0] * 19 + [1] * 5
        r25 = buildb.second_digits(first, {0: (13,3,1,1,1), 1: (1,1,1,1,1)}, rng)
        r7 = buildb.classes(buildb.R7, 7, rng); r11 = buildb.classes(buildb.R11, 11, rng)
    elif start == 'r8':    # ((4,4,4,2,2); 8)
        first = [0] * 16 + [1] * 8
        r25 = buildb.second_digits(first, {0: (4,4,4,2,2)}, rng)
        r7 = buildb.classes(buildb.R7, 7, rng); r11 = buildb.classes(buildb.R11, 11, rng)
    elif start == 'r10':   # ((4,4,2,2,2); 10) with the ten as (2^5) one level up is not possible on 25: the ten in one class
        first = [0] * 14 + [1] * 10
        r25 = buildb.second_digits(first, {0: (4,4,2,2,2)}, rng)
        r7 = buildb.classes(buildb.R7, 7, rng); r11 = buildb.classes(buildb.R11, 11, rng)
    elif start == 'n7':    # (18,1^6) at 7; the class of eighteen with one single element as (15,1^4) modulo 25
        r7 = [0] * 18 + [1, 2, 3, 4, 5, 6]
        r25 = [0] * 14 + [5, 10, 15, 20] + [0] * 6
        r11 = [rng.randrange(11) for _ in range(24)]
    elif start == 'few':
        r25 = [rng.choice([0, 5, 10, 15, 20, 1, 6]) for _ in range(24)]
        r7 = [rng.randrange(3) for _ in range(24)]
        r11 = [rng.randrange(3) for _ in range(24)]
    else:
        raise SystemExit('start?')
    return [r25, r7, r11]

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'heavy':
        li, seconds, seed, start = int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
        rng = random.Random(seed)
        lst = buildb.HEAVY[li]
        runs = 0
        t_end = time.time() + seconds
        overall = (-1, None, None)
        total = 0
        per = max(20.0, seconds / 6)
        while time.time() < t_end - 5:
            res = start_heavy(lst, start, rng)
            b, B, br, c = anneal(res, [1, 2], min(per, t_end - time.time()), rng, True)
            runs += 1; total += c
            if b > overall[0]:
                overall = (b, B, br)
        b, B, br = overall
        r = buildb.parts(B, N, 1)
        print('END heavy', buildb.fmt(lst), 'start', start, 'seed', seed, 'seconds', seconds, 'runs', runs, 'exact counts', total,
              'largest Nprime', b, 'parts', {x: r[x] for x in ('p', 'hi', 'a', 't2', 't2_new', 'left')},
              'sizes at 7', sizes(br[1]), 'at 11', sizes(br[2]), 'B', B)
    else:
        seconds, seed, start = float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        rng = random.Random(seed)
        t_end = time.time() + seconds
        overall = (-1, None, None)
        runs = 0; total = 0
        per = max(30.0, seconds / 4)
        while time.time() < t_end - 5:
            res = start_nh(start, rng)
            b, B, br, c = anneal(res, [0, 1, 2], min(per, t_end - time.time()), rng, False, t0=600.0, t1=20.0)
            runs += 1; total += c
            if b > overall[0]:
                overall = (b, B, br)
        b, B, br = overall
        r = cntb.analyse(B, N)
        print('END not heavy start', start, 'seed', seed, 'seconds', seconds, 'runs', runs, 'exact counts', total,
              'largest Nprime among multisets that are not heavy', b, 'pure5', r['pure5'], 'a', r['a'], 'rest', r['rest'],
              'structure at 5', struct5(br[0]), 'sizes at 7', sizes(br[1]), 'at 11', sizes(br[2]), 'B', B)
