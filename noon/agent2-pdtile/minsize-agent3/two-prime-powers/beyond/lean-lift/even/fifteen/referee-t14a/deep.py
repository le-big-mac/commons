# Exhaustive tests with one prime at level 2:
#   '175': every form of the lemma's list for N_5 laid at level 2 of 5 (Z_25), with EVERY distribution over the classes modulo 7;
#   '245': every structure of 7 of the cases (A), (B), (C) laid at level 2 of 7 (Z_49), with EVERY distribution over the classes modulo 5.
# A multiset is a table: rows = the subclasses of the structure (fixed residues modulo 25 or 49), columns = the classes of the other
# prime.  The counts do not change under permutations of the columns and of rows of one block (subclasses of equal size in one group,
# or outside parts of equal size); every orbit has a table with columns and block rows in descending lexicographic order.
# usage: deep.py 175|245 SECONDS [first last]
import sys, time
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fifteen/referee-t14a')
import rlib
from rlib import check14, crt

T0 = time.time()


def tables(rowsums, ncols, blk):
    nr = len(rowsums)
    same = tuple(blk[a] == blk[a + 1] for a in range(nr - 1))
    for a in range(nr - 1):
        if same[a]:
            assert rowsums[a] == rowsums[a + 1]

    def cols_le(rem, prev):
        def rec(a, tight):
            if a == nr:
                yield ()
                return
            hi = rem[a] if not tight else min(rem[a], prev[a])
            for x in range(hi, -1, -1):
                for rest in rec(a + 1, tight and x == prev[a]):
                    yield (x,) + rest
        return rec(0, prev is not None)

    def rec(c, rem, prev, cols, tie):
        left = ncols - c
        if left == 1:
            col = tuple(rem)
            if prev is not None and col > prev:
                return
            if any(tie[a] and col[a] < col[a + 1] for a in range(nr - 1)):
                return
            yield cols + [col]
            return
        for col in cols_le(rem, prev):
            a = 0
            ok = True
            while a < nr and col[a] == 0:
                if rem[a]:
                    ok = False
                    break
                a += 1
            if not ok:
                continue
            if a < nr and rem[a] - col[a] > col[a] * (left - 1):
                continue
            if any(tie[t] and col[t] < col[t + 1] for t in range(nr - 1)):
                continue
            newtie = tuple(tie[t] and col[t] == col[t + 1] for t in range(nr - 1))
            yield from rec(c + 1, tuple(r - x for r, x in zip(rem, col)), col, cols + [col], newtie)

    yield from rec(0, tuple(rowsums), None, [], same)


def rows_of(p, groups_spec, out_spec):
    """groups_spec: list of size tuples of the full groups (group g in the class g modulo p, subclass t at g + p*t);
    out_spec: list of (size, group, digit) for the parts outside.  Returns rows (size, block, residue modulo p^2)."""
    rows = []
    for g, sizes in enumerate(groups_spec):
        for t, sz in enumerate(sizes):
            rows.append((sz, ('F', g, sz), g + p * t))
    for sz, g, t in out_spec:
        rows.append((sz, ('O', sz), g + p * t))
    # rows of one block must be neighbours: sort by block, stable
    order = []
    for r in rows:
        if r[1] not in order:
            order.append(r[1])
    rows.sort(key=lambda r: order.index(r[1]))
    return rows


O4 = (1, 1, 1, 1)
O5 = (1, 1, 1, 1, 1)
CASES175 = [
    ('(4,4,2,2,2)', [(4, 4, 2, 2, 2)], []),
    ('(6,2,2,2,2)', [(6, 2, 2, 2, 2)], []),
    ('(5,1^4)(1^5)', [(5,) + O4, O5], []),
    ('(3,1^4)(3,1^4)', [(3,) + O4, (3,) + O4], []),
    ('(3,3,1,1,1)(1^5)', [(3, 3, 1, 1, 1), O5], []),
    ('(4,2,2,2,2)+2', [(4, 2, 2, 2, 2)], [(2, 2, 0)]),
    ('(3,1^4)(1^5)+2', [(3,) + O4, O5], [(2, 2, 0)]),
    ('(2^5)+4', [(2,) * 5], [(4, 2, 0)]),
    ('(2^5)+2+2 in two groups', [(2,) * 5], [(2, 2, 0), (2, 3, 0)]),
    ('(2^5)+2+2 in one group', [(2,) * 5], [(2, 2, 0), (2, 2, 1)]),
    ('(1^5)(1^5)+4', [O5, O5], [(4, 2, 0)]),
    ('(1^5)(1^5)+2+2 in two groups', [O5, O5], [(2, 2, 0), (2, 3, 0)]),
    ('(1^5)(1^5)+2+2 in one group', [O5, O5], [(2, 2, 0), (2, 2, 1)]),
]
O6 = (1,) * 6
CASES245 = [
    ('(1^7);7', [(1,) * 7], [(7, 1, 0)]),
    ('(1^7);5+2 in two groups', [(1,) * 7], [(5, 1, 0), (2, 2, 0)]),
    ('(1^7);5+2 in one group', [(1,) * 7], [(5, 1, 0), (2, 1, 1)]),
    ('(3,1^6);5', [(3,) + O6], [(5, 1, 0)]),
    ('(4,1^6);4', [(4,) + O6], [(4, 1, 0)]),
    ('(4,1^6);2+2 in two groups', [(4,) + O6], [(2, 1, 0), (2, 2, 0)]),
    ('(4,1^6);2+2 in one group', [(4,) + O6], [(2, 1, 0), (2, 1, 1)]),
    ('(6,1^6);2', [(6,) + O6], [(2, 1, 0)]),
    ('(8,1^6)', [(8,) + O6], []),
    ('(4,3,1^5);2', [(4, 3, 1, 1, 1, 1, 1)], [(2, 1, 0)]),
    ('(6,3,1^5)', [(6, 3, 1, 1, 1, 1, 1)], []),
    ('(5,4,1^5)', [(5, 4, 1, 1, 1, 1, 1)], []),
    ('(4,3,3,1^4)', [(4, 3, 3, 1, 1, 1, 1)], []),
    ('(1^7)(1^7)', [(1,) * 7, (1,) * 7], []),
    ('(2^7)', [(2,) * 7], []),
]


def run(which, seconds, first, last):
    if which == '175':
        p, q, cases = 5, 7, CASES175
    else:
        p, q, cases = 7, 5, CASES245
    n = p * p * q
    total = 0
    failures = 0
    for name, gs, outs in cases[first:last]:
        rows = rows_of(p, gs, outs)
        sizes = [r[0] for r in rows]
        assert sum(sizes) == 14
        k = 0
        mx5 = mxx = mxd = mxt = 0
        both = 0
        done = True
        for cols in tables(sizes, q, [r[1] for r in rows]):
            B = sorted(crt((rows[r][2], c), (p * p, q)) for c, col in enumerate(cols) for r, kk in enumerate(col) for _ in range(kk))
            tot, fails, info = check14(B, n)
            k += 1
            if fails:
                failures += 1
                print('FAILURE', n, B, fails, flush=True)
            mx5 = max(mx5, info['n5'])
            mxx = max(mxx, info['n7x'])
            mxt = max(mxt, tot)
            if info['n5']:
                mxd = max(mxd, tot - info['n5'])
            if k % 1000 == 0 and time.time() - T0 > seconds:
                done = False
                break
        total += k
        print('Z_%d, %s at level 2 of %d, every distribution modulo %d: tables %d%s; largest |N_5| %d, largest |N_7x| %d, largest N\' %d, largest N\' - |N_5| beside N_5 not empty %d'
              % (n, name, p, q, k, '' if done else ' (STOPPED BY TIME, NOT EXHAUSTED)', mx5, mxx, mxt, mxd), flush=True)
        if not done:
            break
    print('deep', which, 'cases', first, 'to', last, ': tables in all', total, ', failures', failures, ', seconds %.0f' % (time.time() - T0))


if __name__ == '__main__':
    which = sys.argv[1]
    seconds = float(sys.argv[2])
    first = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    last = int(sys.argv[4]) if len(sys.argv) > 4 else 99
    run(which, seconds, first, last)
