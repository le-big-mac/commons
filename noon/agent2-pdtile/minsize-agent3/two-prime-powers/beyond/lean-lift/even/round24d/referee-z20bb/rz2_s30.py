"""Referee z20bb, second look: Statement 3^0 (sixteen elements, no hypothesis at 5) counted with my own counter.
Walks from the class of sixteen of record20 (Z_2835) and from Z20's control of sixteen (Z_15, here on Z_945);
single residues modulo 5, modulo 7 or the higher digits of 3 are changed.  For every multiset met with three
classes at its split level the program ASSERTS (through a list that must stay empty): |Z| <= 2208 if the 3-split
is not (6,6,4); for (6,6,4): |Z| <= 1872 + 336 + |Y| and |Y| <= 18.   usage: rz2_s30.py SEED SECONDS"""
import sys
import io
import time
import random
import contextlib

_argv = sys.argv[:]
sys.argv = ['x', '0', '0']
with contextlib.redirect_stdout(io.StringIO()):
    import rz_sixteen as SX
sys.argv = _argv
from rz_lib import vp

seed = int(sys.argv[1])
limit = float(sys.argv[2])
rng = random.Random(seed)
REC = [36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598]
C16 = [b for b in REC if b % 3 == 0]
CTRL = [0, 0, 1, 2, 3, 4, 6, 7, 8, 9, 10, 10, 11, 12, 13, 14]


def crt(parts):
    n = 1
    for _, mm in parts:
        n *= mm
    x = 0
    for r, mm in parts:
        M = n // mm
        x += (r % mm) * M * pow(M, -1, mm)
    return x % n


STARTS = [('the class of sixteen of record20', 2835, C16), ('the control of sixteen', 945, [crt([(b, 135), (0, 7)]) for b in CTRL])]
bad = 0
tot = 0
best = {}
bestY = 0
n664 = 0
nY = 0
for name, n, B0 in STARTS:
    m3, m5, m7 = 3 ** vp(n, 3), 5 ** vp(n, 5), 7 ** vp(n, 7)
    sp, Z, Y, Z3 = SX.zparts(B0, n)
    print('start:', name, sorted(B0), 'on Z_%d: 3-split %s |Z| = %d |Y| = %d |Z_III| = %d' % (n, sp, Z, Y, Z3), flush=True)
    cur, curB = Z, list(B0)
    t0 = time.time()
    while time.time() - t0 < limit / len(STARTS):
        nb = list(curB)
        for _ in range(rng.choice([1, 1, 2])):
            t = rng.randrange(16)
            b = nb[t]
            r3, r5, r7 = b % m3, b % m5, b % m7
            kind = rng.choice(['5', '7', '3hi', 'copy'])
            if kind == '5':
                r5 = rng.randrange(m5)
            elif kind == '7':
                r7 = rng.randrange(m7)
            elif kind == '3hi':
                low = 3 ** rng.randrange(1, vp(m3, 3))
                r3 = (r3 % low + low * rng.randrange(m3 // low)) % m3
            else:
                o = nb[rng.randrange(16)]
                r5, r7 = o % m5, o % m7
            nb[t] = crt([(r3, m3), (r5, m5), (r7, m7)])
        try:
            sp, Z, Y, Z3 = SX.zparts(nb, n)
        except (IndexError, TypeError):
            continue
        tot += 1
        best[sp] = max(best.get(sp, 0), Z)
        if sp == (6, 6, 4):
            n664 += 1
            if Y:
                nY += 1
                bestY = max(bestY, Y)
            ok = Z <= 1872 + 336 + Y and Y <= 18
        else:
            ok = Z <= 2208
        if not ok:
            bad += 1
            print('VIOLATION', n, nb, sp, Z, Y, flush=True)
        if Z >= cur or (Z >= cur - 60 and rng.random() < 0.3) or rng.random() < 0.03:
            cur, curB = Z, nb
        if rng.random() < 0.005:
            cur, curB = SX.zparts(B0, n)[1], list(B0)
print('SUMMARY seed %d: multisets of sixteen with three classes counted %d; with the 3-split (6,6,4): %d, of them with Y not empty %d (largest |Y| %d); violations %d'
      % (seed, tot, n664, nY, bestY, bad))
print('largest |Z| by 3-split:', sorted(best.items(), key=lambda kv: -kv[1])[:12])
assert bad == 0
print('no violation (asserted)')
