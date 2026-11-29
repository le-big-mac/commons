"""Lemma D of w1/result.md against exact counts over both signings (referee's program, from the definitions).
For pools of multisets on Z_M: P(G), P(Z) for ALL pairs between two pools, exact integers, compared with
  P(G) <= h_s x_d + x_s (z_d + x_d) + [delta_s >= 1] (c_s - h_s) y_d   (delta_s <= delta_d; both namings if equal),
the claims on P(Z), and the form with bounds.  Also Lemma A, Lemma B (y = 0, n <= 8), Lemma C on every pool member.
usage: t_pairs.py M n1 n2 [poolsize] [seed]"""
import sys, random, numpy as np
from dlib import *
M = int(sys.argv[1]); n1 = int(sys.argv[2]); n2 = int(sys.argv[3])
PS = int(sys.argv[4]) if len(sys.argv) > 4 else 60
seed = int(sys.argv[5]) if len(sys.argv) > 5 else 1
random.seed(seed * 1000003 + M * 101 + n1 * 7 + n2)
mod = Mod(M); a = mod.a; P3 = 3 ** a; M0 = M // P3
def crt(r3, r0):
    for t in range(M0):
        v = r3 + P3 * t
        if v % M0 == r0 % M0: return v % M
def gen(n, kind):
    if kind == 'rand': return [random.randrange(M) for _ in range(n)]
    S0 = random.sample(range(M0), min(M0, random.choice([1, 1, 2])))
    if kind == 'prod':
        S3 = random.sample(range(P3), min(P3, random.choice([2, 3, 3, 4])))
    elif kind == 'depth1':
        t = random.randrange(3); S3 = random.sample([u for u in range(P3) if u % 3 == t], min(P3 // 3, random.choice([1, 2, 3])))
    elif kind == 'depth2':
        t = random.randrange(9); S3 = random.sample([u for u in range(P3) if u % 9 == t], min(P3 // 9, random.choice([1, 2, 3])))
    elif kind == 'y5':
        # pairs in the five classes modulo 5 (as many as fit), all in one class modulo 3 (depth >= 1)
        t = random.randrange(3); S3 = random.sample([u for u in range(P3) if u % 3 == t], min(P3 // 3, random.choice([1, 1, 2])))
        res = []
        lifts = [random.randrange(M0 // 5) for _ in range(5)]
        for j in range(n):
            cl = (j // 2) % 5
            res.append(crt(random.choice(S3), cl + 5 * lifts[cl]))
        return res
    elif kind == 'balanced':
        # equal numbers in the three classes modulo 3^i inside one class (shapes with x > 0)
        i = random.randrange(1, a + 1); base = random.randrange(3 ** (i - 1)); r0 = random.randrange(M0)
        res = []
        for j in range(n):
            u = base + 3 ** (i - 1) * (j % 3)
            if i < a and random.random() < .3: u += 3 ** i * random.randrange(P3 // 3 ** i)
            res.append(crt(u % P3, r0))
        return res
    return [crt(random.choice(S3), random.choice(S0)) for _ in range(n)]
kinds = ['rand', 'prod', 'depth1', 'balanced'] + (['depth2'] if a >= 2 else []) + (['y5'] if M0 % 5 == 0 else [])
def pool(n):
    Bs = []; kd = []
    for k in kinds:
        for _ in range(PS): Bs.append(gen(n, k)); kd.append(k)
    Bs = np.array(Bs); out = None; step = max(1, (300 * 2 ** 20) // (2 ** n * M * 2))
    parts = [analyse(Bs[i:i + step], mod, want_hist=True) for i in range(0, len(Bs), step)]
    o = {k: np.concatenate([p[k] for p in parts]) for k in ('delta', 'x', 'z', 'y', 'h', 'chi', 'xbar', 'okA', 'r', 'hist')}
    o['n'] = n; o['c'] = parts[0]['c']; o['Bs'] = Bs; o['kind'] = kd
    return o
def xstar(n):
    if n <= 4: return Fr(0)
    if n <= 8: return Fr(1, 32)
    return XBAR[n]
def hstar(n): return Fr(0) if n == 2 else cfr(n - 2) / 2
def ystar(n): return Fr(0) if n <= 8 else min(Fr(14671, 10 ** 6), xstar(n))
fail = 0
def single_checks(o):
    global fail
    n = o['n']; K = len(o['Bs'])
    bad = np.where(~o['okA'])[0]
    for k in bad: print('FAIL Lemma A', M, list(o['Bs'][k])); fail += 1
    if n <= 8:
        for k in np.where(o['y'] > 0)[0]: print('FAIL Lemma B (y>0, n<=8)', M, list(o['Bs'][k])); fail += 1
    for k in range(K):
        if Fr(int(o['y'][k]), 2 ** n) >= Fr(14671, 10 ** 6): print('FAIL Lemma B number', M, list(o['Bs'][k])); fail += 1
        h = Fr(int(o['h'][k]), 2 ** n)
        if o['delta'][k] < a:
            r = o['r'][k]; assert r.sum() == n and (r > 0).sum() >= 2
            for u in range(3):
                if h > bb(n - int(r[u])) * cfr(int(r[u])): print('FAIL Lemma C', M, list(o['Bs'][k]), 'u', u); fail += 1
        elif o['h'][k] != 0: print('FAIL h>0 at depth a', M, list(o['Bs'][k])); fail += 1
        if n >= 4 and h > cfr(n - 2) / 2: print('FAIL h > c_(n-2)/2', M, list(o['Bs'][k])); fail += 1
        if n == 2 and h > 0: print('FAIL h>0 n=2'); fail += 1
        if Fr(int(o['x'][k]), 2 ** n) > xstar(n): print('NOTE x > x*', M, list(o['Bs'][k]), Fr(int(o['x'][k]), 2 ** n)); fail += 1
    print('  pool n=%d on Z_%d: %d multisets (%s each of %s); x>0 in %d, y>0 in %d, h>0 in %d, depth>=1 in %d, depth>=2 in %d; max x=%s max y=%s max h=%s'
          % (n, M, K, PS, ','.join(kinds), (o['x'] > 0).sum(), (o['y'] > 0).sum(), (o['h'] > 0).sum(), (o['delta'] >= 1).sum(), (o['delta'] >= 2).sum(),
             Fr(int(o['x'].max()), 2 ** n), Fr(int(o['y'].max()), 2 ** n), Fr(int(o['h'].max()), 2 ** n)))
A = pool(n1); single_checks(A)
B = pool(n2); single_checks(B)
G, Z = gmats(mod)
PG = A['hist'] @ G @ B['hist'].T; PZ = A['hist'] @ Z @ B['hist'].T
def col(o, k): return o[k].astype(object)
def bnd(S, D):   # S as s (rows), D as d (cols): integer numerators over 2^(nS+nD)
    hs, xs, ds = S['h'][:, None].astype(object), S['x'][:, None].astype(object), S['delta'][:, None]
    xd, zd, yd = D['x'][None, :].astype(object), D['z'][None, :].astype(object), D['y'][None, :].astype(object)
    last = (ds >= 1) * ((S['c'] - hs) * yd)
    return hs * xd + xs * (zd + xd) + last, last
b_AB, last_AB = bnd(A, B); b_BA, last_BA = bnd(B, A); b_BA = b_BA.T; last_BA = last_BA.T
dA = A['delta'][:, None]; dB = B['delta'][None, :]
PGo = PG.astype(object)
okAB = (dA <= dB); okBA = (dB <= dA)
v1 = okAB & (PGo > b_AB); v2 = okBA & (PGo > b_BA)
wrong1 = (~okAB) & (PGo > b_AB); wrong2 = (~okBA) & (PGo > b_BA)
for (i, j) in list(zip(*np.where(v1 | v2)))[:10]:
    print('FAIL Lemma D', M, list(A['Bs'][i]), list(B['Bs'][j]), 'P(G) num', PG[i, j], 'bounds', b_AB[i, j], b_BA[i, j], 'depths', A['delta'][i], B['delta'][j]); 
fail += int((v1 | v2).sum())
# P(Z)
zA = A['z'][:, None].astype(object); zB = B['z'][None, :].astype(object); PZo = PZ.astype(object)
f = PZo > zA * zB; fail += int(f.sum())
if f.any(): print('FAIL P(Z) <= z1 z2', int(f.sum()))
both = (dA >= 1) & (dB >= 1); f = both & (PZo != A['c'] * B['c']); fail += int(f.sum())
if f.any(): print('FAIL P(Z) = c c at depths >= 1', int(f.sum()))
f = (dA == 0) & (PZo > A['h'][:, None].astype(object) * B['c']); fail += int(f.sum())
if f.any(): print('FAIL P(Z) <= h_s c_d (A depth 0)', int(f.sum()))
f = (dB == 0) & (PZo > B['h'][None, :].astype(object) * A['c']); fail += int(f.sum())
if f.any(): print('FAIL P(Z) <= h_s c_d (B depth 0)', int(f.sum()))
# form with bounds
def form(ns, nd): return xstar(ns) * cfr(nd) + xstar(ns) * xstar(nd) + hstar(ns) * xstar(nd) + (cfr(ns) - hstar(ns)) * ystar(nd)
FB = max(form(n1, n2), form(n2, n1)); crude = xstar(n1) * cfr(n2) + cfr(n1) * xstar(n2) + xstar(n1) * xstar(n2)
mx = Fr(int(PG.max()), 2 ** (n1 + n2))
if mx > FB: print('FAIL form with bounds', mx, FB); fail += 1
best = np.where(okAB & okBA, np.minimum(b_AB, b_BA), np.where(okAB, b_AB, b_BA))
eq = (PGo == best)
lastpos = np.where(okAB, last_AB, 0) + np.where(okBA, last_BA, 0)
tot = PG.size
print('PAIRS Z_%d sizes (%d,%d): %d pairs; depths (0,0): %d, (0,>=1) or (>=1,0): %d, both >=1: %d (equal depths >=1: %d); P(G)>0 in %d; equality with the bound in %d (with P(G)>0: %d); last term positive in %d; largest P(G) = %s; form with bounds = %s (crude %s); violations of the inequality under the WRONG naming (delta_s > delta_d): %d; FAILURES so far: %d'
      % (M, n1, n2, tot, int(((dA == 0) & (dB == 0)).sum()), int(((dA == 0) ^ (dB == 0)).sum()), int(both.sum()), int((both & (dA == dB)).sum()),
         int((PG > 0).sum()), int(eq.sum()), int((eq & (PG > 0)).sum()), int((lastpos > 0).sum()), mx, FB, crude, int((wrong1 | wrong2).sum()), fail))
w = np.where(wrong1 | wrong2)
if len(w[0]): 
    i, j = w[0][0], w[1][0]; print('  example where the wrong naming fails:', list(A['Bs'][i]), list(B['Bs'][j]), 'depths', A['delta'][i], B['delta'][j], 'P(G) num', PG[i, j], 'bounds (A as s, B as s)', b_AB[i, j], b_BA[i, j])

# is the last term needed?  pairs where P(G) exceeds the bound WITHOUT the last term (under a valid naming)
nl1 = okAB & (PGo > b_AB - last_AB); nl2 = okBA & (PGo > b_BA - last_BA)
need = (np.where(okAB, nl1, True) & np.where(okBA, nl2, True))
print('  pairs in which P(G) > the bound without its last term (for every valid naming): %d' % int(need.sum()))
w = np.where(need)
if len(w[0]):
    i, j = w[0][0], w[1][0]; print('    example:', [int(v) for v in A['Bs'][i]], [int(v) for v in B['Bs'][j]], 'depths', A['delta'][i], B['delta'][j], 'P(G) num', PG[i, j], 'bound with last term (A as s; B as s)', b_AB[i, j], b_BA[i, j], 'last terms', last_AB[i, j], last_BA[i, j], 'denominator 2^%d' % (n1 + n2))
