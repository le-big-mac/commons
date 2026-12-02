"""Referee's walk: from the multisets of Statement 11, single residues modulo the power of 5 or modulo 7 are
changed (the residues modulo the power of 3 are kept), (H10) with i = 1 is kept; every multiset met is counted
exactly and checked against every clause (rz_lib.analyse).  A count above 31792, or above 31778 with at most nine
elements of D or without a class of three, would be listed as a violation.
usage: rz_walk.py START SEED SECONDS"""
import sys
import time
import random
from rz_lib import analyse, vp

STARTS = {
 'i': (2835, [132, 132, 220, 316, 515, 515, 640, 868, 915, 988, 1045, 1118, 1118, 1131, 1131, 1717, 1910, 1910, 2422, 2616]),
 'ii': (2835, [16, 132, 220, 515, 515, 640, 915, 915, 1045, 1118, 1118, 1131, 1131, 1266, 1450, 1910, 1910, 2002, 2122, 2422]),
 'iii': (14175, [60, 626, 1560, 2327, 2625, 2970, 4005, 6501, 7230, 8202, 8295, 8565, 8640, 9603, 9603, 9675, 11103, 11103, 12001, 13702]),
}
start = sys.argv[1]
seed = int(sys.argv[2])
limit = float(sys.argv[3])
rng = random.Random(seed)
n, B = STARTS[start]
m3 = 3 ** vp(n, 3)
m5 = 5 ** vp(n, 5)
m7 = 7 ** vp(n, 7)


def crt(r3, r5, r7):
    x = 0
    for r, mm in ((r3, m3), (r5, m5), (r7, m7)):
        M = n // mm
        x += r * M * pow(M, -1, mm)
    return x % n


def h10(B):
    c = {}
    for b in B:
        c[b % 5] = c.get(b % 5, 0) + 1
    s = sorted(c.values(), reverse=True)
    return len(s) <= 4 and s[0] <= 10 and all(x <= 4 for x in s[1:])


def move(B):
    B = list(B)
    for _ in range(rng.choice([1, 1, 2])):
        t = rng.randrange(len(B))
        b = B[t]
        r3, r5, r7 = b % m3, b % m5, b % m7
        kind = rng.choice(['5low', '5high', '7', 'copy5', 'copy7'] if m5 > 5 else ['5low', '7', 'copy5', 'copy7'])
        if kind == '5low':
            r5 = (r5 - r5 % 5 + rng.randrange(5)) % m5
        elif kind == '5high':
            r5 = (r5 % 5 + 5 * rng.randrange(m5 // 5)) % m5
        elif kind == '7':
            r7 = rng.randrange(m7)
        elif kind == 'copy5':
            r5 = B[rng.randrange(len(B))] % m5
        else:
            r7 = B[rng.randrange(len(B))] % m7
        B[t] = crt(r3, r5, r7)
    return B


t0 = time.time()
r = analyse(B, n, 1)
cur, curB = r['Z'], B
best = cur
steps = 0
nviol = 0
hist = {}
maxnew = r['Ynew']
maxE = r['YE']
print('start', start, 'n', n, '|Z|', cur, 'split', r['split'], 'sizes', r['sizes5'], 'Y_E', r['YE'], 'Y_new', r['Ynew'], flush=True)
while time.time() - t0 < limit:
    nb = move(curB)
    if not h10(nb):
        continue
    r = analyse(nb, n, 1)
    steps += 1
    key = (r['split'], r['sizes5'])
    hist[key] = max(hist.get(key, 0), r['Z'])
    maxnew = max(maxnew, r['Ynew'])
    maxE = max(maxE, r['YE'])
    if r['viol']:
        nviol += 1
        print('VIOLATION', n, nb, sorted(set(r['viol'])), flush=True)
    z = r['Z']
    if z > best:
        best = z
        print('new best', z, r['split'], r['sizes5'], nb, flush=True)
    if z >= cur or (z >= cur - 64 and rng.random() < 0.25) or rng.random() < 0.02:
        cur, curB = z, nb
    if rng.random() < 0.01:
        cur, curB = analyse(B, n, 1)['Z'], B
print('SUMMARY walk from %s seed %d: multisets counted %d; with a violation %d; largest |Z| %d; largest |Y_new| %d; largest |Y_E| %d'
      % (start, seed, steps, nviol, best, maxnew, maxE))
for key in sorted(hist, key=lambda k: -hist[k])[:14]:
    print('  largest |Z| for split %s, sizes modulo 5 %s: %d' % (key[0], key[1], hist[key]))
