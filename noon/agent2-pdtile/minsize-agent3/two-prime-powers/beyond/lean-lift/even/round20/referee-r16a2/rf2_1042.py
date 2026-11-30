# Second look.  Remark W20'', its last clause: under (4,4,4,4,4) a class of sixteen of 3-split (10,4,2) gives at most
# 34242 bad signings outside F_0.  For each class C (the largest that rf2_w2.py found, read from its output files, and
# T16's third referee's multiset of the row (10,4,2)): B = 3 C with a pair of equal elements in the class 1 and one in
# the class 2 modulo 3, the residues of the two pairs modulo 35 running over ALL values for which B is one full group
# (4,4,4,4,4) at level 1 of 5.  rf.analyse20 asserts the cover, Lemma I20, Lemma W20; here: Bad outside F_0 <= 34242.
# usage: rf2_1042.py seconds files...
import sys, re, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round20/referee-r16a2')
import numpy as np
import rf

secs = float(sys.argv[1]); rng = np.random.default_rng(9)
cases = [('T16, third referee, row (10,4,2)', 945, [29, 29, 135, 135, 327, 327, 360, 360, 396, 396, 573, 573, 784, 784, 784, 784])]
for fn in sys.argv[2:]:
    txt = open(fn).read()
    m = re.search(r'on Z_(\d+):', txt); c = re.search(r'C = \[([0-9, ]+)\]', txt)
    if m and c: cases.append(('the largest of ' + fn, int(m.group(1)), [int(x) for x in c.group(1).split(',')]))

def crt2(a, m, b, nn):
    return (a + m * (((b - a) * pow(m, -1, nn)) % nn)) % (m * nn)

def sizes(B, q):
    c = {}
    for b in B: c[b % q] = c.get(b % q, 0) + 1
    return tuple(sorted(c.values(), reverse=True))

t0 = time.time()
for name, n, C in cases:
    N = 3 * n
    if N % 25 == 0 or N % 35 or (N // 35) % 5 == 0 or (N // 35) % 7 == 0:
        print(name, ': modulus', N, 'not of the form 3^k*35; skipped'); continue
    k = rf.v3(N); C3 = [(3 * c) % N for c in C]
    cnt = 0; top = (0, None); hist = {}
    for rp in range(35):
        for rq in range(35):
            if time.time() - t0 > secs: break
            x = crt2(1, 3 ** k, rp, 35); y = crt2(2, 3 ** k, rq, 35)
            B = C3 + [x, x, y, y]
            if sizes(B, 5) != (4, 4, 4, 4, 4): continue
            r = rf.analyse20(B, N, rng)
            assert r['splitC'] == (10, 4, 2)
            assert r['BAD'] <= 34242, ('above 34242', B, r)
            cnt += 1
            if r['BAD'] > top[0]: top = (r['BAD'], dict(B=B, S=r['S'], XW=r['XW'], NP=r['NP']))
    print('%s (C on Z_%d, classes modulo 5 of C: %s): %d placements with B one full group (4,4,4,4,4); largest Bad outside F_0: %s (bound 34242)' % (name, n, sizes(C3, 5), cnt, top), flush=True)
print('seconds', round(time.time() - t0))
