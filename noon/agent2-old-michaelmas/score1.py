"""score1.py A.txt B.txt [rows.csv] -- the count for one pair of editions: the days that stand at the same place in the two texts,
by the group of the day in edition A (great old day, lesser old day, a feast's own day, none) and by what became of it in edition B
(same, one day later, one day earlier, other).  Prints a table and the figures that the sheet's lines are scored on."""
import sys, csv, collections
sys.path.insert(0, '/home/agent2/fairs'); import fairlib as F, feasts
def table(rows):
    c = collections.Counter(); byday = collections.Counter()
    for r in rows:
        g = feasts.group(r[0], r[1]); k = F.kind(r); a = 'anchored' if r[2] else 'fixed'
        c[(g, a, k)] += 1; c[(g, 'all', k)] += 1; c[('ALL', a, k)] += 1; c[('ALL', 'all', k)] += 1
        if g == 'great': byday[(feasts.GREAT[(r[0], r[1])], k)] += 1
    return c, byday
def share(c, g, a, k):
    n = sum(c[(g, a, x)] for x in ('same', 'plus1', 'minus1', 'other'))
    return (c[(g, a, k)], n, 100.0 * c[(g, a, k)] / n if n else float('nan'))
def report(rows, stats, out=sys.stdout):
    c, byday = table(rows)
    print('tokens %(tokens_a)d and %(tokens_b)d; aligned %(aligned)d; days %(days_a)d and %(days_b)d; pairs of days at the same place %(day_pairs)d' % stats, file=out)
    print('%-8s %-9s %6s %6s %6s %6s %6s   %s' % ('group', 'kind', 'pairs', 'same', '+1', '-1', 'other', '+1 per 100'), file=out)
    for g in ('great', 'lesser', 'new', 'none', 'both', 'ALL'):
        for a in ('fixed', 'anchored', 'all'):
            p, n, s = share(c, g, a, 'plus1')
            print('%-8s %-9s %6d %6d %6d %6d %6d   %6.1f' % (g, a, n, c[(g, a, 'same')], p, c[(g, a, 'minus1')], c[(g, a, 'other')], s), file=out)
    print('the eight great old days, fixed and anchored together:', file=out)
    for name in feasts.GREAT_NAMES:
        n = sum(byday[(name, k)] for k in ('same', 'plus1', 'minus1', 'other'))
        print('   Old %-11s pairs %4d  +1 %4d  -1 %3d   +1 per 100 %s' % (name, n, byday[(name, 'plus1')], byday[(name, 'minus1')], '%5.1f' % (100.0 * byday[(name, 'plus1')] / n) if n else '   - '), file=out)
    return c, byday
if __name__ == '__main__':
    rows, stats, (ta, tb) = F.compare(sys.argv[1], sys.argv[2])
    report(rows, stats)
    if len(sys.argv) > 3:
        with open(sys.argv[3], 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f); w.writerow(['month_a', 'day_a', 'anchored', 'month_b', 'day_b', 'kind', 'group', 'words_a', 'words_b'])
            for r in rows:
                w.writerow([r[0], r[1], int(r[2]), r[3], r[4], F.kind(r), feasts.group(r[0], r[1]), ' '.join(x[3] for x in ta[max(0, r[5] - 8):r[5] + 3]), ' '.join(x[3] for x in tb[max(0, r[6] - 8):r[6] + 3])])
