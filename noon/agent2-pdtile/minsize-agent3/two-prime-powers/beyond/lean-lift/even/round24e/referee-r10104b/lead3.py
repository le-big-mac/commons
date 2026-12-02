# (1) the best multiset of the text (c3) with each class of six modulo 5 spread as (2,1,1,1,1) modulo 25: all ways
# (2) the new multiset (3185236 on Z_42525) with 11; (3) its pairs laid anew in the classes of 7, the list held
import time, itertools, sys, random
from rfb import *
from rrow import analyse, line
t0 = time.time()
def crtn(res, mods):
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(res, mods):
        Mq = n // q
        x += r * Mq * pow(Mq, -1, q)
    return x % n
# (1)
n = 42525
B0 = [54, 54, 731, 731, 1468, 1468, 1540, 1540, 3322, 3322, 3404, 3404, 3429, 3429, 4620, 4620, 4636, 4636, 4861, 4861, 6318, 6318, 6567, 6567]
pairs = sorted(set(B0))
c5 = {}
for b in pairs: c5.setdefault(b % 5, []).append(b)
sixes = [c for c in c5.values() if len(c) == 3]
assert len(sixes) == 2
def ways(six):
    out = []
    for keep in range(3):
        a, b = [six[i] for i in range(3) if i != keep]
        for da in itertools.combinations([1, 2, 3, 4], 2):
            db = [x for x in [1, 2, 3, 4] if x not in da]
            out.append({six[keep]: (0, 0), a: da, b: tuple(db)})
    return out
vals = {}
flat = sorted(crtn([b % 243, b % 5, b % 7], [243, 25, 7]) for b in B0)
vflat = total_bad(flat, n)
for w1 in ways(sixes[0]):
    for w2 in ways(sixes[1]):
        dig = dict(w1); dig.update(w2)
        B = []
        for b in pairs:
            for copy in range(2):
                dgt = dig.get(b, (0, 0))[copy]
                B.append(crtn([b % 243, b % 5 + 5 * dgt, b % 7], [243, 25, 7]))
        v = total_bad(sorted(B), n)
        vals[v] = vals.get(v, 0) + 1
        last = sorted(B)
print('(1) c3 on Z_%d with all digits 0 at 25: %d; each class of six modulo 5 spread as (2,1,1,1,1) modulo 25, %d ways, each counted exactly: values %s; seconds %.0f'
      % (n, vflat, sum(vals.values()), sorted(vals.items()), time.time() - t0), flush=True)
o = analyse(last, n)
print('    one of them:', last, line(o), flush=True)
# (2)
Bn = [13610, 13610, 16040, 16040, 16527, 16527, 18550, 18550, 21880, 21880, 23328, 23328, 26979, 26979, 28450, 28450, 37180, 37180, 37476, 37476, 40851, 40851, 42445, 42445]
assert total_bad(Bn, n) == 3185236
pn = sorted(set(Bn))
n11 = n * 11
best11 = None
for (i, j) in [(0, 1), (0, 2), (0, 5), (3, 7), (2, 9), (4, 11), (6, 10), (1, 8)]:
    r11 = {}
    k = 1
    for t, b in enumerate(pn):
        if t in (i, j): r11[b] = 0
        else:
            r11[b] = k; k += 1
    B = sorted(crtn([b, r11[b]], [n, 11]) for b in pn for _ in range(2))
    v = total_bad(B, n11)
    print('(2) with 11 on Z_%d, the pairs %d and %d in one class modulo 11, the ten others alone: %d' % (n11, i, j, v), flush=True)
    if best11 is None or v > best11[0]:
        best11 = (v, B)
o = analyse(best11[1], n11)
print('    ', best11[1], line(o), flush=True)
# (3) the classes of 7
T = {b: (b % 243, b % 25, b % 7) for b in pn}
print('(3) residues modulo 7 of the twelve pairs:', [T[b][2] for b in pn])
vals = {}
top = (3185236, Bn)
for i in range(12):
    for j in range(i + 1, 12):
        if T[pn[i]][2] != T[pn[j]][2]:
            r7 = {b: T[b][2] for b in pn}
            r7[pn[i]], r7[pn[j]] = r7[pn[j]], r7[pn[i]]
            B = sorted(crtn([T[b][0], T[b][1], r7[b]], [243, 25, 7]) for b in pn for _ in range(2))
            v = total_bad(B, n)
            vals[v] = vals.get(v, 0) + 1
            if v > top[0]: top = (v, B)
print('    two pairs exchange their residues modulo 7: %d multisets, values %s' % (sum(vals.values()), sorted(vals.items())), flush=True)
random.seed(11)
vals = {}
base7 = [T[b][2] for b in pn]
tR = time.time(); k = 0
while time.time() - tR < 150:
    perm = base7[:]; random.shuffle(perm)
    B = sorted(crtn([T[b][0], T[b][1], r], [243, 25, 7]) for b, r in zip(pn, perm) for _ in range(2))
    v = total_bad(B, n)
    vals[v] = vals.get(v, 0) + 1; k += 1
    if v > top[0]: top = (v, B)
print('    %d random layings of the twelve pairs in the classes of 7 with the list held: values %s' % (k, sorted(vals.items())), flush=True)
print('    the largest met: %d %s' % top)
if top[0] > 3185236:
    o = analyse(top[1], n)
    print('    ', line(o))
print('seconds %.0f' % (time.time() - t0))
