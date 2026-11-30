# Second look.  Remark W20' (iii): with P and P' pairs of equal elements, X_W = |Bad(C) \ (F_0(C) u N'(C))|.
# ASSERTED on B = 3 C u {x, x} u {y, y} for the classes of the first look (named16.txt and the largest of the searches)
# with a few random x, y each.   usage: rf2_iii.py files...
import sys, re, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round20/referee-r16a2')
import numpy as np
import rf
rng = np.random.default_rng(13)
cases = []
for fn in sys.argv[1:]:
    cur = None
    for line in open(fn):
        m = re.match(r'^3-split \(([0-9, ]+)\) on Z_(\d+)', line)
        if m: cur = (tuple(int(x) for x in m.group(1).replace(' ', '').split(',') if x), int(m.group(2)))
        m = re.search(r'C = \[([0-9, ]+)\]', line)
        if m and cur: cases.append((cur[0], cur[1], [int(x) for x in m.group(1).split(',')]))
t0 = time.time(); cnt = 0; seen = set()
for sp, n, C in cases:
    if n > 3000: continue
    N = 3 * n
    for _ in range(4):
        x = 1 + 3 * int(rng.integers(n)); y = 2 + 3 * int(rng.integers(n))
        B = [(3 * c) % N for c in C] + [x, x, y, y]
        r = rf.analyse20(B, N, rng)
        assert r['XW'] == r['XC'], ("Remark W20' (iii)", B, r['XW'], r['XC'])
        cnt += 1; seen.add((sp, r['XW']))
print("Remark W20' (iii) asserted on %d multisets with two pairs of equal elements; (3-split of C, X_W) met: %s; %d seconds" % (cnt, sorted(seen), time.time() - t0))

# The record with its structure of 7 moved to level 2: x' = x modulo 405, x' = 7 (x mod 7) modulo 49, on Z_19845.
# Remark R20''' (1) with l = 2: the levels of 7 of A, A', B and C are 2; P u P' is one class of four modulo 49.
rec = [36, 36, 60, 60, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598, 59, 59, 94, 94]
n2 = 19845
def lift(x):
    for y in range(x % 405, n2, 405):
        if y % 49 == 7 * (x % 7): return y
B = [lift(x) for x in rec]
t0 = time.time(); r = rf.analyse20(B, n2, rng)
def lev7(X):
    l = 1
    while n2 % 7 ** l == 0:
        c = {}
        for b in X: c[b % 7 ** l] = c.get(b % 7 ** l, 0) + 1
        if len(c) > 1: return l, tuple(sorted(c.values(), reverse=True))
        l += 1
print("the record with its structure of 7 at level 2, on Z_19845: Bad outside F_0 %d; S %d, X_W %d, N'(B) %d; first level of 7 at which it splits, with the sizes: B %s, A %s, A' %s, C %s; P u P' modulo 49: %s; %d seconds" % (
    r['BAD'], r['S'], r['XW'], r['NP'], lev7(B), lev7(B[:18]), lev7(B[:16] + B[18:]), lev7(B[:16]), sorted(set(b % 49 for b in B[16:])), time.time() - t0))
assert r['BAD'] == 34434 and lev7(B) == (2, (4, 4, 4, 2, 2, 2, 2)) and lev7(B[:18]) == (2, (4, 4, 2, 2, 2, 2, 2)) and lev7(B[:16] + B[18:]) == (2, (4, 4, 2, 2, 2, 2, 2)) and lev7(B[:16])[0] == 2 and len(set(b % 49 for b in B[16:])) == 1
