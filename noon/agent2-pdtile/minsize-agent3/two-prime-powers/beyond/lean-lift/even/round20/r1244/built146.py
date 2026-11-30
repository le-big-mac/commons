"""R1244: is 36 * 146 = 5256 attained in Lemma III12?  The class C is T12's multiset with 1078 (two elements at each of
5, 22, 26, 27, 29, 38 on Z_45), multiplied by 3, on Z_135 or Z_945; Y is one element four times (residue 1 modulo 3),
Z one element four times (residue 2 modulo 3), so that all 36 pairs of sum-0 signings of Y and Z are bad at every divisor.
(1) Z_135: all 25 choices of the residues of y and z modulo 5.  (2) Z_945: residues modulo 7 of the six pairs of C and
of y, z at random (and all 25 choices modulo 5 for each), SECONDS seconds; the best total is kept.
Every multiset goes through p20.pieces(check=True) (the assertions of Lemmas III12 and W20 (1)); ASSERTED here: |O*(C)| = 146,
|III outside F_0 and N'| <= 5256, W <= 600, |N'| <= 2178, bad outside F_0 <= 34368.   usage: built146.py SEED SECONDS"""
import sys, time, random
import p20
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed)
C45 = [5, 22, 26, 27, 29, 38]
def crt(res):
    x, M = 0, 1
    for q, r in res:
        t = ((r - x) * pow(M, -1, q)) % q; x += M * t; M *= q
    return x
def make(n, y5, z5, r7=None):
    B = []
    for k, c in enumerate(C45):
        res = [(27, (3 * c) % 27), (5, (3 * c) % 5)] + ([(7, r7[k])] if r7 else [])
        B += [crt(res)] * 2
    B += [crt([(27, 1), (5, y5)] + ([(7, r7[6])] if r7 else []))] * 4
    B += [crt([(27, 2), (5, z5)] + ([(7, r7[7])] if r7 else []))] * 4
    return B
def run(n, B):
    r = p20.pieces(B, n, check=True); assert r['split'] == (12, 4, 4) and r['Ostar'] == 146, (B, r['split'], r['Ostar'])
    assert r['III-N'] <= 5256 and r['WY'] <= 600 and r['WZ'] <= 600 and r['N'] <= 2178 and r['out'] <= 34368, (B, n)
    return r
keys = ('out', 'E', 'S', 'N', 'III', 'III-N', 'SuN', 'rest', 'WY', 'WZ')
best = (0, None); best3 = (0, None); cnt = 0
for y5 in range(5):
    for z5 in range(5):
        B = make(135, y5, z5); r = run(135, B); cnt += 1
        print('Z_135 y = %d, z = %d modulo 5, classes modulo 5 %s: %s' % (y5, z5, p20.cl(B, 5), {k: r[k] for k in keys}))
        if r['out'] > best[0]: best = (r['out'], (135, sorted(B), {k: r[k] for k in keys}))
        if r['III-N'] > best3[0]: best3 = (r['III-N'], (135, sorted(B), {k: r[k] for k in keys}))
t0 = time.time()
while time.time() - t0 < secs:
    r7 = [rng.randrange(7) for _ in range(8)]
    if rng.random() < 0.5:
        sh = rng.choice([[0, 1, 2, 3, 4, 5, 6, 6], [0, 0, 1, 2, 3, 4, 5, 6], [0, 0, 1, 1, 2, 3, 4, 5], [0, 1, 2, 3, 4, 5, 6, 0]]); rng.shuffle(sh) if rng.random() < 0.7 else None; r7 = sh
    B = make(945, rng.randrange(5), rng.randrange(5), r7); r = run(945, B); cnt += 1
    if r['out'] > best[0]: best = (r['out'], (945, sorted(B), {k: r[k] for k in keys}))
    if r['III-N'] > best3[0]: best3 = (r['III-N'], (945, sorted(B), {k: r[k] for k in keys}))
print('seed %d: %d multisets with |O*(C)| = 146 (asserted), no assertion failed' % (seed, cnt))
print('largest |III outside F_0 and N\'|: %d at %s' % best3); print('largest number of bad signings outside F_0: %d at %s' % best)
