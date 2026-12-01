# Copy A: designed multisets (the structures that the lemmas name as extremal), every clause asserted by ta_run.analyse
import sys, time, random
import numpy as np
import ta_run
from ta_run import analyse, report, order_with, E
from ta_lib import Cnt, divisors, factor, build, crt

rng = random.Random(int(sys.argv[1]))
limit = float(sys.argv[2])
t0 = time.time()
cnt = {'h1': 0, 'h2': 0, 'h3': 0, 'h4': 0}
best = {}


def nprime(D, n):
    C = Cnt(D, n)
    es = [e for e in divisors(n) if e % 3]
    F0 = np.zeros(C.size, bool)
    F0[C.bad_at(1)] = True
    m = np.zeros(C.size, bool)
    for e in es:
        if e > 1:
            m[C.bad_at(e)] = True
    return 2 * int((m & ~F0).sum())


# h7: (B7) near its numbers: the large class of 7 with one single element has classes (4,4,4,2,2) or (4,4,4,4,2)
# modulo 5 (signings of sixteen or eighteen elements bad at 5 with nonzero sum, beside those of sum 0)
for rep in range(12):
    for shape, t5 in (((15, 3), [3, 4, 4, 2, 2]), ((17,), [3, 4, 4, 4, 2]), ((15, 3), [5, 4, 2, 2, 2]), ((17,), [5, 4, 4, 2, 2]),
                      ((15, 3), [1, 6, 4, 2, 2]), ((17,), [3, 6, 4, 2, 2]), ((13, 5), [3, 4, 2, 2, 2]), ((17,), [1, 4, 4, 4, 4])):
        r7 = []
        for c, sz in enumerate(shape):
            r7 += [c] * sz
        ns = 23 - sum(shape)
        r7 += list(range(len(shape), len(shape) + ns))
        r5 = []
        for c, sz in enumerate(t5):
            r5 += [c] * sz
        r5 += [0] * (23 - len(r5))
        with3 = rep % 3
        if with3 == 0:
            n = 35
            B = [crt([a, b], [7, 5]) for a, b in zip(r7, r5)]
        else:
            n = 105
            r3 = [0] * 21 + [1, 2]
            rng.shuffle(r3)
            B = [crt([a, b, c], [7, 5, 3]) for a, b, c in zip(r7, r5, r3)]
        analyse(B, n, 'h7: (B7) near its numbers')
        cnt['h7'] = cnt.get('h7', 0) + 1

# h8, h9, h10: the brief's multiset (947100 on Z_4849845) spoiled at one prime:
#   h8: at 7 to (15,3,1^5) (case (C); O23 reports 936346 there); h9: at 5 to (17,3,1,1,1) (case (B));
#   h10: at 3 to (19,3,1), (21,2), (20,2,1), (19,2,2) (case (A))
BR = [60920860, 16166150, 61056996, 93525432, 72645573, 51765714, 95708250, 72722925, 16418535, 42687480, 19702155,
      108263265, 18639810, 67301325, 48939345, 76271580, 109783800, 21609000, 109108545, 6933990, 109793970, 81964155,
      88174800]
PR = [3, 5, 7, 11, 13, 17, 19]
NB = 4849845
OX = [6933990, 16166150, 16418535, 19702155, 21609000, 34575015, 42687480, 48939345, 51765714, 60920860, 61056996, 67301325,
      72645573, 72722925, 76271580, 88174800, 93525432, 95708250, 97899360, 108263265, 109108545, 109783800, 109793970]
lx = analyse(OX, 111546435, "h8x: O23's multiset of its Proposition X on Z_111546435")
print('O23 Proposition X: exact count', lx['bad'], '(O23 says 936346)', flush=True)
lb = analyse(BR, 111546435, "h0: the brief's multiset on Z_111546435")
print("the brief's multiset: exact count", lb['bad'], flush=True)
t8 = time.time()
k8 = 0
while time.time() - t8 < float(sys.argv[3]):
    res = {p: [b % p for b in BR] for p in PR}
    which = ['h8', 'h10', 'h8', 'h9', 'h10', 'h9'][k8 % 6]
    p = {'h8': 7, 'h9': 5, 'h10': 3}[which]
    rp = res[p]
    big = max(set(rp), key=rp.count)
    singles = [x for x in set(rp) if rp.count(x) == 1]
    inbig = [j for j in range(23) if rp[j] == big]
    if which == 'h10':
        mode = rng.choice(['(19,3,1)', '(19,3,1)', '(19,3,1)', '(21,2)', '(20,2,1)', '(19,2,2)'])
        if mode == '(19,3,1)':
            for j in rng.sample(inbig, 2):
                rp[j] = singles[0]
        elif mode == '(21,2)':
            j = rp.index(singles[0])
            rp[j] = singles[1]
        elif mode == '(20,2,1)':
            rp[rng.choice(inbig)] = singles[0]
        else:
            a, b = rng.sample(inbig, 2)
            rp[a] = singles[0]
            rp[b] = singles[1]
        kind = 'h10: the brief\'s multiset with the 3-split changed to ' + mode
    else:
        tgt = rng.choice(singles)
        for j in rng.sample(inbig, 2):
            rp[j] = tgt
        kind = {'h8': "h8: the brief's multiset with (15,3,1^5) at 7", 'h9': "h9: the brief's multiset with (17,3,1,1,1) at 5"}[which]
    B = [crt([res[q][j] for q in PR], PR) for j in range(23)]
    line = analyse(B, NB, kind)
    cnt[which] = cnt.get(which, 0) + 1
    key = 'largest |Bad| ' + kind
    if key not in best or line['bad'] > best[key][0]:
        best[key] = (line['bad'], B)
    k8 += 1
for key in sorted(best):
    print('BEST', key, best[key][0], best[key][1], flush=True)

tstart = t0
t0 = time.time()
while time.time() - t0 < limit:
    r = rng.random()
    if r < 0.35:
        # h1: D = (6,4,4,4,4) at 5, (4,4,4,4,2,2,2) at 7, (2^11) at 11: N22's extremal structure, in case (B)
        n = 1155
        specs = {3: ([21, 1, 1], E), 5: ([7, 4, 4, 4, 4], order_with(rng, 22, 0)),
                 7: ([5, 4, 4, 4, 2, 2, 2], order_with(rng, 22, 0)), 11: ([3] + [2] * 10, order_with(rng, 22, 0))}
        if rng.random() < 0.5:
            # the classes of 11 inside the classes of 5 and of 7 where possible: a common order
            o = order_with(rng, 22, 0)
            specs[5] = ([7, 4, 4, 4, 4], o)
            specs[7] = ([5, 4, 4, 4, 2, 2, 2], o if rng.random() < 0.5 else order_with(rng, 22, 0))
            specs[11] = ([3] + [2] * 10, o)
        line = analyse(build(n, specs, rng), n, 'h1: D = (6,4,4,4,4), (4,4,4,4,2,2,2), (2^11)')
        cnt['h1'] += 1
    elif r < 0.7:
        # h2: heavy at 5, S_5 inside the large class of 7, the nineteen elements (13,1^6) at 7
        n = rng.choice([105, 105, 1155, 1365, 3 * 5 * 49])
        s7, slot = rng.choice([([17, 1, 1, 1, 1, 1, 1], 0), ([16, 1, 1, 1, 1, 1, 2], 22), ([16, 1, 1, 1, 1, 1, 2], 0),
                               ([13, 4, 2, 1, 1, 1, 1], 18), ([13, 4, 1, 1, 1, 1, 2], 22), ([15, 3, 1, 1, 1, 1, 1], 0),
                               ([15, 3, 1, 1, 1, 1, 1], 16), ([14, 4, 1, 1, 1, 1, 1], 0)])
        o7 = order_with(rng, 22, slot)
        st = rng.choice([1, 2, 3, 13, 14]) if s7[1] == 4 and rng.random() < 0.6 else rng.randrange(0, 12)
        if s7[1] == 4 and st >= 13:
            st = 13
        s5 = o7[st:st + 4]
        rest = [x for x in E if x not in s5]
        rng.shuffle(rest)
        if n % 49 == 0:
            s7 = [s7]
        specs = {3: ([21, 1, 1], E), 5: ([19, 1, 1, 1, 1], rest + s5), 7: (s7, o7)}
        if n % 11 == 0:
            specs[11] = (rng.choice([[13] + [1] * 10, [12, 2] + [1] * 9]), order_with(rng, 22, 0))
        if n % 13 == 0:
            specs[13] = (rng.choice([[11] + [1] * 12, [10, 2] + [1] * 11]), order_with(rng, 22, 0))
        line = analyse(build(n, specs, rng), n, 'h2: heavy at 5, S_5 in one class of 7')
        cnt['h2'] += 1
    elif r < 0.85:
        # h3: heavy at 5 with u_2 in S_5 (D misses one element of S_5); D with even classes at 7; 11 with (12,1^10) or (2^11)
        n = rng.choice([105, 1155, 3 * 5 * 49])
        s7 = rng.choice([[5, 4, 4, 4, 2, 2, 2], [7, 4, 4, 2, 2, 2, 2], [3, 4, 4, 4, 4, 2, 2], [11, 2, 2, 2, 2, 2, 2]])
        if n % 49 == 0:
            s7 = rng.choice([[s7], [[5, 1, 1, 1, 1, 1, 1], 2, 2, 2, 2, 2, 2], [[2, 2, 2, 2, 2, 2, 2], [1] * 7, 2]])
        rest = list(range(22))
        rng.shuffle(rest)
        o5 = rest + [22] if rng.random() < 0.7 else order_with(rng, 22, 0)
        specs = {3: ([21, 1, 1], E), 5: ([19, 1, 1, 1, 1], o5), 7: (s7, order_with(rng, 22, 0))}
        if n % 11 == 0:
            specs[11] = (rng.choice([[13] + [1] * 10, [3] + [2] * 10, [12, 2] + [1] * 9]), order_with(rng, 22, 0))
        line = analyse(build(n, specs, rng), n, 'h3: heavy at 5, even classes of D at 7')
        cnt['h3'] += 1
    elif r < 0.92:
        # h6: the first live level of 11 not standard, or with twelve elements outside
        n = 121 * rng.choice([5, 15, 7, 35, 21])
        s11 = rng.choice([[[1] * 11, 12], [[1] * 11, [10, 2]], [[1] * 11, [1] * 11, 1], [[2] + [1] * 10, [1] * 11], [[1] * 11, [6, 6]],
                          [[3] + [2] * 10], [[1] * 11, [4, 4, 4]], [[13] + [1] * 10], [[3] + [1] * 10] + [1] * 10, [[2] * 11, 1]])
        specs = {11: (s11, None)}
        fct = factor(n)
        if 3 in fct:
            specs[3] = (rng.choice([[21, 1, 1], [23], [22, 1]]), None)
        if 5 in fct:
            specs[5] = (rng.choice([[19, 1, 1, 1, 1], [23], [17, 3, 1, 1, 1], [7, 4, 4, 4, 4], [21, 2]]), None)
        if 7 in fct:
            specs[7] = (rng.choice([[17, 1, 1, 1, 1, 1, 1], [23], [15, 3, 1, 1, 1, 1, 1], [21, 2]]), None)
        line = analyse(build(n, specs, rng), n, 'h6: 11 not standard or with twelve outside')
        cnt['h6'] = cnt.get('h6', 0) + 1
    else:
        # h4: case (B) with (17,3,1,1,1) at 5 and heavy or nearly heavy at 7, 11, 13 as in the brief's multiset
        n = rng.choice([105, 1155, 15015])
        specs = {3: ([21, 1, 1], E), 5: (rng.choice([[17, 3, 1, 1, 1], [18, 2, 1, 1, 1], [15, 5, 1, 1, 1]]), None),
                 7: (rng.choice([[17, 1, 1, 1, 1, 1, 1], [15, 3, 1, 1, 1, 1, 1]]), None)}
        if n % 11 == 0:
            specs[11] = ([13] + [1] * 10, None)
        if n % 13 == 0:
            specs[13] = ([11] + [1] * 12, None)
        line = analyse(build(n, specs, rng), n, 'h4: (21,1,1), (17,3,1,1,1) at 5')
        cnt['h4'] += 1

print('DONE designed: %s, no failure; seconds %.0f' % (sorted(cnt.items()), time.time() - t0))
report()

# h5: twenty-two elements alone: all moves of one element at one prime from N22's extremal structure on Z_385
t1 = time.time()
rng2 = random.Random(77)
bestD, bestv = None, -1
tried = 0
hist = {}
for start in range(40):
    r5 = [0] * 6 + [1] * 4 + [2] * 4 + [3] * 4 + [4] * 4
    r7 = [0] * 4 + [1] * 4 + [2] * 4 + [3] * 4 + [4] * 2 + [5] * 2 + [6] * 2
    r11 = [i // 2 for i in range(22)]
    rng2.shuffle(r7)
    rng2.shuffle(r11)
    if start % 2 == 0:
        r11 = [i // 2 for i in range(22)]      # the classes of two of 11 inside the classes of 5
    D = [crt([a, b, c], [5, 7, 11]) for a, b, c in zip(r5, r7, r11)]
    v = nprime(D, 385)
    tried += 1
    hist[v] = hist.get(v, 0) + 1
    if v > bestv:
        bestv, bestD = v, list(D)
print('h5: N22 structure on Z_385, %d random alignments: values %s' % (tried, sorted(hist.items())), flush=True)
# single moves from the best
moves = 0
above = []
vals = {}
r5 = [x % 5 for x in bestD]
r7 = [x % 7 for x in bestD]
r11 = [x % 11 for x in bestD]
for j in range(22):
    for p, rr in ((5, r5), (7, r7), (11, r11)):
        for new in range(p):
            if new == rr[j]:
                continue
            if time.time() - t1 > 150:
                break
            a, b, c = r5[j], r7[j], r11[j]
            if p == 5:
                a = new
            elif p == 7:
                b = new
            else:
                c = new
            D2 = list(bestD)
            D2[j] = crt([a, b, c], [5, 7, 11])
            v = nprime(D2, 385)
            moves += 1
            vals[v] = vals.get(v, 0) + 1
            if v > 8206:
                above.append((v, D2))
print('h5: best start %d %s; single moves counted: %d; the largest values among them: %s; above 8206: %s; seconds %.0f'
      % (bestv, bestD, moves, sorted(vals.items())[-6:], above, time.time() - t1), flush=True)
