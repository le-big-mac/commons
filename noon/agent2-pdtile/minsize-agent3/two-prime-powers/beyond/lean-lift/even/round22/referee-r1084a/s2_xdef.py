# Remark X against the definition: twenty elements with first split (8,8,4) and twenty-two with (10,10,2), on Z_15, Z_75, Z_105, Z_165;
# every signing, every divisor; S_X, S_Y, S_ZD counted apart.  usage: s2_xdef.py SEED SECONDS
import sys, time, random
from rf_lib import *
from s2_tests import def_counts
seed = int(sys.argv[1]); secs = float(sys.argv[2]); rnd = random.Random(seed); t0 = time.time()
N7 = [(0, 0), (0, 0), (0, 5), (2, 0), (0, 3), (4, 0), (0, 1), (0, 6), (1, 0), (0, 4), (3, 0), (0, 2)]
res = {}
while time.time() - t0 < secs:
    row = rnd.choice(((8, 8, 4), (8, 8, 4), (8, 8, 4), (10, 10, 2)))
    mX, mY, mZ = row; m = mX + mY + mZ
    Xp = list(range(mX)); Yp = list(range(mX, mX + mY)); Zp = list(range(mX + mY, m))
    q = rnd.choice((5, 5, 35, 35, 55, 25)); q5 = 25 if q % 25 == 0 else 5; rest = q // q5
    kind = rnd.choice(('A', 'A', 'B', 'C', 'R', 'n7'))
    if kind == 'n7' and q % 35: kind = 'A'
    pat = [1, 1, 2, 2, 3, 3, 4, 4] if mX == 8 else [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
    c5 = [rnd.randrange(5) for _ in range(m)]
    if kind in ('A', 'B', 'C'):
        big, other = (Xp, Yp) if kind != 'B' else (Yp, Xp)
        for i, p in enumerate(big): c5[p] = pat[i]
        for p in Zp: c5[p] = 0
        om = 'copy' if kind == 'C' else rnd.choice(('zero', 'zero', 'rand'))
        for i, p in enumerate(other): c5[p] = pat[i] if om == 'copy' else (0 if om == 'zero' else rnd.randrange(5))
        if rnd.random() < 0.25: c5[rnd.randrange(m)] = rnd.randrange(5)
    B = []
    pt = N7[:]; rnd.shuffle(pt); tw = Xp + Zp
    for p in range(m):
        r3 = 0 if p < mX else (1 if p < mX + mY else 2)
        rs = [(r3, 3)]
        if kind == 'n7':
            a5, a7 = pt[tw.index(p)] if p in tw else rnd.choice(pt)
            rs += [(a5, 5), (a7, 7)]
        else:
            rs.append((c5[p] + (5 * rnd.choice((0, 0, 1)) if q5 == 25 else 0), q5))
            if rest > 1: rs.append((rnd.choice((0, 0, 0, 1, rnd.randrange(rest))), rest))
        B.append(crt(rs))
    n = 3 * q
    sx, sy, szd, npv = def_counts(n, B, row)
    bx, by, bz, bs = (448, 448, 32, 928) if row == (8, 8, 4) else (1848, 1848, 32, 3728)
    st = res.setdefault(row, dict(multisets=0, failures=0, S_X=0, S_Y=0, S_ZD=0, S=0))
    st['multisets'] += 1; st['S_X'] = max(st['S_X'], sx); st['S_Y'] = max(st['S_Y'], sy); st['S_ZD'] = max(st['S_ZD'], szd); st['S'] = max(st['S'], sx + sy + szd)
    if sx > bx or sy > by or szd > bz or sx + sy + szd > bs:
        st['failures'] += 1; print("FAIL", row, n, B, sx, sy, szd, flush=True)
for row, st in sorted(res.items()):
    print("Remark X, row %s, from the definition (largest values met, each over the run): %s" % (row, st))
print("seconds %d" % (time.time() - t0))
