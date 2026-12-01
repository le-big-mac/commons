# Referee, second look: search for a multiset of the row (10,6,6) with |III°| above 16992, or above 16832 when exactly one of the
# levels v_Y, v_Z is below j_X (Lemma III1066+).  Triples (X, Y, Z) on Z_n, n = 3^L * primes, lifted by b -> 3b + c to Z_(3n).
# Every multiset is counted whole and exactly (rowlib.pieces: all 4194304 signings, every divisor); the order of the levels is
# read from exact counts of the classes (O(Y), O(Z) by divisor; the split level of X; N'(X)).
# usage: iiisearch.py SEED SECONDS L p1 p2 ...
import sys, time, random
import numpy as np
from rowlib import *
seed = int(sys.argv[1]); secs = float(sys.argv[2]); L = int(sys.argv[3]); PP = [int(a) for a in sys.argv[4:]]
random.seed(seed)
L3 = 3 ** L
MODS = [L3] + PP
n = 1
for q in MODS: n *= q
N = 3 * n
DIVS = divisors(N)
CL = [0] * 10 + [1] * 6 + [2] * 6
def crt(res):
    x = 0
    for r, q in zip(res, MODS):
        mm = n // q
        x = (x + r * mm * pow(mm, -1, q)) % n
    return x
def build(st): return [(3 * crt(st[i]) + CL[i]) % N for i in range(22)]
S6 = all_sums(np.ones(6, dtype=np.int64), 6)
def olevels(K):
    lev = set()
    for d in DIVS:
        idx = bad_at(K, d)
        if len(idx) and np.any(S6[idx] != 0): lev.add(v3(d))
    return lev
def jsplit(A):
    j = 1
    while N % 3 ** j == 0:
        if len(set(b % 3 ** j for b in A)) > 1: return j
        j += 1
    return 99
SUMS22 = all_sums(np.ones(22, dtype=np.int64), 22)
F0MASK = SUMS22 == 0
def lean(B):
    # III outside F_0, III° and N' only (the split level of the lifted multiset is 1): exact, every divisor but 1 and those of level 1
    npr = np.zeros(1 << 22, dtype=bool); three = np.zeros(1 << 22, dtype=bool)
    for d in DIVS:
        if d == 1: continue
        v = v3(d)
        if v == 1: continue
        idx = bad_at(B, d)
        if v == 0: npr[idx] = True
        else: three[idx] = True
    npr &= ~F0MASK; three &= ~F0MASK
    return {'IIIo': int((three & ~npr).sum()), 'III': int(three.sum()), 'Np': int(npr.sum())}
def look(st):
    B = build(st)
    o = lean(B)
    X, Y, Z = B[:10], B[10:16], B[16:]
    jX = jsplit(X); lY = olevels(Y); lZ = olevels(Z)
    nX = nprime(X, N)[0]
    bY = bool(lY) and min(lY) < jX; bZ = bool(lZ) and min(lZ) < jX
    order = 'both below' if (bY and bZ) else ('one below' if (bY or bZ) else 'none below')
    return o, order, nX, (jX, sorted(lY), sorted(lZ)), B
def seeds():
    out = []
    p = len(PP)
    def mk(x3, y3, z3, x5, y5, z5):
        st = []
        for r3, r5 in zip(x3 + y3 + z3, x5 + y5 + z5):
            st.append([r3 % L3, r5 % PP[0]] + [0] * (p - 1))
        return st
    X3 = [a for a in (0, 9, 18, 3, 6) for _ in (0, 1)]
    X5 = [t for t in range(5) for _ in (0, 1)]
    Y3 = [t for t in range(3) for _ in (0, 1)]; Y5 = [s for t in range(3) for s in (0, 1)]
    Z3 = [a for a in (0, 27, 54) for _ in (0, 1)]
    out.append(('one below, N\'(X) not empty (the author\'s on Z_1215)', mk(X3, Y3, Z3, X5, Y5, [0] * 6)))
    out.append(('one below, N\'(X) empty', mk(X3, Y3, Z3, [0] * 10, Y5, [0] * 6)))
    out.append(('none below, 16992 (the author\'s order j_X < v_Y < v_6 < v_Z)', mk([0, 0, 9, 9, 18, 18, 1, 1, 2, 2], [0, 0, 3, 3, 6, 6], Z3, [0] * 10, [0] * 6, [0] * 6)))
    out.append(('none below, N\'(X) not empty', mk([0, 0, 9, 9, 18, 18, 1, 1, 2, 2], [0, 0, 3, 3, 6, 6], Z3, [0, 0, 1, 1, 2, 2, 3, 3, 4, 4], [0] * 6, [0] * 6)))
    out.append(('both below, N\'(X) not empty', mk(X3, Y3, [0, 0, 1, 1, 2, 2], X5, Y5, [0, 2, 0, 2, 0, 2])))
    out.append(('one below (Z), Y deep, N\'(X) not empty', mk(X3, Z3, Y3, X5, [0] * 6, Y5)))
    if p >= 2:
        def mk2(x3, y3, z3, x5, y5, z5, x7, y7, z7):
            return [[r3 % L3, r5 % PP[0], r7 % PP[1]] + [0] * (p - 2) for r3, r5, r7 in zip(x3 + y3 + z3, x5 + y5 + z5, x7 + y7 + z7)]
        out.append(('one below, Y laid out by 7 (the author\'s on Z_8505)', mk2(X3, Y3, Z3, X5, [0] * 6, [0] * 6, [0] * 10, Y5, [0] * 6)))
        out.append(('one below, Y laid out by 5 and by 7', mk2(X3, Y3, Z3, X5, Y5, [0] * 6, [0] * 10, [0, 1, 1, 0, 0, 1], [0] * 6)))
        out.append(('one below, N\'(X) by 7 and 5 ((6,1,1,1,1) at 5, (4,1^6) at 7), Y by 5', mk2(X3, Y3, Z3, [0, 0, 0, 0, 0, 0, 1, 2, 3, 4], Y5, [0] * 6, [1, 2, 3, 4, 5, 6, 0, 0, 0, 0], [0] * 6, [0] * 6)))
        out.append(('none below, N\'(X) not empty, Y by 7', mk2([0, 0, 9, 9, 18, 18, 1, 1, 2, 2], [0, 0, 3, 3, 6, 6], Z3, [0, 0, 1, 1, 2, 2, 3, 3, 4, 4], [0] * 6, [0] * 6, [0] * 10, [0, 1, 0, 1, 0, 1], [0] * 6)))
    return out
def move(st):
    new = [r[:] for r in st]
    i = random.randrange(22)
    partners = [k for k in range(22) if CL[k] == CL[i] and st[k] == st[i]]
    grp = partners if random.random() < .6 else [i]
    kind = random.random()
    if kind < .3:
        j = random.choice([k for k in range(22) if CL[k] == CL[i]])
        for k in grp: new[k][0] = st[j][0]
    elif kind < .6:
        d = random.randrange(L); t = random.randrange(1, 3)
        for k in grp: new[k][0] = (st[k][0] + t * 3 ** d) % L3
    elif kind < .85:
        c = random.randrange(1, len(MODS)); q = MODS[c]
        v = st[random.randrange(22)][c] if random.random() < .6 else random.randrange(q)
        for k in grp: new[k][c] = v
    else:
        j = random.randrange(22)
        new[i], new[j] = st[j][:], st[i][:]
    return new
t0 = time.time(); evals = 0; rec = {}; cnt = {}
def note(o, order, nX, lv, B):
    global evals
    evals += 1
    key = (order, "N'(X) empty" if nX == 0 else "N'(X) not empty")
    cnt[key] = cnt.get(key, 0) + 1
    assert o['IIIo'] <= 16992, ("III° ABOVE 16992", o['IIIo'], B)
    if order == 'one below': assert o['IIIo'] <= 16832, ("ONE BELOW, III° ABOVE 16832", o['IIIo'], lv, B)
    if order == 'both below': assert o['IIIo'] <= 16976, ("BOTH BELOW, III° ABOVE 16976", o['IIIo'], lv, B)
    if o['IIIo'] > rec.get(key, (-1,))[0]:
        rec[key] = (o['IIIo'], o['III'], lv, sorted(B))
        print("%4.0f s: %s: III° %d (III outside F_0 %d; N' %d); (j_X, levels of O(Y), of O(Z)) = %s; %s on Z_%d" % (time.time() - t0, key, o['IIIo'], o['III'], o['Np'], lv, sorted(B), N), flush=True)
SE = seeds(); k = 0
while time.time() - t0 < secs:
    name, cur = SE[k % len(SE)]; k += 1
    r = look(cur); note(*r); f = r[0]['IIIo']
    if k <= len(SE): print("start '%s': III° %d, order %s, |N'(X)| = %d, levels %s" % (name, f, r[1], r[2], r[3]), flush=True)
    stale = 0
    while time.time() - t0 < secs and stale < 45:
        new = move(cur)
        r2 = look(new); note(*r2); f2 = r2[0]['IIIo']
        if f2 >= f or random.random() < np.exp((f2 - f) / 150.0):
            stale = 0 if f2 > f else stale + 1
            cur, f = new, f2
        else: stale += 1
print("seed %d, Z_%d: %d multisets of the row counted whole in %.0f s; ASSERTED for each: III° <= 16992; exactly one level below j_X: III° <= 16832; both below: III° <= 16976. No failure." % (seed, N, evals, time.time() - t0))
for key in sorted(cnt): print("  %s, %s: %d multisets; largest III° %d (III outside F_0 there %d)" % (key[0], key[1], cnt[key], rec[key][0], rec[key][1]))
