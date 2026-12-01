# Referee: climb for S' + N'(B) (and the whole count on Z_467775) around the multiset of Remark B: the residues modulo 3^5 are
# kept (so the class of ten, the two classes of six and their 3-trees are those of Remark B), the residues modulo 25, 7, 11 move.
# Cheap count on Z_5775 (S' and N' depend only on the residues modulo 3*25*7*11 when the split level is 1); every multiset goes
# through all assertions of rowlib.pieces; each record of S' + N' is then counted whole on Z_467775.
# usage: srowT.py SEED SECONDS
import sys, time, random
import numpy as np
from rowlib import *
seed = int(sys.argv[1]); secs = float(sys.argv[2])
random.seed(seed)
pos = [33129, 106602, 165678, 226776, 291305, 308225, 312910, 398770, 410515, 423425, 463704]
B0 = [b for b in pos for _ in range(2)]
PP = [25, 7, 11]; NBIG = 243 * 25 * 7 * 11; NSM = 3 * 25 * 7 * 11
def crt(mods, res):
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(res, mods):
        mm = n // q
        x = (x + r * mm * pow(mm, -1, q)) % n
    return x
R243 = [b % 243 for b in B0]
st0 = [[b % q for q in PP] for b in B0]
def big(st): return [crt([243] + PP, [R243[i]] + st[i]) for i in range(22)]
def small(st): return [crt([3] + PP, [R243[i] % 3] + st[i]) for i in range(22)]
assert sorted(big(st0)) == sorted(B0)
def move(st):
    new = [r[:] for r in st]
    t = random.randrange(len(PP)); q = PP[t]; p = (5, 7, 11)[t]
    kind = random.random(); i = random.randrange(22)
    if kind < .4:
        j = random.randrange(22); new[i][t] = st[j][t]
    elif kind < .6:
        j = random.randrange(22); new[i][t] = (st[j][t] + random.randrange(1, p) * (q // p)) % q
    elif kind < .7:
        new[i][t] = random.randrange(q)
    else:
        i2 = random.randrange(22); new[i][t], new[i2][t] = st[i2][t], st[i][t]
    return new
t0 = time.time(); evals = 0; best = -1; bestwhole = -1
cur = st0; o = pieces(small(cur), NSM); f = o['Sp'] + o['Np']; evals += 1
print("start: S' %d, N' %d, sum %d" % (o['Sp'], o['Np'], f), flush=True)
best = f
hist = {}
while time.time() - t0 < secs:
    new = move(cur)
    o2 = pieces(small(new), NSM); evals += 1
    f2 = o2['Sp'] + o2['Np']
    hist[f2] = hist.get(f2, 0) + 1
    if f2 > best:
        best = f2
        w = pieces(big(new), NBIG)
        print("%4.0f s: S' + N' = %d (S' %d, N' %d); whole on Z_%d: bad %d, outside %d, E %d, S' %d, III° %d, N' %d: %s" % (time.time() - t0, f2, o2['Sp'], o2['Np'], NBIG, w['bad'], w['outside'], w['E'], w['Sp'], w['IIIo'], w['Np'], sorted(big(new))), flush=True)
        bestwhole = max(bestwhole, w['bad'])
    if f2 >= f or random.random() < np.exp((f2 - f) / 30.0):
        cur, f = new, f2
    if f < best - 400: cur = st0; f = 9042
print("seed %d: %d multisets of the row counted in %.0f s around Remark B's; no assertion failed; largest S' + N' met: %d (Remark B's: 9042); largest whole count among the records: %d" % (seed, evals, time.time() - t0, best, bestwhole))
print("values of S' + N' met, the ten largest:", sorted(hist.items(), reverse=True)[:10])
