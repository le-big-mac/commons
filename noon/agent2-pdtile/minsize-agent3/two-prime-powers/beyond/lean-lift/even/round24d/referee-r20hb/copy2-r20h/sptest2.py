"""R20h: more families for sptest.analyse (the same assertions; see the head of sptest.py).
 nine      9 in the modulus with the class of twenty parted (8,6,6) modulo 9 and each pair congruent modulo 9, so that W is large
 level2    the level of 5 is the second: B in one class modulo 5, the list modulo 25 (Z_525)
 notheavy  B not heavy: a heavy build with one or two elements of C moved to other classes modulo 5, or residues modulo 5 at random
 seventeen U22's referee's A on Z_595 (list (6,6,4,4,2), two signings of kind 17 in Exc(A)) with every choice of two of its
           elements as P and a pair P' congruent to P modulo 5 and modulo 119 (straight or crosswise), on Z_1785; and the
           referee's own multiset first (expected there: |S| = 7202, two values of eta taken twice)
 mixed     the families of sptest.py on Z_105 and Z_1155 with all four choices at 7
 cross     Z_1155: A = C + P one full group (4,4,4,4,2,2,2) modulo 7 and (2^11) modulo 11, the elements of P in two classes of each,
           P' congruent to P straight modulo one of 7, 11 and crosswise modulo the other (an attempt at two signings with one eta)
usage: sptest2.py FAMILY SEED COUNT [SECONDS]"""
import sys, time
import numpy as np
from sptest import analyse, build, show, crt
from lib20h import *
REF = [630, 651, 63, 1260, 672, 84, 1281, 693, 105, 1302, 126, 1323, 1326, 735, 147, 153, 756, 765, 1377, 816, 85, 49, 1715, 1394]   # U22, after Statement 5: referee u22a's, on Z_1785
def run(C, P, Pp, n, label, note):
    try:
        o = analyse(C, P, Pp, n, label=label)
    except AssertionError as ex:
        print('FAIL %s: C = %s, P = %s, P\' = %s on Z_%d (%s)' % (ex, C, P, Pp, n, note), flush=True); raise
    print(show(o) + '; %s; C = %s, P = %s, P\' = %s' % (note, C, P, Pp), flush=True)
    return o
if __name__ == '__main__':
    fam = sys.argv[1]; seed = int(sys.argv[2]); count = int(sys.argv[3]); limit = float(sys.argv[4]) if len(sys.argv) > 4 else 780.0
    rng = np.random.default_rng(seed); t0 = time.time(); done = 0
    print('family %s, seed %d' % (fam, seed), flush=True)
    placements = []
    for l in HEAVY24:
        ss = sorted(set(l), reverse=True)
        for sa in ss:
            if sa >= 4: placements.append((l, 'in', dict(sa=sa)))
        placements.append((l, 'same', {})); placements.append((l, 'splitdiff', {})); placements.append((l, 'onesplit', dict(sa=ss[0])))
        for x in ss:
            for y in ss:
                if x != y or l.count(x) > 1: placements.append((l, 'two', dict(sa=x, sb=y)))
    if fam == 'ref':
        C = REF[:20]; P = REF[20:22]; Pp = REF[22:]
        o = run(C, P, Pp, 1785, 'ref-u22a', 'U22\'s referee\'s multiset')
        assert o['S'] == 7202 and o['dblA'] == 4 and o['NpA'] == 7200, 'the referee\'s numbers'
        print('the referee\'s numbers are met: |S| = 7202, |N\'(A)| = 7200, four signings of S share their eta with another (two values of eta taken twice) (asserted)')
        done = 1
    while done < count and time.time() - t0 < limit and fam != 'ref':
        if fam == 'nine':
            l, kind, kw = placements[int(rng.integers(len(placements)))] if done % 2 else [((8,4,4,4,4), 'in', dict(sa=4)), ((10,4,4,4,2), 'in', dict(sa=4)), ((6,6,6,4,2), 'in', dict(sa=4)), ((8,6,4,4,2), 'in', dict(sa=4)), ((8,4,4,4,4), 'in', dict(sa=8)), ((8,4,4,4,4), 'same', {})][(done // 2) % 6]
            C, P, Pp = build(rng, 105, l, kind, seven='full', **kw)
            r9 = [0] * 8 + [3] * 6 + [6] * 6; r9 = [r9[k] for k in rng.permutation(20)]
            C = [crt([r9[k], C[k] % 35], [9, 35]) for k in range(20)]; P = [crt([1, x % 35], [9, 35]) for x in P]; Pp = [crt([2, x % 35], [9, 35]) for x in Pp]
            run(C, P, Pp, 315, 'nine-%d-%d' % (seed, done), 'seven full, C (8,6,6) modulo 9')
        elif fam == 'level2':
            l, kind, kw = placements[int(rng.integers(len(placements)))]
            C, P, Pp = build(rng, 105, l, kind, seven=('full', 'eq', 'pairs')[done % 3], **kw); c = int(rng.integers(5))
            f = lambda x: crt([x % 3, c + 5 * (x % 5), x % 7], [3, 25, 7])
            o = run([f(x) for x in C], [f(x) for x in P], [f(x) for x in Pp], 525, 'level2-%d-%d' % (seed, done), 'the list modulo 25')
            assert o['i'] == 2
        elif fam == 'notheavy':
            how = done % 3
            l, kind, kw = placements[int(rng.integers(len(placements)))]
            C, P, Pp = build(rng, 105, l, kind, seven=('full', 'eq')[done % 2], **kw)
            if how == 2:
                C = [crt([0, int(rng.integers(5)), x % 7], [3, 5, 7]) for x in C]; note = 'the residues of C modulo 5 at random'
            else:
                for _ in range(1 + how):
                    k = int(rng.integers(20)); C[k] = crt([0, (C[k] % 5 + 1 + int(rng.integers(4))) % 5, C[k] % 7], [3, 5, 7])
                note = '%d element(s) of C moved modulo 5' % (1 + how)
            o = run(C, P, Pp, 105, 'notheavy-%d-%d' % (seed, done), note)
        elif fam == 'seventeen':
            A = [x % 595 for x in REF[:22]]
            pairs = [(x, y) for x in range(22) for y in range(x + 1, 22)]
            if done >= 2 * len(pairs): break
            x, y = pairs[done // 2]; cross = done % 2
            Cc = [crt([0, A[k]], [3, 595]) for k in range(22) if k not in (x, y)]; P = [crt([1, A[x]], [3, 595]), crt([1, A[y]], [3, 595])]
            # P' congruent to P modulo 5 (element by element) and modulo 119 (straight or crosswise)
            src = (A[y], A[x]) if cross else (A[x], A[y])
            Pp = [crt([2, A[x] % 5, src[0] % 119], [3, 5, 119]), crt([2, A[y] % 5, src[1] % 119], [3, 5, 119])]
            run(Cc, P, Pp, 1785, 'seventeen-%d' % done, 'P = elements %d, %d of the referee\'s A, P\' %s modulo 119' % (x, y, 'crosswise' if cross else 'straight'))
        elif fam == 'mixed':
            l, kind, kw = placements[done % len(placements)]
            n = (105, 1155)[(done // len(placements)) % 2]; seven = ('full', 'eq', 'pairs', 'rand')[int(rng.integers(4))]
            C, P, Pp = build(rng, n, l, kind, seven=seven, **kw)
            run(C, P, Pp, n, 'mixed-%d-%d' % (seed, done), 'seven %s' % seven)
        elif fam == 'cross':
            # Z_1155: A = C + P is one full group (4,4,4,4,2,2,2) modulo 7 and one full group (2^11) modulo 11, the two elements of P in two
            # classes of each; P' is congruent to P modulo 7 element by element and modulo 11 crosswise (or the other way round)
            l, kind, kw = placements[int(rng.integers(len(placements)))]
            C, P, Pp = build(rng, 105, l, kind, seven='rand', **kw)
            s7 = [int(v) for v in rng.permutation(7)]; r7 = [s7[k] for k in (0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 5, 5, 6, 6)]
            while True:
                perm = rng.permutation(22); r7A = [r7[k] for k in perm]
                if r7A[20] != r7A[21]: break
            s11 = [int(v) for v in rng.permutation(11)]
            while True:
                perm = rng.permutation(22); r11A = [s11[k // 2] for k in perm]
                if r11A[20] != r11A[21]: break
            A = C + P; A = [crt([A[k] % 3, A[k] % 5, r7A[k], r11A[k]], [3, 5, 7, 11]) for k in range(22)]
            sw = done % 2
            Pp = [crt([2, Pp[0] % 5, r7A[20 + sw], r11A[21 - sw]], [3, 5, 7, 11]), crt([2, Pp[1] % 5, r7A[21 - sw], r11A[20 + sw]], [3, 5, 7, 11])]
            run(A[:20], A[20:], Pp, 1155, 'cross-%d-%d' % (seed, done), 'A (4,4,4,4,2,2,2) modulo 7 and (2^11) modulo 11, P\' crosswise modulo %d' % (7 if sw else 11))
        else: raise SystemExit('unknown family')
        done += 1
    print('multisets counted: %d (each over all 16777216 signings); failed assertions: 0; %.0f s' % (done, time.time() - t0))
