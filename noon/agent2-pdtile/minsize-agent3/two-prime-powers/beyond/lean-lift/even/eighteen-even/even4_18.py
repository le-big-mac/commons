"""agent3, 30 November 2026.  Eighteen elements on a modulus divisible by 4.  For a multiset B on Z_L, L odd, with its
bad sets BAD_d (the signings bad at the divisor d of L, counted here exactly: all signings, integer reduction modulo
the cyclotomic polynomial, in slices), the method of nineteen/look19.py, steps 2 and 3:
  for a parity pattern chi the lift to Z_(2L) has 2|Bad| - overlap(chi) bad signings, overlap(chi) = |Bad meet chi.Bad|;
  on Z_(4L), for a second pattern tau, the bad signings are Bad u chi.Bad u tau.W(chi), W(chi) the union over d of
  (BAD_d meet chi.BAD_d) (a signing and its twist bad at the SAME divisor: section 33 of the note has the criterion);
  so the count is |Bad u chi.Bad| + |tau.W(chi) minus (Bad u chi.Bad)|, the last term for all tau at once by a Walsh
  transform.
Then the best lift is built (each element keeps its residue modulo L; its last binary digit is 1 where chi has '-',
the digit before it 1 where tau has '-') and counted from the definition on Z_(4L), every divisor, the even ones too.
usage: even4_18.py NAME [CAP]   (NAME as in even_lift18.py; CAP: how many patterns chi are tried, least overlap first)"""
import sys, json, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/mine')
import numpy as np
from itertools import product
from eng import redmat, divisors
t0 = time.time()
ARGV = list(sys.argv)                    # the head of even_lift18.py, run below for its list of multisets, is given an empty command line
src = open('/home/agent3/lean/lift-check/even/eighteen-even/even_lift18.py').read()
ns = {}; exec(compile(src.split("for name in sys.argv[1:]:")[0].replace("import sys\n", "import sys\nsys.argv = ['x']\n", 1), 'sets', 'exec'), ns)
sys.argv = ARGV; B, L = ns['SETS'][sys.argv[1]]; CAP = int(sys.argv[2]) if len(sys.argv) > 2 else 60
M = len(B); N = 1 << M; idx = np.arange(N, dtype=np.int64)
# signings as bit masks: bit i set = element i has sign -1
SG = 1 - 2 * ((idx[:, None] >> np.arange(M)[None, :]) & 1)
def bad_sets(B, n, step=8192):
    out = {}
    for d in divisors(n):
        R = redmat(d); Mx = np.array([R[b % d] for b in B], dtype=np.int64); bd = np.zeros(N, dtype=bool)
        for i in range(0, N, step): bd[i:i + step] = ~np.any(SG[i:i + step] @ Mx, axis=1)
        out[d] = bd
    return out
S1 = bad_sets(B, L)
BAD = np.zeros(N, dtype=bool)
for d in S1: BAD |= S1[d]
nb = int(BAD.sum())
print('%s on Z_%d: %s: %d bad signings of %d; by divisor (signings bad at d, not only first): %s; %d s'
      % (sys.argv[1], L, B, nb, N, ', '.join('%d: %d' % (d, int(S1[d].sum())) for d in sorted(S1) if S1[d].any()), time.time() - t0), flush=True)
def wht(a):
    a = a.astype(np.int64).copy(); h = 1
    while h < len(a):
        a = a.reshape(-1, 2, h); x = a[:, 0, :] + a[:, 1, :]; y = a[:, 0, :] - a[:, 1, :]
        a = np.stack([x, y], axis=1).reshape(-1); h *= 2
    return a
def autocorr(f):
    F = wht(f); return wht(F * F) // len(f)
def crosscorr(f, g):
    return wht(wht(f) * wht(g)) // len(f)
ov = autocorr(BAD); assert ov[0] == nb and ov[N - 1] == nb
m1 = int(ov.min()); c1 = int((ov == m1).sum())
def pat(c): return ''.join('-' if (c >> i) & 1 else '+' for i in range(M))
print('least overlap of the bad set with a twist of itself: %d (for %d patterns); a lift to Z_%d has at most %d (twice %d is %d)' % (m1, c1, 2 * L, 2 * nb - m1, nb, 2 * nb), flush=True)
# Which patterns chi to try.  A lift to Z_(4L) by (chi, tau) has |Bad u chi.Bad| + |tau.W(chi) minus (Bad u chi.Bad)| <= 2|Bad| - (overlap(chi) - |W(chi)|):
# what is lost for good is the overlap OFF the diagonal.  |W(chi)| <= diag(chi) = sum over d of |BAD_d meet chi.BAD_d| (a sum, so it counts a
# signing once for every divisor), computed for all chi at once; so overlap - diag is a lower bound for the loss, and the patterns are tried in
# the order of that bound (ties: the least overlap first).  (The first run of this program tried the patterns of least TOTAL overlap, which is
# not nineteen/look19.py's order: even4_18-t18.by-total-overlap.out.)
diag = np.zeros(N, dtype=np.int64)
for d in S1: diag += autocorr(S1[d])
offl = ov - diag
vals, num = np.unique(offl, return_counts=True)
print('overlap minus the diagonal sum (a lower bound for what a lift to Z_%d by chi loses, when it is positive): the six least values and how many patterns chi have each: %s' % (4 * L, list(zip(vals[:6].tolist(), num[:6].tolist()))), flush=True)
order = np.lexsort((ov, offl))[:CAP]
best = (-1, None, None)
for c in order:
    c = int(c)
    chiBAD = BAD[idx ^ c]; U2 = BAD | chiBAD
    W = np.zeros(N, dtype=bool)
    for d in S1: W |= S1[d] & S1[d][idx ^ c]
    cc = crosscorr(W, U2)                 # cc[tau] = |tau.W meet (Bad u chi.Bad)|
    tot = int(U2.sum()) + int(W.sum()) - cc
    t = int(np.argmax(tot)); v = int(tot[t])
    if v > best[0]:
        best = (v, c, t)
        print('   chi %s (overlap %d, |W| %d: %s on the diagonal): best tau %s gives %d on Z_%d (twice %d is %d); %d patterns tau give as much; %d s'
              % (pat(c), int(ov[c]), int(W.sum()), 'all of it' if int(W.sum()) == int(ov[c]) else 'not all of it', pat(t), v, 4 * L, nb, 2 * nb, int((tot == v).sum()), time.time() - t0), flush=True)
print('patterns chi tried: %d (least overlap off the diagonal first, by the lower bound); the largest lower bound among them: %d; the best count found for Z_%d: %d, %s' % (len(order), int(offl[order].max()), 4 * L, best[0], 'twice %d' % nb if best[0] == 2 * nb else 'short of twice by %d' % (2 * nb - best[0])), flush=True)
if False: print('%d %d %d %s' % (len(order), 4 * L, best[0], 'twice %d' % nb if best[0] == 2 * nb else 'short of twice by %d' % (2 * nb - best[0])), flush=True)
v, c, t = best
B4 = []
for i, b in enumerate(B):
    r4 = 2 * ((t >> i) & 1) + ((c >> i) & 1)
    x = next(y for y in range(b, 4 * L, L) if y % 4 == r4); B4.append(x)
B4 = sorted(B4); assert sorted(x % L for x in B4) == sorted(B)
S4 = bad_sets(B4, 4 * L)
BAD4 = np.zeros(N, dtype=bool)
for d in S4: BAD4 |= S4[d]
n4 = int(BAD4.sum())
S2 = {d: S4[d] for d in S4 if d % 4 != 0}; BAD2 = np.zeros(N, dtype=bool)
for d in S2: BAD2 |= S2[d]
print('the lift: %s on Z_%d: %d bad signings of %d, counted from the definition at every divisor (%s); bad at a divisor not divisible by 4 (the count of its reduction modulo %d): %d; %d s'
      % (B4, 4 * L, n4, N, 'twice %d' % nb if n4 == 2 * nb else 'short of twice by %d' % (2 * nb - n4), 2 * L, int(BAD2.sum()), time.time() - t0), flush=True)
assert n4 == v, (n4, v)
json.dump({'name': sys.argv[1], 'B': B, 'L': L, 'chi': pat(c), 'tau': pat(t), 'lift': B4, 'modulus': 4 * L, 'count': n4}, open('even4_18-%s.json' % sys.argv[1], 'w'))
