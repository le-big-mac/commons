"""agent3, 13 Dec 2026.  A probe at home (not sealed, in no note): the edge bound with a WIDER corner region and the
table as it is (edge-exact-scale2.json).

Corner region of width Wd: the cells (x, z) with (x <= Wd and z <= 4) or (x <= 4 and z <= Wd); for Wd = 4 it is the
4 x 4 corner beam of the addendum.  For each face the Wd - 2 windows nearest the wall are taken exactly (rows i to
i + 2 from the wall, i = 1 .. Wd - 2) and the table's weight enters at the cut after them (rows Wd - 1 and Wd).
For three neighbouring slices (s0, s1, s2), in the table's scale SC:
    SC*63*L = SC*( -378 - 378*(Wd - 2) + mid(s1) + V(s0) + V(s1) + V(s2) + 63*u ) - G(cut A) - G(cut B)
  mid(s) = 42*(W1 + W1') + 21*(W2 + W2') - 63*(n1 + n1')   (the addendum's terms of the middle slice)
  V(s)   = 7 * sum over the centres of s of [ w_z * m(x) if z <= 4 ] + [ w_x * m(z) if x <= 4 ],  m(r) = the number of
           the exact windows that hold row r
  u      = the cells (x, z), x, z <= 3, of the middle slice that are uncovered.
TEST of LAMBDA = NUM/DEN (the true number, 21 in the addendum): potentials on the pairs of slices are raised from 0
until nothing changes; if they come to rest, no closed walk of slices has a mean above LAMBDA, i.e. the bound holds
with LAMBDA for this width and this table.  If they are still rising after MAXPASS passes: no answer (most likely a
closed walk above LAMBDA).
usage: wide.py TABLE.json WD MAXPASS NUM/DEN [NUM/DEN ...]"""
import sys, json, time
import numpy as np
from fractions import Fraction as Fr
J = json.load(open(sys.argv[1])); SC = J['scale']; G = J['G']; Wd = int(sys.argv[2]); MAXPASS = int(sys.argv[3]); LAMS = [Fr(a) for a in sys.argv[4:]]
t0 = time.time(); w = {1: 7, 2: 7, 3: 6, 4: 1}
nine = [(x, z) for x in (1, 2, 3) for z in (1, 2, 3)]
cells = nine + [(x, z) for x in range(1, Wd + 1) for z in range(1, Wd + 1) if ((x <= Wd and z <= 4) or (x <= 4 and z <= Wd)) and (x, z) not in nine]
idx = {c: i for i, c in enumerate(cells)}; n = len(cells)
d2 = lambda p, q: abs(p[0] - q[0]) + abs(p[1] - q[1])
conf = [sum(1 << j for j in range(i) if d2(cells[i], cells[j]) <= 2) for i in range(n)]
near = [sum(1 << j for j in range(n) if d2(cells[i], cells[j]) <= 1) for i in range(n)]
pats = []
stack = [(0, 0)]
while stack:
    i, m = stack.pop()
    if i == n: pats.append(m); continue
    stack.append((i + 1, m))
    if conf[i] & m == 0: stack.append((i + 1, m | (1 << i)))
pats.sort(); P = len(pats)
m_of = lambda r: sum(1 for i in range(1, Wd - 1) if i <= r <= i + 2)
def quantities(mk):
    cs = [cells[i] for i in range(n) if mk >> i & 1]
    W1 = sum(w[z] for (x, z) in cs if x == 1 and z <= 4); W2 = sum(w[z] for (x, z) in cs if x == 2 and z <= 4); n1 = sum(1 for (x, z) in cs if x == 1 and z <= 3)
    W1b = sum(w[x] for (x, z) in cs if z == 1 and x <= 4); W2b = sum(w[x] for (x, z) in cs if z == 2 and x <= 4); n1b = sum(1 for (x, z) in cs if z == 1 and x <= 3)
    mid = 42 * (W1 + W1b) + 21 * (W2 + W2b) - 63 * (n1 + n1b)
    V = 7 * sum((w[z] * m_of(x) if z <= 4 else 0) + (w[x] * m_of(z) if x <= 4 else 0) for (x, z) in cs)
    rA = tuple(sorted((x - (Wd - 1), z) for (x, z) in cs if x >= Wd - 1 and z <= 4)); rB = tuple(sorted((z - (Wd - 1), x) for (x, z) in cs if z >= Wd - 1 and x <= 4))
    nr = 0
    for i in range(n):
        if mk >> i & 1: nr |= near[i]
    return mid, V, rA, rB, nr
Q = [quantities(mk) for mk in pats]
mid = np.array([q[0] for q in Q], dtype=np.int64); V = np.array([q[1] for q in Q], dtype=np.int64); nearm = np.array([q[4] for q in Q], dtype=np.int64); maskm = np.array(pats, dtype=np.int64)
rids = {}
rA = np.array([rids.setdefault(q[2], len(rids)) for q in Q]); rB = np.array([rids.setdefault(q[3], len(rids)) for q in Q]); R = len(rids); rlist = [None] * R
for k, v in rids.items(): rlist[v] = k
GT = np.zeros((R, R, R), dtype=np.int64); missing = 0
for a in range(R):
    for b in range(R):
        for c in range(R):
            key = json.dumps(sorted([[u, t, z] for t, r in enumerate((rlist[a], rlist[b], rlist[c])) for (u, z) in r]))
            if key in G: GT[a, b, c] = G[key]
            else: missing += 1          # not a part (two of its cells too near): such a triple of slices does not occur
nineb = (1 << 9) - 1; pop9 = np.array([bin(i).count('1') for i in range(512)], dtype=np.int64)
# neighbours: t may follow s if no centre of t is within one step (in the slice) of a centre of s
succ = [np.nonzero((nearm[s] & maskm) == 0)[0] for s in range(P)]
pair_id = {};
for s in range(P):
    for t in succ[s]: pair_id[(s, int(t))] = len(pair_id)
NP = len(pair_id); const = -378 - 378 * (Wd - 2)
blocks = []; ntr = 0
for s1 in range(P):
    S = succ[s1]          # the same set serves as the slices before s1 and after it (the rule is symmetric)
    pin = np.array([pair_id[(int(s0), s1)] for s0 in S]); pout = np.array([pair_id[(s1, int(s2))] for s2 in S])
    m0 = maskm[S][:, None]; m2 = maskm[S][None, :]
    u = pop9[(nineb & ~nearm[s1] & ~m0 & ~m2) & nineb]
    Wm = SC * (const + mid[s1] + V[S][:, None] + V[s1] + V[S][None, :] + 63 * u) - GT[rA[S][:, None], rA[s1], rA[S][None, :]] - GT[rB[S][:, None], rB[s1], rB[S][None, :]]
    Wm = np.where((m0 & m2) == 0, Wm, -10 ** 9)          # two slices apart: no common cell
    blocks.append((pin, pout, Wm)); ntr += int(((m0 & m2) == 0).sum())
print('width %d: %d cells a slice, %d slices, %d pairs, %d triples; table scale %d; built in %.0f s' % (Wd, n, P, NP, ntr, SC, time.time() - t0), flush=True)
for lam in LAMS:
    t1 = time.time(); q = lam.denominator; sub = SC * lam.numerator          # weights times q, less SC*NUM
    phi = np.zeros(NP, dtype=np.int64); rest = False
    for p in range(1, MAXPASS + 1):
        changed = 0
        for (pin, pout, Wm) in blocks:
            cand = (phi[pin][:, None] + q * Wm - sub).max(axis=0); old = phi[pout]; new = np.maximum(old, cand); c = int((new > old).sum())
            if c: phi[pout] = new; changed += c
        if changed == 0: rest = True; break
    print('  Lambda = %s (%.4f): %s after %d passes; largest potential %d (in units of 1/%d); %.0f s' % (lam, float(lam), 'AT REST: the bound holds with this Lambda' if rest else 'STILL RISING', p, int(phi.max()), q * SC, time.time() - t1), flush=True)
