# t2_other.py -- test of part (P3): the rows of a size above 600 that are not heavy, and the rows (m), (m-1,1), (a,c,1):
# the row's exact number by the rules (hypothesis numbers above 200, the table below) against the hand constant of its
# case (hand_lib.py) and against the constant of the hypothesis.
# usage: t2_other.py circ|star NU_NUMERATOR all|grid|mixed SIZE [SIZE ...]
# (mixed: every row of three classes of which one has a parity other than the two others, the cases H6 and J4)
import sys, time
from fractions import Fraction as F
import tail_lib as tl
import hand_lib as hl

which, nun, mode = sys.argv[1], int(sys.argv[2]), sys.argv[3]
sizes = [int(t) for t in sys.argv[4:]]
hyp = dict(tl.HYP)
hyp['nu'] = F(nun, 1000000)
N = tl.Numbers(which, hyp)
con = hl.constants(hyp['nu'])


def grid(m):
    zs = set(list(range(1, 14)) + [15, 17, 19, 21, 25, 26, 31, 40, 41, 50, 51, 75, 76, 98, 99, 100, 101, 102, 103, 150, 151,
                                   199, 200, 201, 202, 203, 204, 300, 301])
    for d in (40, 20, 10, 5, 4, 3):
        for e in range(-3, 4):
            zs.add(m // d + e)
    yield (m,)
    yield (m - 1, 1)
    for c in sorted(zs):
        if 2 <= c <= m // 2:
            yield (m - c, c)
    for c in range(m // 2 - 3, m // 2 + 1):
        yield (m - c, c)
    for z in sorted(zs):
        if z < 1 or 3 * z > m:
            continue
        ys = set()
        for t in (z, 199, 200, 201, 202, 203, 204, 201 - z, 202 - z, 203 - z, 204 - z, 205 - z, 2 * z, 400, 401,
                  m // 20, m // 10, m // 5, m // 4, m // 3, (m - z) // 2, (m - z) // 3):
            for e in range(-2, 4):
                ys.add(t + e)
        for y in sorted(ys):
            if z <= y <= (m - z) // 2:
                yield (m - y - z, y, z)


print('# statement %s, nu = %s; mode %s' % (which, hyp['nu'], mode))
for m in sizes:
    t0 = time.time()
    Mm = tl.M(m)
    seen = set()
    top = {}
    n = 0; nheavy = 0
    okhand = True; okhyp = True
    it = grid(m) if mode == 'grid' else tl.splits(m)
    for sp in it:
        if sp in seen or not tl.parity_ok(sp):
            continue
        if mode == 'mixed':          # only the rows of three classes of which one has the other parity, none of one element
            if len(sp) != 3 or sp[2] == 1 or len(set(t % 2 for t in sp)) != 2:
                continue
        if mode == 'grid':
            seen.add(sp)
        cs = hl.case_of(sp)
        if cs is None:
            nheavy += 1
            continue
        n += 1
        if m % 2 == 0:
            k, v = tl.even_row(N, sp)
            pairs = [(cs[0], F(v, Mm), hl.UB)]
        else:
            k, v, w = tl.odd_row(N, sp)
            pairs = [(cs[0], F(v, Mm), hl.WB), (cs[1] + ' os', F(w, Mm), hl.VB)]
        for name, val, tgt in pairs:
            okhand &= val <= con[name.split()[0]]
            okhyp &= val <= tgt
            if val > top.get(name, (-1,))[0]:
                top[name] = (val, sp)
        if m > 1500:
            tl._rows.clear()
    print('m = %d: %d rows formed (%d heavy rows left to the families); exact row <= its hand constant: %s; <= the constant '
          'of the hypothesis: %s; %.1f s' % (m, n, nheavy, okhand, okhyp, time.time() - t0))
    for name in sorted(top):
        val, sp = top[name]
        print('    %-8s largest exact %.6f at %s   (hand constant %.6f)' % (name, float(val), sp, float(con[name.split()[0]])))
