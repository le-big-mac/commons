"""R1084: lift a multiset of eleven pairs on Z_105 (or Z_105k) with five pairs = 0, four = 1, two = 2 modulo 3 to Z_(243*35k)
under the 3-tree of Remark L (j_0 = 1, j_X = 2 < j_Y = 3 < j_6 = 4; X = (6,2,2) with its six (2,2,2); Y = (4,2,2); Z one
class), the pairs placed at random in the positions of the tree, and count every lift exactly (t_row.analyse: the counter
exactn.py with the assertions of the row test).
usage: lift.py tries seed m:b1,...,b11 [m:...]      (m = 105 or a multiple prime to 3 beyond the 3)"""
import sys, random
import t_row


def crt(a, pa, b, pb):
    for x in range(a, pa * pb, pa):
        if x % pb == b: return x


def lift(P, m, rng, jX=2, j6=4, jY=3):
    q = m // 3
    X = [p % q for p in P if p % 3 == 0]; Y = [p % q for p in P if p % 3 == 1]; Z = [p % q for p in P if p % 3 == 2]
    assert (len(X), len(Y), len(Z)) == (5, 4, 2)
    rng.shuffle(X); rng.shuffle(Y)
    a = 3 ** (jX - 1); b = 3 ** (j6 - 1); c = 3 ** (jY - 1)
    r3 = [0, b % 243, (2 * b) % 243, a, 2 * a] + [1, 1, (1 + c) % 243, (1 + 2 * c) % 243] + [2, 2]
    res = [crt(t, 243, r, q) for t, r in zip(r3, X + Y + Z)]
    return 243 * q, sorted(res + res)


if __name__ == '__main__':
    tries, seed = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(seed)
    for arg in sys.argv[3:]:
        m, bs = arg.split(':'); m = int(m); P = [int(x) for x in bs.split(',')]
        best = None; vals = {}
        for t in range(tries):
            n, B = lift(P, m, rng)
            r = t_row.analyse(n, B)
            vals[r['total']] = vals.get(r['total'], 0) + 1
            if best is None or r['total'] > best[0]: best = (r['total'], n, B, r)
        v, n, B, r = best
        print('Z_%d pairs %s: %d lifts counted exactly, totals met: %s' % (m, P, tries, ', '.join('%d (%d times)' % kv for kv in sorted(vals.items()))))
        print('   best lift: %d on Z_%d, %s' % (v, n, B))
        print('   its pieces: E %d, III° %d (6 |Pi| = %d), S\' %d = %d + %d + %d (S_X, S_Y, S_ZD), N\' %d; outside F_0 %d' % (r['E'], r['IIIo'], 6 * r['Pi'], r['S'], r['SX'], r['SY'], r['SZD'], r['Np'], r['out']), flush=True)
