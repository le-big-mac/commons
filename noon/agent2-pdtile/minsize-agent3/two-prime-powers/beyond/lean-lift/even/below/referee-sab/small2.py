# small2.py -- referee sab, second look: quotients read off np-star.tsv (revised), and small sums
from fractions import Fraction as F
rows = [l.rstrip('\n').split('\t') for l in open('/home/agent3/lean/lift-check/even/below/sa/np-star.tsv')]
hdr, rows = rows[0], [r for r in rows[1:] if r[0].isdigit()]
R = [r for r in rows if 26 <= int(r[0]) <= 200]
print('rows 26..200:', len(R))
q = [(F(int(r[18]), int(r[1])), int(r[0])) for r in R]
print('NP°/NP*: least %.4f at %d, largest %.4f at %d' % (float(min(q)[0]), min(q)[1], float(max(q)[0]), max(q)[1]))
q = [(F(int(r[23]), int(r[1])), int(r[0])) for r in R]
print('NP* with X_5 as a sum of maxima over NP*: largest %.4f at %d; equal to NP* at m = %s; values at 28, 40: %s' % (
    float(max(q)[0]), max(q)[1], [m for x, m in q if x == 1], [r[23] for r in R if r[0] in ('28', '40')]))
q = [(max(float(r[19]), float(r[20])), int(r[0])) for r in R]
print('NP° over the smaller number of (S1): at 26: %.4f; largest for m >= 28: %.4f at %d' % (q[0][0], max(q[1:])[0], max(q[1:])[1]))
print('first m with a tail term in the file:', next(r[0] for r in rows if float(r[16]) > 0))
print('107760 + 8192 + 2592 + 32 + 2 =', 107760 + 8192 + 2592 + 32 + 2, '; 118578 - 108432 =', 118578 - 108432, '; 118578 - 107760 =', 118578 - 107760, '; 14816 - 8192 =', 14816 - 8192, '; 6624/145308 = %.4f' % (6624 / 145308))
print('5.5e-5 + 2.4e-6 =', float(F(55, 10**6) + F(24, 10**7)), '; half of 0.0000574 =', float(F(574, 10**7) / 2))
old = [l.rstrip('\n').split('\t') for l in open('/home/agent3/lean/lift-check/even/below/sa/np-star.as-returned.tsv')]
old = {r[0]: r for r in old[1:] if r[0].isdigit()}
dif = [(r[0], i) for r in rows for i in range(18) if r[0] in old and r[i] != old[r[0]][i]]
print('cells of the first 18 columns that differ from the file as returned:', len(dif), 'in rows', sorted({a for a, b in dif}))
