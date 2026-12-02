# Remark B by the referee's counter: the twelve pairs on Z_8505, Z_42525, Z_467775; and a self-test of the counter.
import sys, time
import numpy as np
import refcore as rc
import placeref as pr

def classes3(B, n):
    j0 = rc.splitlevel(B, n, 3); q = 3 ** j0
    cl = {}
    for b in B:
        cl.setdefault(b % q, []).append(b)
    parts = sorted(cl.values(), key=len, reverse=True)
    assert [len(x) for x in parts] == [10, 8, 6], [len(x) for x in parts]
    return parts

def selftest():
    import random
    rnd = random.Random(5)
    for n in (15, 45, 75, 105, 225, 315):
        for _ in range(3):
            el = [rnd.randrange(n) for _ in range(8)] + [rnd.randrange(0, n, 5) for _ in range(2)]
            if rnd.random() < 0.7:
                el = el[:5] + el[:5]
            for d in rc.divisors(n):
                a = rc.badat(el, d, 5).T.ravel()   # index = i + 32 j : transpose so that i runs fastest
                b = rc.brute_badat(el, d)
                assert (a == b).all(), (n, el, d)
    print('selftest: badat agrees with a direct evaluation at the roots on small multisets (ten elements, six moduli)')

def run(name, B, n):
    t = time.time()
    X, Y, Z = classes3(B, n)
    r = rc.analyse(X, Y, Z, n, want_first=True)
    print(name, 'Z_%d' % n, sorted(B))
    print('  bad', r['bad'], 'F0', r['F0'], 'E', r['E'], "S'", r['Sp'], (r['SX'], r['SY'], r['SZ'], r['D']), 'III\\F0', r['III'], 'IIIo', r['IIIo'], "N'", r['Np'],
          'union', r['union'], 'sum of four', r['E'] + r['Sp'] + r['IIIo'] + r['Np'], 'overlaps', r['disjoint'])
    print('  checks: low_in_N', r['low_in_N'], 'E_in_II', r['E_in_II'], 'cover_equal', r['cover_equal'], 'C86', r['C86_XZ'], r['C86_YZ'], '(a)', r['a_ok'])
    print('  unions: nXZ', r['nXZ'], 'nYZ', r['nYZ'], 'wX', r['wX'], 'wY', r['wY'], 'pairs', r['pairs'])
    if r['heavy']:
        kX, kY, kZ = r['k']
        SX, SY, SZ, a, b = pr.bounds(kX, kY, kZ)
        print('  heavy', r['list'], 'level', r['i5'], 'k', r['k'], a, b, 'SX SY SZ', SX, SY, SZ, 'n5', r['n5'])
        assert r['SX'] <= SX and r['SY'] <= SY and r['SZ'] + r['D'] <= SZ
    print('  first bad at', r['first'], ' %.0f s' % (time.time() - t))
    sys.stdout.flush()
    return r

if __name__ == '__main__':
    selftest()
    P8505 = [20, 1460, 1701, 1704, 2997, 3430, 3890, 4293, 4915, 6815, 7296, 8020]
    r = run('twelve pairs', [b for b in P8505 for _ in (0, 1)], 8505)
    assert r['bad'] == 3190964, r['bad']
    B25 = [1701, 1701, 1704, 1704, 3430, 3430, 6815, 6815, 8020, 8020, 8525, 8525, 11502, 11502, 15801, 15801, 21303, 21303, 26975, 26975, 29405, 29405, 38935, 38935]
    r = run('with 25', B25, 42525)
    print('  3192500?', r['bad'] == 3192500)
    B11 = [21303, 21303, 96552, 96552, 176915, 176915, 199505, 199505, 282125, 282125, 299376, 299376, 306200, 306200, 336610, 336610, 343630, 343630, 390745, 390745, 426954, 426954, 441051, 441051]
    r = run('with 25 and 11', B11, 467775)
    print('  3192508?', r['bad'] == 3192508, ' pieces 2704156 + 393840 + 6720 + 60176 + 27616?',
          (r['F0'], r['E'], r['Sp'], r['IIIo'], r['Np']) == (2704156, 393840, 6720, 60176, 27616))
    BO = [0, 0, 81, 81, 162, 162, 245, 245, 730, 730, 730, 730, 738, 738, 1460, 1460, 1465, 1465, 2675, 2675, 2920, 2920, 2934, 2934]
    r = run('the 60416 multiset', BO, 3645)
    print('  3184988 / IIIo 60416?', r['bad'] == 3184988, r['IIIo'] == 60416)
