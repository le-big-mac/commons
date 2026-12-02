"""Referee r20ha: named multisets (the text's, U22's) and variations of them, through refcount.check.
usage: refnamed.py MODE SECONDS [SEED]
 named : the text's multiset of s5check.out; its ten17-126 (a heavy B with a value of eta taken twice); U22's referee's multiset (Z_1785)
 var17 : the twenty-two elements A of U22's referee's multiset (Exc(A) = two signings with minimal divisors 5 and 119): every two
         elements of A as P; P' congruent to P modulo 7 and modulo 17 straight or crosswise; modulo 5: congruent to P if P lies in one
         class (B heavy, Statement 3), shifted by one class if not (Statement 2), and also shifted for pairs inside one class (Statement 2)
 kind2 : U22's A on Z_25025 with minimal divisors 175 and 143 under (10,4,4,2,2): every two elements of one class modulo 5 as P,
         P' congruent to P straight modulo 175 and crosswise modulo 143, or the other way round (modulus 75075)
 kind14: referee u22b's A (14,2,2,2,2) on Z_25025 with |Exc| = 8 (minimal divisors 91 and 275): the same with 275 and 91"""
import sys, time, itertools
import numpy as np
from refcount import check, crt
from reffam import line

REF_C = [630, 651, 63, 1260, 672, 84, 1281, 693, 105, 1302, 126, 1323, 1326, 735, 147, 153, 756, 765, 1377, 816]
REF_P = [85, 49]; REF_PP = [1715, 1394]
A2 = [275, 550, 825, 2977, 5057, 5654, 7106, 7735, 7826, 8382, 9906, 12650, 12925, 13200, 14476, 15470, 15752, 16380, 17028, 21229, 23153, 24115]
A14 = [1078, 3500, 4004, 4851, 4851, 5075, 6650, 7777, 7777, 8225, 8360, 8503, 9800, 14795, 15225, 16800, 17655, 18375, 19950, 20229, 21525, 24090]

def run(tag, C, P, Pp, n, stat):
    try:
        r = check(C, P, Pp, n, tag)
    except AssertionError as e:
        print('SKIP %s: %s' % (tag, e), flush=True); return None
    stat[0] += 1; stat[1] += len(r['fails'])
    print(line(tag, r, C, P, Pp), flush=True)
    return r

def variations(A, m, straight, cross, seconds, stat, t0, also_shift5=False, rng=None, sample=None):
    """A: twenty-two residues modulo m (prime to 3); for two elements x, y of A as P: C = the rest (0 mod 3), P (1 mod 3),
    P' (2 mod 3) congruent to (x, y) modulo `straight` and to (y, x) modulo `cross` (straight * cross = m)"""
    n = 3 * m; pairs = list(itertools.combinations(range(22), 2))
    if rng is not None: rng.shuffle(pairs)
    for (ix, iy) in pairs:
        if time.time() - t0 > seconds: return
        x, y = A[ix], A[iy]; same5 = (x - y) % 5 == 0
        if sample == 'same5' and not same5: continue
        rest = [A[k] for k in range(22) if k not in (ix, iy)]
        C = [crt([0, a % m], [3, m]) for a in rest]; P = [crt([1, x % m], [3, m]), crt([1, y % m], [3, m])]
        q1 = crt([x % straight, y % cross], [straight, cross]) if cross > 1 else x % m
        q2 = crt([y % straight, x % cross], [straight, cross]) if cross > 1 else y % m
        Pp = [crt([2, q1], [3, m]), crt([2, q2], [3, m])]
        run('pair %d,%d straight %d cross %d %s' % (ix, iy, straight, cross, 'P in one class' if same5 else 'P in two classes'), C, P, Pp, n, stat)
        if also_shift5:
            # P' moved by one class modulo 5 (all other residues kept): P, P' not congruent modulo 5
            m5 = m // 5; sh = m5 * pow(m5, -1, 5)
            Pp2 = [crt([2, (q1 + sh) % m], [3, m]), crt([2, (q2 + sh) % m], [3, m])]
            run('pair %d,%d straight %d cross %d shifted modulo 5' % (ix, iy, straight, cross), C, P, Pp2, n, stat)

if __name__ == '__main__':
    mode = sys.argv[1]; seconds = float(sys.argv[2]); seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    rng = np.random.default_rng(seed); t0 = time.time(); stat = [0, 0]
    if mode == 'named':
        run('s5check first multiset', [453, 228, 183, 183, 138, 138, 18, 168, 474, 174, 504, 354, 426, 501, 231, 381, 57, 57, 465, 315], [373, 373], [23, 23], 525, stat)
        run('ten17-126', [105, 210, 6579, 3654, 840, 945, 4200, 4305, 7752, 7803, 1953, 4935, 4977, 8001, 5040, 5406, 8400, 5457, 5607, 5670], [4726, 5656], [6251, 7106], 8925, stat)
        run('ref-u22a', REF_C, REF_P, REF_PP, 1785, stat)
    elif mode == 'var17':
        A = [x % 595 for x in REF_C + REF_P]
        for (st, cr) in ((595, 1), (35, 17), (85, 7), (5, 119)):
            variations(A, 595, st, cr, seconds, stat, t0, also_shift5=True, rng=rng)
    elif mode == 'kind2':
        for (st, cr) in ((175, 143), (143, 175)):
            variations(A2, 25025, st, cr, seconds, stat, t0, rng=rng, sample='same5')
    elif mode == 'kind14':
        for (st, cr) in ((275, 91), (91, 275)):
            variations(A14, 25025, st, cr, seconds, stat, t0, rng=rng, sample='same5')
    print('END %s: multisets counted %d (each over all 16777216 signings, every divisor); failed assertions %d; %.0f s' % (mode, stat[0], stat[1], time.time() - t0))
