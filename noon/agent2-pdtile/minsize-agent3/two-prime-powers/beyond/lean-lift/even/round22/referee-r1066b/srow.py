# Referee: multisets of the row (10,6,6) on Z_(3*m), m prime to 3 (split level 1; no level above it, so III is empty):
# S' and N' counted exactly, every assertion of Lemma S1066 (a), (b), (c) and the sum 11054 on every multiset counted;
# a climb for a large S' (mode S: unions not both large; mode T: S' + N'(B); mode L: S' with both large).
# usage: srow.py MODE SEED SECONDS q1 q2 ...
import sys, time, random
import numpy as np
from rowlib import *
mode = sys.argv[1]; seed = int(sys.argv[2]); secs = float(sys.argv[3]); PP = [int(a) for a in sys.argv[4:]]
random.seed(seed)
m_ = 1
for q in PP: m_ *= q
n = 3 * m_
CL = [0] * 10 + [1] * 6 + [2] * 6
ALLQ = [3] + PP
def crt(res3, res):
    x = 0
    for r, q in zip([res3] + list(res), ALLQ):
        mm = n // q
        x = (x + r * mm * pow(mm, -1, q)) % n
    return x
def build(st): return [crt(CL[i], st[i]) for i in range(22)]
def base_p(q):
    for p in (5, 7, 11, 13):
        if q % p == 0: return p
def seed_state(kind):
    st = [[0] * len(PP) for _ in range(22)]
    for t, q in enumerate(PP):
        p = base_p(q)
        if p == 5 and kind == 0 and q == 25:
            # the unions two full groups of odd sizes (7,1,1,1,1) and (1^5) at 25; Z congruent to Y
            vals = [0, 5, 10, 15, 20, 1, 6, 11, 16, 21] + [0] * 6 + [0] * 6
        elif p == 5 and kind == 1:
            # N_7x: X = seven in one class and three single, Y and Z in a fifth class
            vals = [1] * 7 + [2, 3, 4] + [0] * 12
        elif p == 5 and kind == 2:
            # one full group (6,4,4,4,4): k_X = (0,0,2,4,4), k_Y = (2,2,2,0,0), k_Z = (4,2,0,0,0): X u Y large, X u Z not
            vals = [2, 2, 3, 3, 3, 3, 4, 4, 4, 4] + [0, 0, 1, 1, 2, 2] + [0, 0, 0, 0, 1, 1]
        elif p == 5 and kind == 3:
            # Remark B's vectors: k_X = (0,2,2,2,4), Y and Z in the first class; then one element of Z moved by the climb
            vals = [1, 1, 2, 2, 3, 3, 4, 4, 4, 4] + [0] * 12
        elif p == 5 and kind == 4:
            # (14,2,2,2,2): X = (8,2), Y = (2,2,2), Z in the class of eight; the fourteen (4,4,2,2,2) at 25
            vals = ([0, 0, 0, 0, 5, 5, 5, 5, 1, 1] + [2, 2, 3, 3, 4, 4] + [10, 10, 15, 15, 20, 20]) if q == 25 else ([0] * 8 + [1, 1] + [2, 2, 3, 3, 4, 4] + [0] * 6)
        elif p == 7 and kind == 1:
            vals = [0] * 10 + [1, 2, 3, 4, 5, 6] + [1, 2, 3, 4, 5, 6]
        elif p == 7 and kind in (2, 3):
            vals = [random.randrange(3) for _ in range(22)]
        else:
            vals = [0] * 22
        for i in range(22): st[i][t] = vals[i] % q
    return st
def move(st):
    new = [r[:] for r in st]
    t = random.randrange(len(PP)); q = PP[t]; p = base_p(q)
    kind = random.random(); i = random.randrange(22)
    if kind < .45:
        j = random.randrange(22); new[i][t] = st[j][t]
    elif kind < .7:
        j = random.randrange(22); new[i][t] = (st[j][t] + random.randrange(1, p) * (q // p)) % q
    elif kind < .8:
        new[i][t] = random.randrange(q)
    else:
        i2 = random.randrange(22); new[i][t], new[i2][t] = st[i2][t], st[i][t]
    return new
def score(o):
    both = o['lXY'] and o['lXZ']
    if mode == 'S': return o['Sp'] if not both else -1
    if mode == 'L': return o['Sp'] if both else -1
    return o['Sp'] + o['Np']
t0 = time.time(); evals = 0; starts = 0
rec = {}
def note(key, val, o, B):
    if val > rec.get(key, (-1,))[0]:
        rec[key] = (val, sorted(B), {k: o[k] for k in ('Sp', 'SX', 'SY', 'SZ', 'D', 'Np', 'nXY', 'nXZ', 'nYZ', 'lXY', 'lXZ', 'five')})
        print("%4.0f s: %s = %d: %s on Z_%d; %s" % (time.time() - t0, key, val, sorted(B), n, rec[key][2]), flush=True)
def ev(st):
    global evals
    B = build(st)
    o = pieces(B, n, check=True)      # every assertion of rowlib (Lemma S1066 (a), (b), (c), 11054) on every multiset
    evals += 1
    both = o['lXY'] and o['lXZ']
    if both:
        note("S' (both unions large)", o['Sp'], o, B); note("S' + N' (both large)", o['Sp'] + o['Np'], o, B)
        note("S_X - FF (both large)", o['SX'] - o['FF'], o, B)
    else:
        note("S' (not both large)", o['Sp'], o, B); note("S' + N' (not both large)", o['Sp'] + o['Np'], o, B)
        for k, l in (('nXY', 'lXY'), ('nXZ', 'lXZ')):
            if not o[l]: note("N' of a union that is not large", o[k], o, B)
    note("S_Y u D", o['SY'] + o['D'], o, B); note("S_Z u D", o['SZ'] + o['D'], o, B); note("D", o['D'], o, B)
    return o
while time.time() - t0 < secs:
    cur = seed_state(starts % 5); starts += 1
    o = ev(cur); f = score(o)
    stale = 0
    while time.time() - t0 < secs and stale < 60:
        new = move(cur)
        o2 = ev(new); f2 = score(o2)
        if f2 < 0: stale += 1; continue
        if f < 0 or f2 >= f or random.random() < np.exp((f2 - f) / 20.0):
            stale = 0 if f2 > f else stale + 1
            cur, f = new, f2
        else: stale += 1
print("mode %s, seed %d, Z_%d: %d multisets of the row counted in %.0f s, %d starts; no assertion failed (Lemma S1066 (a) with the exact n_XY, n_XZ; n_YZ <= 8; n <= 136; n <= 96 for a union that is not large; S' <= 2848 if not both large; S_X <= FF + 320, S' <= FF + 1408, N' <= N22's number, S' + N' <= 10450 if both; S' + N' <= 11054; E = 103230; the cover; at most 131388 outside sum 0)" % (mode, seed, n, evals, time.time() - t0, starts))
for k in sorted(rec): print("largest", k, ":", rec[k][0])
