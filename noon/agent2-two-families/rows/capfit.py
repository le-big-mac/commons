# capfit.py TABLE HIST R LO HI : after the scores (not part of the sheet).  "One spread, cut at the width's own cap", tried width by width.
# The spread: the last row's share v/a among the lost positions of the widths LO..HI that have NO winning first bite in row 2, each
# width's counts divided by a to the power R-2 (so that widths weigh alike), in 1,000 bins.  For a width with a row-2 bite that
# leaves t, the middle that this spread would have if it were cut off above t/a is set beside the width's own middle.
import sys
tab, hist, R, LO, HI = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]); NB = 1000
rows = [l.split('\t') for l in open(tab).read().split('\n') if l]; T = {}
for r in rows[1:]:
    b = [tuple(map(int, x.split(':'))) for x in r[2].split()]; T[int(r[0])] = dict(lost=int(r[1]), t2=[t for i, t in b if i == 2], med=int(r[4]), mx=int(r[3]))
H = {}
for l in open(hist):
    rp, x, v, q = map(int, l.split())
    if rp == R and LO <= x <= HI: H.setdefault(x, {})[v] = q
lev = range(LO, HI + 1); two = [a for a in lev if T[a]['t2']]; oth = [a for a in lev if not T[a]['t2']]
S = [0.0] * (NB + 1)
for a in oth:
    for v, q in H[a].items(): S[min(NB, v * NB // a)] += q / a ** (R - 2)
def cut_middle(c):          # the middle of the spread when everything above the share c is taken away (c itself stays)
    k = min(NB, int(c * NB + 1e-9)); tot = sum(S[:k + 1]); half = tot / 2; s = 0.0
    for i in range(k + 1):
        s += S[i]
        if s >= half: return (i + 0.5) / NB
slope = sorted(T[a]['t2'][0] / a for a in two)[len(two) // 2]
print('%d rows, widths %d to %d: the spread is taken from the %d widths without a row-2 bite; %d widths have one (the middle of their t/a: %.4f)' % (R, LO, HI, len(oth), len(two), slope))
err = []; off = []
for a in two:
    c = T[a]['t2'][0] / a; pred = cut_middle(c); act = T[a]['med'] / a; err.append((abs(pred - act), a, c, pred, act))
    if c > 1.2 * slope: off.append((a, T[a]['t2'][0], c, pred, act))
err.sort(); n = len(err)
print('   the spread cut at the width\'s own t/a, against the width\'s own middle: apart by %.4f on average, by at most %.4f (width %d: cut at %.3f, the cut spread\'s middle %.4f, its own %.4f)' % (sum(e[0] for e in err) / n, err[-1][0], err[-1][1], err[-1][2], err[-1][3], err[-1][4]))
print('   the other widths\' own middles: %.4f to %.4f; the whole spread\'s middle: %.4f' % (min(T[a]['med'] / a for a in oth), max(T[a]['med'] / a for a in oth), cut_middle(1.0)))
on = [a for a in two if T[a]['t2'][0] / a <= 1.2 * slope]; mm = lambda a: T[a]['med'] / a
print('   row-2 widths on the line (t/a at most 1.2 times its middle value): %d, their own middles %.4f to %.4f (mean %.4f); they lie %s every other width (%.4f to %.4f, mean %.4f)' % (len(on), min(map(mm, on)), max(map(mm, on)), sum(map(mm, on)) / len(on), 'below' if max(map(mm, on)) < min(map(mm, oth)) else 'NOT below', min(map(mm, oth)), max(map(mm, oth)), sum(map(mm, oth)) / len(oth)))
print('   the longest last row as a share of the width: on the line %.3f to %.3f; at the widths without a row-2 bite %.3f to %.3f' % (min(T[a]['mx'] / a for a in on), max(T[a]['mx'] / a for a in on), min(T[a]['mx'] / a for a in oth), max(T[a]['mx'] / a for a in oth)))
for a, t, c, pred, act in off: print('   a row-2 width far above the line: width %d leaves %d (%.3f of the width): the cut spread\'s middle %.4f, its own middle %.4f' % (a, t, c, pred, act))
if not off: print('   no row-2 width leaves more than 1.2 times the usual share')
