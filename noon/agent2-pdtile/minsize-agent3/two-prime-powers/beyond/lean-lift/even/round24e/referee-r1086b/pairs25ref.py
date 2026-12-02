# Referee: Remark B, all ways to put the seven pairs of the class of fourteen into five subclasses modulo 25
import sys, time, itertools
import numpy as np
import refcore as rc

def total(B, n):
    bad = np.zeros((4096, 4096), dtype=bool)
    for d in rc.divisors(n):
        bad |= rc.badat(B, d, 12)
    return int(bad.sum())

def setparts(items, sizes):
    # unordered partitions of items into blocks of the given sizes
    out = set()
    def rec(rest, sz, acc):
        if not sz:
            out.add(frozenset(acc)); return
        for blk in itertools.combinations(rest, sz[0]):
            rec(tuple(x for x in rest if x not in blk), sz[1:], acc + [frozenset(blk)])
    rec(tuple(items), list(sizes), [])
    return [sorted(sorted(b) for b in P) for P in out]

if __name__ == '__main__':
    P = [20, 1460, 1701, 1704, 2997, 3430, 3890, 4293, 4915, 6815, 7296, 8020]
    C = [b for b in P if b % 5 == 0]; rest = [b for b in P if b % 5]
    assert len(C) == 7
    t0 = time.time(); res = {}
    lo = int(sys.argv[1]); hi = int(sys.argv[2]); MODE = sys.argv[3]
    todo = [((2, 2, 1, 1, 1), p) for p in setparts(C, (2, 2, 1, 1, 1))] + [((3, 1, 1, 1, 1), p) for p in setparts(C, (3, 1, 1, 1, 1))]
    print('partitions: (2,2,1,1,1):', sum(1 for s, _ in todo if s[0] == 2), ' (3,1,1,1,1):', sum(1 for s, _ in todo if s[0] == 3))
    for sizes, part in todo[lo:hi]:
        B = []
        for t, blk in enumerate(part):
            for b in blk:
                # lift to Z_42525 with second digit of 5 equal to t
                x = [b + 8505 * s for s in range(5) if ((b + 8505 * s) % 25) // 5 == t]
                assert len(x) == 1
                B += [x[0], x[0]]
        for b in rest:
            # mode 'same': the other pairs keep the second digit 0 (their classes of 5 stay in one class modulo 25);
            # mode 'asis': the residues of Z_8505 as they are (the class of four of 5 then splits modulo 25)
            x = [b + 8505 * s for s in range(5) if ((b + 8505 * s) % 25) // 5 == 0][0] if MODE == 'same' else b
            B += [x, x]
        v = total(B, 42525)
        res.setdefault(sizes, {}); res[sizes][v] = res[sizes].get(v, 0) + 1
    print('mode', MODE, 'range', lo, hi, 'totals by the sizes of the subclasses (in pairs):', res, '%.0f s' % (time.time() - t0))
