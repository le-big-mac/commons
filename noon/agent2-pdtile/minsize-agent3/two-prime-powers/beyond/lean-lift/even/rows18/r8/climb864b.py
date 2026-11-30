"""Role R8, ADDED AFTER THE TWO REFEREES' REPORTS (climb864b.py: climb864.py with two more kinds of start, marked ADDED below: a structure of 7 dealt pair by pair, and the largest class of 5 in pairs at level 2): a climb on |S'| + |N'| (the SUM that Lemma E864 (4) bounds) with the
structure of 5 HELD: on Z_(3m), classes X = 0, Y = 1, Z = 2 modulo 3 (III empty, E = 7056), the eighteen first digits
modulo 5 are a fixed multiset with class sizes s (so the multiset is one full group s at level 1 of 5); moves: exchange
the first digits of two elements (this changes the vectors k_X, k_Y, k_Z), or redraw / copy one other component of one
element (second digit modulo 25, residue modulo 7, modulo 11), at times for a second element too.  Starts: random deals,
deals pair by pair, targeted deals (s - k_Y a permutation of (4,2,2,2,2), s - k_Z of (4,4,2,2,2) or (6,2,2,2,2)), and
for (10,2,2,2,2) the deal of the second referee's multiset (k = ((0,2,2,2,2),(6,0,0,0,0),(4,0,0,0,0)), the class of ten
in five pairs at level 2 of 5).  Every count is exact (r8lib.pieces); asserted in every count: E = 7056, III empty,
|S'| + |N'| <= 662, and the bound of the structure (560, 648, 660, 658, 662).
usage: climb864.py s1,s2,s3,s4,s5 SEED SECONDS M"""
import sys, random, time, math
from collections import Counter
import lib18, r8lib
s = tuple(int(x) for x in sys.argv[1].split(',')); seed, secs, m = int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
BOUND = {(4, 4, 4, 4, 2): 560, (6, 4, 4, 2, 2): 648, (6, 6, 2, 2, 2): 660, (8, 4, 2, 2, 2): 658, (10, 2, 2, 2, 2): 662}[s]
rng = random.Random(seed); t0 = time.time(); n = 3 * m
CL = [0] * 8 + [1] * 6 + [2] * 4
comps = []                       # free components: (name, size)
if m % 25 == 0: comps.append(('d2', 5))
if m % 7 == 0: comps.append(('r7', 7))
if m % 11 == 0: comps.append(('r11', 11))
def build(d1, free):
    B = []
    for k in range(18):
        parts = [CL[k]]; mods = [3]
        if m % 25 == 0: parts.append(d1[k] + 5 * free['d2'][k]); mods.append(25)
        else: parts.append(d1[k]); mods.append(5)
        if m % 7 == 0: parts.append(free['r7'][k]); mods.append(7)
        if m % 11 == 0: parts.append(free['r11'][k]); mods.append(11)
        B.append(r8lib.crt(parts, mods))
    return B
counts = 0
def val(d1, free):
    global counts
    B = build(d1, free); out = r8lib.pieces(B, n); counts += 1
    assert out['split'] == (8, 6, 4) and out['E'] == 7056 and out['III'] == 0, (B, n)
    assert out['S'] + out['N'] <= BOUND and out['S'] + out['N'] <= 662, ('THE BOUND FAILS', B, n, out['S'], out['N'])
    return out['S'] + out['N'], out['S'], out['N'], B
def deal(kind):
    pool = [t for t in range(5) for _ in range(s[t])]
    if kind == 'pairs':
        pr = [pool[i:i + 2] for i in range(0, 18, 2)]; rng.shuffle(pr); return [x for p in pr for x in p]
    if kind == 'targeted':
        for _ in range(3000):
            c = [4, 2, 2, 2, 2]; rng.shuffle(c); kY = [s[t] - c[t] for t in range(5)]
            c2 = list(rng.choice([(4, 4, 2, 2, 2), (6, 2, 2, 2, 2)])); rng.shuffle(c2); kZ = [s[t] - c2[t] for t in range(5)]
            kX = [s[t] - kY[t] - kZ[t] for t in range(5)]
            if min(kX + kY + kZ) >= 0 and sum(kY) == 6 and sum(kZ) == 4:
                return [t for k in (kX, kY, kZ) for t in range(5) for _ in range(k[t])]
    if kind == 'second referee' and s == (10, 2, 2, 2, 2):
        return [1, 1, 2, 2, 3, 3, 4, 4] + [0] * 6 + [0] * 4
    rng.shuffle(pool); return pool
best = (-1,); starts = 0; tops = Counter()
while time.time() - t0 < secs:
    starts += 1
    kind = rng.choice(['random', 'pairs', 'targeted', 'targeted', 'second referee'])
    d1 = deal(kind); free = {}
    for name, size in comps:
        u = rng.random()
        if u < 0.4: free[name] = [rng.randrange(size) for _ in range(18)]
        elif u < 0.8:
            pr = [rng.randrange(size) for _ in range(9)]; free[name] = [pr[k // 2] for k in range(18)]
        else: free[name] = [0] * 18
    if kind == 'second referee' and s == (10, 2, 2, 2, 2) and m % 25 == 0:
        free['d2'] = [0] * 8 + [0, 0, 1, 1, 2, 2] + [3, 3, 4, 4]
    if m % 7 == 0 and rng.random() < 0.7:        # ADDED in climb864b.py: a structure of 7 dealt pair by pair (the elements 2j, 2j+1 are a pair in the deals 'pairs', 'targeted', 'second referee')
        p7 = rng.choice([(4, 4, 2, 2, 2, 2, 2), (4, 4, 2, 2, 2, 2, 2), (6, 2, 2, 2, 2, 2, 2), (4, 4, 4, 2, 2, 2, 0)])
        r = [t for t in range(7) for _ in range(p7[t])]; pr = [r[i:i + 2] for i in range(0, 18, 2)]; rng.shuffle(pr); free['r7'] = [x for q in pr for x in q]
    if m % 25 == 0 and kind != 'second referee' and rng.random() < 0.3:      # ADDED: second digits that put the largest class of 5 into pairs at level 2
        big = [k for k in range(18) if d1[k] == 0]; free['d2'] = [0] * 18
        for j, k in enumerate(big): free['d2'][k] = (j // 2) % 5
    cur = val(d1, free); T = 4.0; stall = 0
    while time.time() - t0 < secs and stall < 300:
        d1n = list(d1); fn = {k: list(v) for k, v in free.items()}
        if not comps or rng.random() < 0.35:
            a, b = rng.sample(range(18), 2)
            if d1n[a] == d1n[b]: continue
            d1n[a], d1n[b] = d1n[b], d1n[a]
        else:
            name, size = rng.choice(comps); k = rng.randrange(18)
            x = rng.randrange(size) if rng.random() < 0.5 else fn[name][rng.randrange(18)]
            if x == fn[name][k]: continue
            fn[name][k] = x
            if rng.random() < 0.3: fn[name][rng.randrange(18)] = x
        new = val(d1n, fn)
        if new[0] >= cur[0] or rng.random() < math.exp((new[0] - cur[0]) / T):
            if new[0] > cur[0]: stall = 0
            d1, free, cur = d1n, fn, new
        stall += 1; T = max(0.5, T * 0.99)
        if cur[:3] > best[:3]:
            best = cur
            print('%d s, start %d (%s): |S\'| + |N\'| = %d (|S\'| %d, |N\'| %d) on Z_%d %s' % (time.time() - t0, starts, kind, cur[0], cur[1], cur[2], n, sorted(cur[3])), flush=True)
    tops[cur[0]] += 1
print('climb864b.py, structure %s held, seed %d, Z_%d, %d seconds: %d starts, %d exact counts; asserted in every count: |S\'| + |N\'| <= %d; largest met: %d (|S\'| %d, |N\'| %d): %s' % (s, seed, n, secs, starts, counts, BOUND, best[0], best[1], best[2], sorted(best[3])))
print('   the values at which the starts ended, with their numbers of starts:', sorted(tops.items(), reverse=True)[:8])
