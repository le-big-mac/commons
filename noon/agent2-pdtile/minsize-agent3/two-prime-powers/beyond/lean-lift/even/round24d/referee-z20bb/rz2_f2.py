"""Referee z20bb, second look: the clause on 32302 of Statement 3 (referee z20ba's F2), counted with my own
counter on multisets one to three moves away from record20 (Z_2835, 3-split (16,2,2), |Y| = 544): single elements
or whole pairs get another residue modulo 5 or modulo 7, or two elements exchange their residues modulo 5.
ASSERTED (through a count that must stay 0): if |Y(C)| > 518 or |Z(C)| > 32302, then A and A' have each the sizes
(4,4,4,4,2) modulo 5 (the modulus has one 5, so that is one full group at level 1); |Y(C)| <= 544;
|Z(C)| <= 22880 + |Y(C)| + 8904; |Z(C)| <= 32328.   usage: rz2_f2.py SEED SECONDS"""
import sys
import time
import random
from rz_lib import analyse

seed = int(sys.argv[1])
limit = float(sys.argv[2])
rng = random.Random(seed)
n = 2835
REC = [36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598]


def crt(r81, r5, r7):
    x = 0
    for r, mm in ((r81, 81), (r5, 5), (r7, 7)):
        M = n // mm
        x += (r % mm) * M * pow(M, -1, mm)
    return x % n


def sizes5(B, idx):
    c = [0] * 5
    for t in idx:
        c[B[t] % 5] += 1
    return sorted(c, reverse=True)


def move(B):
    B = list(B)
    kind = rng.choice(['one5', 'one7', 'pair5', 'pair7', 'swap5'])
    t = rng.randrange(20)
    if kind == 'one5':
        B[t] = crt(B[t] % 81, rng.randrange(5), B[t] % 7)
    elif kind == 'one7':
        B[t] = crt(B[t] % 81, B[t] % 5, rng.randrange(7))
    elif kind in ('pair5', 'pair7'):
        b = B[t]
        r5 = rng.randrange(5) if kind == 'pair5' else b % 5
        r7 = rng.randrange(7) if kind == 'pair7' else b % 7
        nb = crt(b % 81, r5, r7)
        B = [nb if x == b else x for x in B]
    else:
        u = rng.randrange(20)
        bt, bu = B[t], B[u]
        B[t] = crt(bt % 81, bu % 5, bt % 7)
        B[u] = crt(bu % 81, bt % 5, bu % 7)
    return B


t0 = time.time()
tot = 0
bad = 0
big = 0
bigY_other = 0
hist = {}
cur = list(REC)
depth = 0
while time.time() - t0 < limit:
    if depth >= 3 or rng.random() < 0.3:
        cur, depth = list(REC), 0
    nb = move(cur)
    depth += 1
    cur = nb
    r = analyse(nb, n, 1, want_form=False, relax=True)
    if r['split'] != (16, 2, 2):
        continue
    tot += 1
    K = r['K']
    sA = sizes5(nb, K[0] + K[1])
    sA2 = sizes5(nb, K[0] + K[2])
    Y, Z = r['Y'], r['Z']
    key = (tuple(sA), tuple(sA2))
    hist[key] = max(hist.get(key, 0), Y)
    full = sA == [4, 4, 4, 4, 2] and sA2 == [4, 4, 4, 4, 2]
    if Y > 518:
        big += 1
    if not full:
        bigY_other = max(bigY_other, Y)
    ok = Y <= 544 and Z <= 22880 + Y + 8904 and Z <= 32328 and (full or (Y <= 518 and Z <= 32302))
    if not ok:
        bad += 1
        print('VIOLATION', nb, 'sizes of A, A-prime modulo 5', sA, sA2, '|Y| =', Y, '|Z| =', Z, flush=True)
print('SUMMARY seed %d: multisets with the 3-split (16,2,2) counted %d; with |Y| > 518: %d; largest |Y| where A or A-prime is not (4,4,4,4,2): %d; violations %d'
      % (seed, tot, big, bigY_other, bad))
for key in sorted(hist, key=lambda k: -hist[k])[:10]:
    print('  sizes modulo 5 of A, A-prime %s: largest |Y| %d' % (key, hist[key]))
assert bad == 0
print('no violation (asserted)')
