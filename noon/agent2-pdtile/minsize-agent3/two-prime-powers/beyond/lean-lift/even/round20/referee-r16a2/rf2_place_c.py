# Second look.  Family A of rf2_place.py, the rest: EVERY partition of the record's ten pairs into classes modulo 7 of
# sizes (4,4,4,2,2,2,2) that is neither of kind (a) (P and P' one class of four) nor of kind (b) (P and P' in two
# different classes of four): kind (c), 2100 partitions.  Residues modulo 81 and modulo 5 as the record.
# ASSERTED: Bad outside F_0 < 34434.   usage: rf2_place_c.py seconds
import sys, time, itertools
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round20/referee-r16a2')
import numpy as np
import rf

secs = float(sys.argv[1]); rng = np.random.default_rng(23)
n = 2835
R81 = [36, 60, 33, 21, 54, 21, 45, 6, 13, 59]
R5 = [1, 0, 2, 3, 1, 0, 2, 3, 4, 4]

def crt3(a, b, c):
    for x in range(a, n, 81):
        if x % 5 == b and x % 7 == c: return x

two = list(itertools.combinations(range(10), 2))
parts = []
for x in range(len(two)):
    for y in range(x + 1, len(two)):
        if set(two[x]) & set(two[y]): continue
        for z in range(y + 1, len(two)):
            if set(two[z]) & (set(two[x]) | set(two[y])): continue
            parts.append((two[x], two[y], two[z]))
kinds = {'a': 0, 'b': 0, 'c': 0}; todo = []
for bl in parts:
    inb = {i: t for t, b in enumerate(bl) for i in b}
    if (8, 9) in bl: kinds['a'] += 1
    elif 8 in inb and 9 in inb: kinds['b'] += 1
    else: kinds['c'] += 1; todo.append(bl)
print('partitions of the ten pairs with sizes (4,4,4,2,2,2,2): %d; by kind: %s' % (len(parts), kinds), flush=True)
t0 = time.time(); stats = {}; done = 0
for bl in todo:
    if time.time() - t0 > secs: break
    r7 = [None] * 10; lab = 0
    for b in bl:
        for i in b: r7[i] = lab
        lab += 1
    for i in range(10):
        if r7[i] is None: r7[i] = lab; lab += 1
    B = []
    for i in range(10):
        x = crt3(R81[i], R5[i], r7[i]); B += [x, x]
    r = rf.analyse20(B, n, rng)
    assert r['BAD'] < 34434, ('34434 in kind (c)', B)
    key = (r['BAD'], r['S'], r['XW'], r['NP'])
    stats[key] = stats.get(key, 0) + 1; done += 1
print('kind (c): %d of %d partitions counted in %d seconds; (Bad outside F_0, S, X_W, N\'(B)): number: %s' % (done, len(todo), time.time() - t0, sorted(stats.items(), reverse=True)))
