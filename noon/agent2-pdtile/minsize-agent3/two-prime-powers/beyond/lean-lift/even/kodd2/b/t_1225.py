"""Theorem P on L' = 5^2 * 7^2 = 1225, where both primes can sit at a second level (patterns 5.7, 5^2.7, 5.7^2, 5^2.7^2).
D° has its last two elements b_1, b_2; L'' = gcd(L', b_1 - b_2); D* = D° without b_2 modulo L''.  For e in {35, 175, 245, 1225}:
A_e = P(v_e(D°) new, other parity), B_e = P(v_e(D*) new, parity of r - 1) (0 if e does not divide L'').  Checks
 [TP] sum of A_e + B_e/2 <= f_5 f_7 / 2 = 1/512;  [Y+] A_e <= 1/1024;  [X] A_e B_e = 0.
Exact (equal residues grouped, meet in the middle).  usage: t_1225.py seed seconds maxr"""
import sys, time, random
from math import gcd
from fractions import Fraction as Fr
from kb import terms_mult, live_levels
seed, secs, maxr = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
rnd = random.Random(seed); L = 1225; W = Fr(1, 256); ES = (35, 175, 245, 1225)
def lift(c5, c7):
    """a random residue mod 1225 that is c5 mod 5 and c7 mod 7"""
    while True:
        x = rnd.randrange(L)
        if x % 5 == c5 and x % 7 == c7: return x
def gen():
    zk = rnd.choice(['fam', 'fam', 'fam', 'one5', 'one7', 'low', 'mid5', 'mid5', 'mid7', 'mid7'])
    base = []
    if zk == 'fam': base += [245 * k for k in range(1, 5)] + [175 * j for j in range(1, 7)]
    elif zk == 'one5': base += [245 * k for k in range(1, 5)]
    elif zk == 'one7': base += [175 * j for j in range(1, 7)]
    elif zk == 'mid5':      # 5 times the family on Z_35, lifted at random: the family for the divisor 175
        base += [(5 * y + 175 * rnd.randrange(7)) % L for y in (7, 14, 21, 28, 5, 10, 15, 20, 25, 30)]
    elif zk == 'mid7':      # 7 times the family on Z_35, lifted at random: the family for the divisor 245
        base += [(7 * y + 245 * rnd.randrange(5)) % L for y in (7, 14, 21, 28, 5, 10, 15, 20, 25, 30)]
    else: base += [49 * k for k in range(1, 5)] + [25 * j for j in range(1, 7)]      # the family one level up (not = 0 mod 35)
    t0 = rnd.choice([0, 0, rnd.randrange(7), None])
    for c in range(1, 5):                      # classes c != 0 mod 5
        if rnd.random() < 0.9:
            x = lift(c, t0 if t0 is not None else rnd.randrange(7)); k = rnd.choice(['pair'] * 7 + ['line', 'single', 'four'])
            base += {'pair': [x] * 2, 'four': [x] * 4, 'single': [x], 'line': [(x + 245 * i) % L for i in range(5)]}[k]
    if rnd.random() < 0.6:
        s0 = rnd.choice([0, 0, rnd.randrange(5), None])
        for c in range(1, 7):                  # classes c != 0 mod 7
            x = lift(s0 if s0 is not None else rnd.randrange(5), c); k = rnd.choice(['pair'] * 8 + ['single', 'line'])
            base += {'pair': [x] * 2, 'single': [x], 'line': [(x + 175 * i) % L for i in range(7)]}[k]
    mode = rnd.choice(['dup', 'dup', 'dupin', 's35', 's175', 's245', 'free'])
    b1 = rnd.choice(base); rest = list(base); rest.remove(b1)
    if mode == 'dup': D = rest + [b1, b1]
    elif mode == 'dupin':
        dups = [b for b in set(base) if base.count(b) >= 2]
        if not dups: return None
        b1 = rnd.choice(dups); rest = list(base); rest.remove(b1); rest.remove(b1); D = rest + [b1, b1]
    elif mode == 'free': D = rest + [b1, rnd.randrange(L)]
    else:
        st = int(mode[1:]); D = rest + [b1, (b1 + st * rnd.randrange(1, L // st)) % L]
    return zk + '/' + mode, D
t0 = time.time(); n = 0; fails = 0; seen = set(); npos = 0; ndeep = 0; bestT = Fr(0); bestTd = Fr(0); bestTdD = None; bykind = {}; mr = 0
posat = {e: 0 for e in ES}; colmax = {e: [Fr(0), Fr(0)] for e in ES}; lv2 = 0
while time.time() - t0 < secs:
    g = gen()
    if g is None: continue
    kind, D = g
    if not (3 <= len(D) <= maxr) or tuple(D) in seen: continue
    seen.add(tuple(D)); n += 1; mr = max(mr, len(D)); bykind[kind.split('/')[0]] = bykind.get(kind.split('/')[0], 0) + 1
    r = len(D); b1, b2 = D[-2], D[-1]; L2 = gcd(L, b1 - b2) if b1 != b2 else L
    try:
        tO = terms_mult(D, ES); Ds = [b % L2 for b in D[:-1]]; tS = terms_mult(Ds, [e for e in ES if L2 % e == 0])
    except MemoryError:
        n -= 1; continue
    A = {e: tO[e][1] for e in ES}; B = {e: (tS[e][2] if e in tS else Fr(0)) for e in ES}
    T = sum(A[e] + B[e] / 2 for e in ES); bad = []
    if T > W / 2: bad.append('TP')
    if max(A.values()) > W / 4: bad.append('Y+')
    if any(A[e] * B[e] != 0 for e in ES): bad.append('X')
    if bad: fails += 1; print('FAIL', bad, D, L2, A, B, flush=True)
    if T > 0: npos += 1
    for e in ES:
        if A[e] > 0 or B[e] > 0: posat[e] += 1
    l5, l7 = live_levels(L, D, 5), live_levels(L, D, 7)
    deep = [e for e in ES if (A[e] > 0 or B[e] > 0) and (e // 35) * 35 == e and ((e % 25 == 0 and l5 == [1, 2]) or (e % 49 == 0 and l7 == [1, 2]))]
    if deep:
        ndeep += 1
        for e in ES: colmax[e] = [max(colmax[e][0], A[e] / W), max(colmax[e][1], B[e] / W)]
        if T > bestTd: bestTd, bestTdD = T, (D, L2)
    bestT = max(bestT, T)
print(f"L' = 1225, seed {seed}: {n} decorations of at most {mr} elements (zero cell kinds {bykind}); a positive term in {npos}; failures {fails}")
print(f"  a positive term at 35, 175, 245, 1225 in {[posat[e] for e in ES]} decorations")
print(f"  largest sum T = {bestT} = {bestT / W} f_5 f_7 (bound 1/2)")
print(f"  a divisor of rank 2 in 5 or in 7 with a positive term: {ndeep} decorations; largest T among them = {bestTd} = {bestTd / W} f_5 f_7 at {bestTdD}")
print("  largest (A_e, B_e) among them in units of f_5 f_7:", {e: (str(colmax[e][0]), str(colmax[e][1])) for e in ES})
