# score-rows.py TABLE.tsv HIST.tsv R LO HI : R-row Chomp, the widths LO..HI: the lines of the sheet for one number of rows, by their letter.
#   a  the middle of the last row's share: every width whose bar has a winning first bite in row 2 lies below every other width
#   b  at every width with such a bite (all widths of the table, not only LO..HI) the longest last row is the bite's t
#   c  at the other widths, the share of lost positions with a last row longer than s*a (s = the mean of t/a at the row-2 widths LO..HI,
#      the product rounded down): its mean over those widths is from 18 to 32 of 100
#   d  the mean middle at the row-2 widths over the mean middle at the other widths is from 0.60 to 0.80
#   e  the lengths t that row-2 bites leave: none twice (how far they run on without a gap is printed, and is not part of the line)
import sys
tab, hist, R, LO, HI = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
rows = [l.split('\t') for l in open(tab).read().split('\n') if l]; T = {}
for r in rows[1:]:
    b = [tuple(map(int, x.split(':'))) for x in r[2].split()]
    T[int(r[0])] = dict(lost=int(r[1]), bites=b, t2=[t for i, t in b if i == 2], max=int(r[3]), med=int(r[4]))
H = {}
for l in open(hist):
    rp, x, v, q = map(int, l.split())
    if rp == R: H.setdefault(x, {})[v] = q
top = max(T); assert HI <= top and all(sum(H[a].values()) == T[a]['lost'] for a in T)
lev = list(range(LO, HI + 1)); two = [a for a in lev if T[a]['t2']]; oth = [a for a in lev if not T[a]['t2']]; m = lambda a: T[a]['med'] / a
print('%d rows, widths %d to %d (the table reaches %d): %d widths with a winning first bite in row 2, %d without' % (R, LO, HI, top, len(two), len(oth)))
hi2 = max(m(a) for a in two); lo_o = min(m(a) for a in oth)
print('%da  %s  the middle of the last row\'s share: at the row-2 widths %.4f to %.4f (mean %.4f), at the others %.4f to %.4f (mean %.4f)' % (R, 'HELD  ' if hi2 < lo_o else 'FAILED', min(m(a) for a in two), hi2, sum(m(a) for a in two) / len(two), lo_o, max(m(a) for a in oth), sum(m(a) for a in oth) / len(oth)))
allt = [a for a in T if T[a]['t2']]; capok = sum(1 for a in allt if T[a]['max'] == T[a]['t2'][0] and len(T[a]['t2']) == 1)
print('%db  %s  widths with a row-2 bite whose longest last row is that bite\'s t: %d of %d' % (R, 'HELD  ' if capok == len(allt) else 'FAILED', capok, len(allt)))
s = sum(T[a]['t2'][0] / a for a in two) / len(two); sh = [sum(q for v, q in H[a].items() if v > int(s * a)) / T[a]['lost'] for a in oth]; mean = sum(sh) / len(sh)
print('%dc  %s  row 2\'s t is on average %.4f of the width (times the number of rows: %.3f); at the other widths the share of lost positions with a last row longer than that: mean %.1f of 100 (from %.1f to %.1f)' % (R, 'HELD  ' if 0.18 <= mean <= 0.32 else 'FAILED', s, s * R, 100 * mean, 100 * min(sh), 100 * max(sh)))
ratio = (sum(m(a) for a in two) / len(two)) / (sum(m(a) for a in oth) / len(oth))
print('%dd  %s  the mean middle at the row-2 widths over the mean middle at the others: %.4f' % (R, 'HELD  ' if 0.60 <= ratio <= 0.80 else 'FAILED', ratio))
ts = sorted(T[a]['t2'][0] for a in allt if T[a]['t2'][0] >= 1); dup = len(ts) - len(set(ts)); full = 0; S = set(ts)
while full + 1 in S: full += 1
print('%de  %s  the lengths t of row-2 bites: %d, twice: %d; every length from 1 to %d is there (the longest found: %d)' % (R, 'HELD  ' if dup == 0 else 'FAILED', len(ts), dup, full, ts[-1]))
multi = [a for a in T if a >= R and len(T[a]['bites']) != 1]; both = [a for a in multi if T[a]['t2']]
print('    not lines: bars of %d to %d columns with other than one winning first bite: %d (%s); of them with a bite in row 2: %d' % (R, top, len(multi), ', '.join('%d columns: %s' % (a, ' '.join('%d:%d' % b for b in T[a]['bites'])) for a in multi[:8]), len(both)))
by = {}
for a in oth:
    for i, t in T[a]['bites']: by.setdefault(i, []).append(m(a))
print('    not lines: the other widths by the row of a bite: ' + '; '.join('row %d: %d widths, mean middle %.4f' % (i, len(by[i]), sum(by[i]) / len(by[i])) for i in sorted(by)))
