# p1_rows.py -- part (P1): every first split of every size from FROM to TO, formed by the rules in exact integers.
# The sizes up to 200 take T200's numbers; every size r above 200 takes the hypothesis numbers
#   NP(r) = floor(nu Z(r)), O(r) = floor(U Z(r)) (r even);  NU(r) = floor(ubar(r) M(r)), b(r) = floor(W M(r)),
#   os(r) = floor(V M(r)) (r odd),  ubar(r) = 0.190110 + 0.85/r.
# The step holds at m if every row's number is <= U Z(m) (m even), <= W M(m) and its (O6) number <= V M(m) (m odd).
# usage: p1_rows.py circ|star NU_NUMERATOR FROM TO     (nu = NU_NUMERATOR / 10^6)
import sys, time
from fractions import Fraction
import tail_lib as tl

which, nun, lo, hi = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
hyp = dict(tl.HYP)
hyp['nu'] = Fraction(nun, 1000000)
if len(sys.argv) > 5:                      # optional: another constant c in ubar(r) = 0.190110 + c/r, as c*100
    hyp['u'] = (hyp['u'][0], Fraction(int(sys.argv[5]), 100))
N = tl.Numbers(which, hyp)
U, W, V = hyp['U'], hyp['W'], hyp['V']


def cover_count(sp):
    """How many sentences of the cover apply (R, Statement 4 (Cover); Statement 2 with T200's five)."""
    m = sum(sp); k = len(sp)
    ev = [t for t in sp if t % 2 == 0]; od = [t for t in sp if t % 2 == 1]
    if m % 2 == 0:
        s1 = k == 1 or (k == 2 and min(sp) == 1)
        s2 = k == 2 and len(ev) == 2
        s3 = k == 2 and len(od) == 2 and min(sp) >= 3
        s4 = k == 3 and len(ev) == 3
        s5 = k == 3 and min(sp) == 1
        s6 = k == 3 and len(ev) == 1 and len(od) == 2 and min(od) >= 3
        return s1 + s2 + s3 + s4 + s5 + s6
    o1 = k == 1 or (k == 2 and min(sp) == 1)
    o2 = k == 2 and min(sp) >= 2
    o3 = k == 3 and len(od) == 3 and min(sp) >= 3
    o4 = k == 3 and len(od) == 1 and od[0] >= 3 and len(ev) == 2
    o5 = k == 3 and min(sp) == 1
    return o1 + o2 + o3 + o4 + o5


print('# statement %s; hypothesis above 200: nu = %s, U = %s, W = %s, V = %s, ubar(r) = %s + %s/r' % (
    which, hyp['nu'], U, W, V, hyp['u'][0], hyp['u'][1]))
print('# even m: m, largest row / Z(m), the row, ok; then the largest by kind (h = heavy, o = other)')
print('# odd m: m, largest row / M(m), the row, ok, largest (O6) number / M(m), its row, ok; then by kind (row; os)')
t0 = time.time()
allok = True
nrows = 0
tot = {}
for m in range(lo, hi + 1):
    Mm = tl.M(m)
    kinds = {}
    if m % 2 == 0:
        best = (-1, None)
        for sp, k, v, w in tl.size_rows(N, m):
            nrows += 1
            assert cover_count(sp) == 1, sp
            assert max(sp) <= m - 1 or len(sp) == 1
            kk = k + ('h' if tl.heavy(sp) else 'o')
            if v > kinds.get(kk, (-1, None))[0]:
                kinds[kk] = (v, sp)
            if v > best[0]:
                best = (v, sp)
        ok = best[0] * U.denominator <= U.numerator * Mm
        allok &= ok
        print('%d\t%.6f\t%s\t%s\t%s' % (m, best[0] / Mm, best[1], 'ok' if ok else 'NO', '  '.join(
            '%s %.6f %s' % (kk, kinds[kk][0] / Mm, kinds[kk][1]) for kk in sorted(kinds))))
        for kk in kinds:
            r = Fraction(kinds[kk][0], Mm)
            if r > tot.get(kk, (-1,))[0]:
                tot[kk] = (r, kinds[kk][1])
    else:
        best = (-1, None); bos = (-1, None)
        for sp, k, v, w in tl.size_rows(N, m):
            nrows += 1
            assert cover_count(sp) == 1, sp
            assert w <= v
            kk = k + ('h' if tl.heavy(sp) else 'o')
            old = kinds.get(kk, ((-1, None), (-1, None)))
            kinds[kk] = (max(old[0], (v, sp)), max(old[1], (w, sp)))
            if v > best[0]:
                best = (v, sp)
            if w > bos[0]:
                bos = (w, sp)
        ok1 = best[0] * W.denominator <= W.numerator * Mm
        ok2 = bos[0] * V.denominator <= V.numerator * Mm
        allok &= ok1 and ok2
        print('%d\t%.6f\t%s\t%s\t%.6f\t%s\t%s\t%s' % (m, best[0] / Mm, best[1], 'ok' if ok1 else 'NO', bos[0] / Mm, bos[1],
                                                    'ok' if ok2 else 'NO', '  '.join('%s %.6f %s; %.6f %s' % (
                                                        kk, kinds[kk][0][0] / Mm, kinds[kk][0][1], kinds[kk][1][0] / Mm,
                                                        kinds[kk][1][1]) for kk in sorted(kinds))))
        for kk in kinds:
            for i, tag in ((0, ' row'), (1, ' os')):
                r = Fraction(kinds[kk][i][0], Mm)
                if r > tot.get(kk + tag, (-1,))[0]:
                    tot[kk + tag] = (r, kinds[kk][i][1])
print('# SUMMARY sizes %d to %d, statement %s, nu = %s: %d first splits, each under exactly one sentence of the cover; '
      'the step holds at every size: %s; %.1f s' % (lo, hi, which, hyp['nu'], nrows, allok, time.time() - t0))
for kk in sorted(tot):
    r, sp = tot[kk]
    print('# LARGEST %s: %.6f at %s (bound %s)' % (kk, float(r), sp, 'U = %s' % U if kk[0] == 'E' else (
        'W = %s' % W if kk.endswith('row') else 'V = %s' % V)))
