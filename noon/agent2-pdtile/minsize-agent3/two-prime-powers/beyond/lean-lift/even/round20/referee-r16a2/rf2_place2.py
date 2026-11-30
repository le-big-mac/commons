# Second look.  Family A of rf2_place.py for a second best multiset: the record on Z_8505 = Z_(243*5*7)
# (twenty/shape20-free.out), ten pairs.  The pairs keep their residues modulo 243 and modulo 5; modulo 7 they are dealt
# to classes of sizes (4,4,4,2,2,2,2): kind (a) P and P' one class of four; kind (b) P and P' in two different classes
# of four; in turn, at random, until the time is up.  ASSERTED: Bad outside F_0 <= 34434, and = 34434 only in kind (a).
# usage: rf2_place2.py seconds
import sys, time, itertools
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round20/referee-r16a2')
import numpy as np
import rf

secs = float(sys.argv[1]); rng = np.random.default_rng(31)
n = 8505
rec = [1025, 1265, 2672, 2828, 3914, 4493, 5072, 7319, 4846, 4881]     # the eight pairs of C (class 2 modulo 3), then P, P'
assert all(x % 3 == 2 for x in rec[:8]) and rec[8] % 3 != 2 and rec[9] % 3 != 2 and rec[8] % 3 != rec[9] % 3
R3 = [x % 243 for x in rec]; R5 = [x % 5 for x in rec]

def crt3(a, b, c):
    for x in range(a, n, 243):
        if x % 5 == b and x % 7 == c: return x

def build(r7):
    B = []
    for i in range(10):
        x = crt3(R3[i], R5[i], r7[i]); B += [x, x]
    return B

t0 = time.time()
B0 = build([x % 7 for x in rec]); assert sorted(B0) == sorted(rec + rec)
r = rf.analyse20(B0, n, rng); print('the record itself: Bad outside F_0 %d; S %d, X_W %d, N\'(B) %d' % (r['BAD'], r['S'], r['XW'], r['NP']), flush=True)
two = list(itertools.combinations(range(8), 2))
A = [[(8, 9), two[x], two[y]] for x in range(len(two)) for y in range(x + 1, len(two)) if not set(two[x]) & set(two[y])]
Bk = [[(8, i), (9, j), kl] for i in range(8) for j in range(8) if i != j for kl in itertools.combinations([t for t in range(8) if t not in (i, j)], 2)]
pa = [int(t) for t in rng.permutation(len(A))]; pb = [int(t) for t in rng.permutation(len(Bk))]
stats = {}; turn = 0
while time.time() - t0 < secs and (pa or pb):
    kind = 'a' if (turn % 2 == 0 and pa) or not pb else 'b'; turn += 1
    bl = A[pa.pop()] if kind == 'a' else Bk[pb.pop()]
    r7 = [None] * 10; lab = 0
    for b in bl:
        for i in b: r7[i] = lab
        lab += 1
    for i in range(10):
        if r7[i] is None: r7[i] = lab; lab += 1
    r = rf.analyse20(build(r7), n, rng)
    assert r['BAD'] <= 34434
    if r['BAD'] == 34434: assert kind == 'a'
    key = (kind, r['BAD'], r['S'], r['XW'], r['NP'])
    stats[key] = stats.get(key, 0) + 1
print('the record on Z_8505, partitions modulo 7 (of %d of kind (a) and %d of kind (b)): (kind, Bad outside F_0, S, X_W, N\'(B)): number: %s; %d seconds' % (len(A), len(Bk), sorted(stats.items()), time.time() - t0))
