"""Role R1644, test run (d): the row's best structure with single elements and with second levels.
 d1  the best multiset with a level of 11: (4,2^10) at 11 (Y split into two pairs at 11), on Z_93555
 d2  every move of ONE element's residue modulo 7 from the best multiset (144 multisets of single elements, Z_8505)
 d4  the best multiset with all twenty-four residues lifted at random to modulo 25 (Z_42525)
 d5  the best multiset with all twenty-four residues lifted at random to modulo 49 (Z_59535)
 d6  the class of sixteen with |Z(C)| = 2218 of Z20's part 3 (T16's Remark E664' lifted by referee z20b), tripled, with
     two constant classes of four: Lemma III16 with a class above 2208
Every statement is ASSERTED by cnt1644.analyse.
usage: run_d.py part seed"""
import sys, random
import cnt1644
part = sys.argv[1]; rnd = random.Random(int(sys.argv[2]))
def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        q = n // m; x += r * q * pow(q, -1, m)
    return x % n
X = [978, 3165, 3189, 3402, 3648, 5112, 5850, 8319]
C0 = [x for x in X for _ in (0, 1)]; Y0 = [3646] * 4; Z0 = [8021] * 4
BEST = 500810
if part == 'd1':
    # classes at 11: Z one class of four; the eight pairs of C and two pairs of Y the ten classes of two
    c11 = [k for k in range(1, 9) for _ in (0, 1)]; y11 = [9, 9, 10, 10]; z11 = [0, 0, 0, 0]
    r = cnt1644.analyse(8505 * 11, [crt([a, b], [8505, 11]) for a, b in zip(C0, c11)], [crt([a, b], [8505, 11]) for a, b in zip(Y0, y11)], [crt([a, b], [8505, 11]) for a, b in zip(Z0, z11)], 'd1 best with (4,2^10) at 11')
    print('d1: %d outside sum 0, %+d against the best known %d' % (r['outside'], r['outside'] - BEST, BEST))
if part == 'd2':
    best = (0, None); hist = {}
    B0 = C0 + Y0 + Z0
    for k in range(24):
        for r7 in range(7):
            if r7 == B0[k] % 7: continue
            B = list(B0); B[k] = crt([B0[k] % 1215, r7], [1215, 7])
            r = cnt1644.analyse(8505, B[:16], B[16:20], B[20:], 'move', verbose=False)
            hist[r['outside']] = hist.get(r['outside'], 0) + 1
            if r['outside'] > best[0]: best = (r['outside'], (k, r7), (r['E'], r['S'], r['IIIo'], r['Np']))
    print('d2: 144 moves of one element modulo 7 from the best multiset: the largest count outside sum 0 is %d (%+d against %d), element %d to residue %d, pieces %s; counts met: %s' % (best[0], best[0] - BEST, BEST, best[1][0], best[1][1], best[2], sorted(hist.items(), reverse=True)))
if part == 'd4':
    for t in range(4):
        B = [crt([b % 243, b % 5 + 5 * rnd.randrange(5), b % 7], [243, 25, 7]) for b in C0 + Y0 + Z0]
        r = cnt1644.analyse(243 * 25 * 7, B[:16], B[16:20], B[20:], 'd4 random lift to 25, number %d' % t)
        print('d4.%d: %d outside sum 0, %+d against %d' % (t, r['outside'], r['outside'] - BEST, BEST))
if part == 'd5':
    for t in range(4):
        B = [crt([b % 243, b % 5, b % 7 + 7 * rnd.randrange(7)], [243, 5, 49]) for b in C0 + Y0 + Z0]
        r = cnt1644.analyse(243 * 5 * 49, B[:16], B[16:20], B[20:], 'd5 random lift to 49, number %d' % t)
        print('d5.%d: %d outside sum 0, %+d against %d' % (t, r['outside'], r['outside'] - BEST, BEST))
if part == 'd6':
    C = [0, 0, 2, 3, 83, 87, 91, 164, 246, 249, 262, 325, 325, 326, 334, 343]
    n = 1215
    for yy, zz in ((1, 2), (4, 8), (7, 14), (16, 17)):
        r = cnt1644.analyse(n, [3 * c for c in C], [yy] * 4, [zz] * 4, 'd6 the class with 2218, tripled, Y = %d four times, Z = %d four times' % (yy, zz))
        assert r['ZC'] == 2218 and r['IIIo'] == 36 * 2218
    print('d6: |Z(C)| = 2218 and III outside N\' = 36*2218 = %d in the four multisets' % (36 * 2218))
print('run (d) part %s: every assertion passed' % part)
