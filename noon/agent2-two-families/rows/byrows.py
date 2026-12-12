# byrows.py SPEC... : one line for each number of rows, after the scores (not part of the sheet).  SPEC = R:TABLE:HIST:LO:HI
# For the widths LO..HI: how many have a winning first bite in row 2; that bite's t as a share of the width (mean), and times R;
# the middle of the last row's share at those widths and at the others (means); their ratio; the share of lost positions above
# the cut at the others; and whether the two groups of middles overlap.
import sys
print('rows | widths | of 100 with a row-2 bite | mean t/width | times rows | mean middle, row-2 widths | mean middle, others | ratio | of 100 above the cut, others | the two groups')
for spec in sys.argv[1:]:
    R, tab, hist, LO, HI = spec.split(':'); R = int(R); LO = int(LO); HI = int(HI)
    rows = [l.split('\t') for l in open(tab).read().split('\n') if l]; T = {}
    for r in rows[1:]:
        b = [tuple(map(int, x.split(':'))) for x in r[2].split()]; T[int(r[0])] = dict(lost=int(r[1]), t2=[t for i, t in b if i == 2], med=int(r[4]))
    H = {}
    for l in open(hist):
        rp, x, v, q = map(int, l.split())
        if rp == R and LO <= x <= HI: H.setdefault(x, {})[v] = q
    lev = range(LO, HI + 1); two = [a for a in lev if T[a]['t2']]; oth = [a for a in lev if not T[a]['t2']]; m = lambda a: T[a]['med'] / a
    s = sum(T[a]['t2'][0] / a for a in two) / len(two); m2 = sum(m(a) for a in two) / len(two); mo = sum(m(a) for a in oth) / len(oth)
    sh = sum(sum(q for v, q in H[a].items() if v > int(s * a)) / T[a]['lost'] for a in oth) / len(oth)
    print('%d | %d to %d | %.1f | %.4f | %.3f | %.4f | %.4f | %.3f | %.1f | %s' % (R, LO, HI, 100 * len(two) / len(lev), s, s * R, m2, mo, m2 / mo, 100 * sh, 'apart' if max(m(a) for a in two) < min(m(a) for a in oth) else 'overlap'))
