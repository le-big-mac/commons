"""R884: a climb for the number of bad signings among multisets with first split (8,8,4) on Z_4725, from the built multiset with
33456 (cand12.py).  Moves: one pair (or one element) gets, modulo one prime power of the modulus, the residue of another element or
a random one (the residue modulo 3 kept).  ASSERTED for every multiset counted: at most 34044 outside F_0; |III \\ F_0| <= 4512;
|S'| <= 800; |N'| <= 2178.  usage: climb_row.py SEED SECONDS"""
import sys, time, random
import lib20
from pieces import pieces
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed)
n = 4725; C12 = [135, 135, 650, 650, 1351, 1351, 1627, 1627, 1678, 1678, 1729, 1729, 2655, 2655, 3350, 3350, 3690, 3690, 4320, 4320]
def crt(res):
    x, M = 0, 1
    for q, r in res:
        t = ((r - x) * pow(M, -1, q)) % q; x += M * t; M *= q
    return x % M
def move(B):
    qs = [q for p, q in lib20.ppfac(n)]; B = list(B); q = rng.choice(qs); t = rng.randrange(20)
    grp = [u for u in range(20) if B[u] == B[t]] if rng.random() < 0.75 else [t]
    if q % 3 == 0: r = B[t] % 3 + 3 * (B[rng.randrange(20)] % q // 3 if rng.random() < 0.6 else rng.randrange(q // 3))
    else: r = B[rng.randrange(20)] % q if rng.random() < 0.6 else rng.randrange(q)
    for u in grp: B[u] = crt([(n // q, B[u] % (n // q)), (q, r)])
    return B
def val(B):
    p = pieces(B, n)
    if sorted(p['split']) != [4, 8, 8]: return None, p
    assert p['bad'] <= 34044 and p['III'] <= 4512 and p['S'] <= 800 and p['Np'] <= 2178, (B, p)
    return p['bad'], p
t0 = time.time(); cnt = 0; best = (0, None, None); starts = 0; eq = 0
while time.time() - t0 < secs:
    B = list(C12); cur, p = val(B); cnt += 1; starts += 1; slack = rng.choice((0, 0, 40, 200))
    for _ in range(40):
        if time.time() - t0 > secs: break
        B2 = move(B); v2, p2 = val(B2); cnt += 1
        if v2 is None: continue
        if v2 > best[0]: best = (v2, sorted(B2), p2)
        if v2 == 33456 and sorted(B2) != sorted(C12): eq += 1
        if v2 >= cur - slack: B, cur = B2, v2
print('seed %d: %d walks from the multiset with 33456, %d multisets counted in %d seconds on Z_%d; no assertion failed; the largest number of bad signings outside F_0 met: %d (other multisets with 33456 met: %d)' % (seed, starts, cnt, int(time.time() - t0), n, max(best[0], 33456), eq))
if best[0] > 33456: print('ABOVE 33456:', best)
