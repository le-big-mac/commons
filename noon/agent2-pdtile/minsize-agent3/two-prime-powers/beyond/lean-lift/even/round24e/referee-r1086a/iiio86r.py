# Referee's count of III deg at the level of the triple: for X, Y, Z on Z_n (n = 3^K M) let B be the multiset of
# twenty-four elements with the classes 3X, 3Y + 1, 3Z + 2 modulo 3^(K+1) and the residues of X, Y, Z modulo M
# (row86r.lift).  A signing (eta, kappa, lambda) of B is in III exactly if the three parts are bad at one
# divisor 3^v e of n with v >= 1; it is in N(B) exactly if the whole is bad at some e | M.
# usage: iiio86r.py one jX v6 aY vZ "yres" "zres"   |  iiio86r.py ysearch jX v6 aY vZ R  |  iiio86r.py zsearch ... | orders "yres" "zres"
import sys, time, itertools
import numpy as np
from rlib86 import divisors, v3, forms, signs, sums, bad_set, crt
from tri86r import fam, count_T


def prep(elems, n):
    return {d: bad_set(elems, d) for d in divisors(n)}


def iiio(X, Y, Z, n, PX=None, PZ=None):
    K = v3(n)
    M = n // 3 ** K
    PX = PX or prep(X, n)
    PZ = PZ or prep(Z, n)
    PY = prep(Y, n)
    cand = np.zeros((1024, 256, 64), dtype=bool)
    for d in divisors(n):
        if v3(d) == 0:
            continue
        ix, iy, iz = np.nonzero(PX[d])[0], np.nonzero(PY[d])[0], np.nonzero(PZ[d])[0]
        if len(ix) and len(iy) and len(iz):
            cand[np.ix_(ix, iy, iz)] = True
    i, j, k = np.nonzero(cand)
    s = sums(10)[i] + sums(8)[j] + sums(6)[k]
    keep = s != 0
    i, j, k = i[keep], j[keep], k[keep]
    IIIF = len(i)
    inN = np.zeros(len(i), dtype=bool)
    for e in divisors(M):
        if e == 1:
            continue
        F = forms(X + Y + Z, e)
        VX, VY, VZ = signs(10) @ F[:10], signs(8) @ F[10:18], signs(6) @ F[18:]
        inN |= ~((VX[i] + VY[j] + VZ[k]).any(axis=1))
    return IIIF, int((~inN).sum())


def main():
    mode = sys.argv[1]
    t0 = time.time()
    K, M = 5, 5
    n = 3 ** K * M
    if mode == 'one':
        jX, v6, aY, vZ = [int(a) for a in sys.argv[2:6]]
        yres, zres = eval(sys.argv[6]), eval(sys.argv[7])
        X, Y, Z = fam(jX, v6, aY, vZ, K, M, [0, 1, 2, 3, 4], yres, zres)
        a, b = iiio(X, Y, Z, n)
        r = count_T(X, Y, Z, n)
        print('order %s yres %s zres %s: X %s Y %s Z %s on Z_%d' % ((jX, v6, aY, vZ), yres, zres, X, Y, Z, n))
        print('   III outside sum 0: %d; III deg: %d; |T| = %d = %d + %d + %d; frame %d' % (a, b, r['T'], r['A'], r['B'], r['C'], r['bA'] + r['bB'] + r['bC1'] + r['t2'] + r['t3']))
        assert b <= r['T'] <= 61472
    elif mode == 'ysearch':
        jX, v6, aY, vZ = [int(a) for a in sys.argv[2:6]]
        R = int(sys.argv[6])                      # residues 0..R-1 modulo 5 for the elements of Y
        zres = eval(sys.argv[7]) if len(sys.argv) > 7 else [0] * 6
        X, Y0, Z = fam(jX, v6, aY, vZ, K, M, [0, 1, 2, 3, 4], [0] * 8, zres)
        PX, PZ = prep(X, n), prep(Z, n)
        fours = list(itertools.combinations_with_replacement(range(R), 4))
        prs = list(itertools.combinations_with_replacement(range(R), 2))
        vals = {}
        cnt = 0
        for f in fours:
            for a in range(len(prs)):
                for b in range(a, len(prs)):
                    yres = list(f) + list(prs[a]) + list(prs[b])
                    X, Y, Z = fam(jX, v6, aY, vZ, K, M, [0, 1, 2, 3, 4], yres, zres)
                    IIIF, o = iiio(X, Y, Z, n, PX, PZ)
                    cnt += 1
                    vals.setdefault(o, []).append((yres, IIIF))
        print('order %s, Z residues %s, the residues of Y modulo 5 among 0..%d: %d multisets of residues' % ((jX, v6, aY, vZ), zres, R - 1, cnt))
        for o in sorted(vals, reverse=True)[:8]:
            print('   III deg = %d: %d choices, the first: %s' % (o, len(vals[o]), vals[o][:3]))
    elif mode == 'ysearch35':
        # two primes: Z_(3^5 * 35); X five pairs in the five classes of 5 and in one class of 7 (ten equal signs are bad
        # at 5 and at 35); Z in one class modulo 35; the elements of Y with residues (0 or 1 modulo 5, 0 or 1 modulo 7)
        jX, v6, aY, vZ = [int(a) for a in sys.argv[2:6]]
        M = 35
        n = 3 ** K * M
        xres = [crt([(i, 5), (0, 7)]) for i in range(5)]
        V = [crt([(a, 5), (b, 7)]) for a in (0, 1) for b in (0, 1)]
        X, Y0, Z = fam(jX, v6, aY, vZ, K, M, xres, [0] * 8, [0] * 6)
        PX, PZ = prep(X, n), prep(Z, n)
        fours = list(itertools.combinations_with_replacement(range(4), 4))
        prs = list(itertools.combinations_with_replacement(range(4), 2))
        vals = {}
        cnt = 0
        done = True
        for f in fours:
            for a in range(len(prs)):
                for b in range(a, len(prs)):
                    if time.time() - t0 > 560:
                        done = False
                        break
                    yres = [V[i] for i in list(f) + list(prs[a]) + list(prs[b])]
                    X, Y, Z = fam(jX, v6, aY, vZ, K, M, xres, yres, [0] * 6)
                    IIIF, o = iiio(X, Y, Z, n, PX, PZ)
                    cnt += 1
                    vals.setdefault(o, []).append((yres, IIIF))
        print('order %s on Z_%d, X in one class of 7, Z in one class of 35, the residues of Y (0 or 1 modulo 5, 0 or 1 modulo 7): %d multisets of residues counted%s' % (
            (jX, v6, aY, vZ), n, cnt, '' if done else ' (STOPPED by the time limit: not all)'))
        for o in sorted(vals, reverse=True)[:8]:
            print('   III deg = %d: %d choices, the first: %s' % (o, len(vals[o]), vals[o][:2]))
    elif mode == 'zsearch':
        jX, v6, aY, vZ = [int(a) for a in sys.argv[2:6]]
        yres = eval(sys.argv[6])
        R = int(sys.argv[7])
        prs = list(itertools.combinations_with_replacement(range(R), 2))
        vals = {}
        cnt = 0
        for a in range(len(prs)):
            for b in range(len(prs)):
                for c in range(b, len(prs)):
                    zres = list(prs[a]) + list(prs[b]) + list(prs[c])
                    X, Y, Z = fam(jX, v6, aY, vZ, K, M, [0, 1, 2, 3, 4], yres, zres)
                    IIIF, o = iiio(X, Y, Z, n)
                    cnt += 1
                    vals.setdefault(o, []).append((zres, IIIF))
        print('order %s, Y residues %s, the residues of Z modulo 5 among 0..%d: %d choices' % ((jX, v6, aY, vZ), yres, R - 1, cnt))
        for o in sorted(vals, reverse=True)[:8]:
            print('   III deg = %d: %d choices, the first: %s' % (o, len(vals[o]), vals[o][:3]))
    elif mode == 'orders':
        yres, zres = eval(sys.argv[2]), eval(sys.argv[3])
        vals = {}
        for jX in range(1, 6):
            for v6 in range(jX + 1, 6):
                for aY in range(1, 6):
                    for vZ in range(1, 6):
                        X, Y, Z = fam(jX, v6, aY, vZ, K, M, [0, 1, 2, 3, 4], yres, zres)
                        IIIF, o = iiio(X, Y, Z, n)
                        vals.setdefault(o, []).append((jX, v6, aY, vZ))
        print('Y residues %s, Z residues %s, all 250 orders (j_X, v_6, a_Y, v_Z):' % (yres, zres))
        for o in sorted(vals, reverse=True)[:6]:
            print('   III deg = %d: %s' % (o, vals[o]))
    print('%d s' % (time.time() - t0))


main()
