"""looks3.py -- the check the referee proposed after reading the write-up (3 December 2026): the dates that came ELEVEN days later
between the editions of 1783 and 1792 are old-style dates beyond doubt, and freshly handled.  Follow each into 1816 (the same token
of the 1792 text in both comparisons) and count one day later, by the group of the day they stand on in 1792.  Also: every date of
1792 on an old day that had ALREADY been there in 1783 (same day), followed into 1816."""
import sys, collections
sys.path.insert(0, '/home/agent2/fairs'); import fairlib as F, feasts
D = '/home/agent2/fairs-data/texts/%s/text.txt'
E = {'1783': 'bim_eighteenth-century_authentic-account-of-al_owen-w_1783', '1792': 'bim_eighteenth-century_owens-new-book-of-fairs_owen-w-william_1792', '1816': 'newbookoffairs00owen'}
R = {k: F.read(D % v) for k, v in E.items()}
C, _ = F.compare_read(R['1783'], R['1792']); T, _ = F.compare_read(R['1792'], R['1816'])
byi = {r[5]: r for r in T}                                    # the pair of T that starts at this token of the 1792 text
toks = R['1792'][0]
def follow(rows, title):
    c = collections.Counter(); ex = []
    for r in rows:
        g = feasts.group(r[3], r[4]); c[(g, 'n')] += 1; t = byi.get(r[6])
        if t is None: c[(g, 'not followed')] += 1; continue
        k = F.kind(t); c[(g, k)] += 1
        if k == 'plus1': ex.append('%d/%d -> %d/%d -> %d/%d  %s' % (r[0], r[1], r[3], r[4], t[3], t[4], ' '.join(x[3] for x in toks[max(0, r[6] - 6):r[6] + 2])))
    print(title)
    for g in ('great', 'lesser', 'new', 'none'):
        print('   on a %-6s day in 1792: %3d; followed into 1816 %3d: the same %3d, one day later %2d, one day earlier %d, other %d' % (g, c[(g, 'n')], c[(g, 'n')] - c[(g, 'not followed')], c[(g, 'same')], c[(g, 'plus1')], c[(g, 'minus1')], c[(g, 'other')]))
    for e in ex: print('      ' + e)
follow([r for r in C if F.doy(r[3], r[4]) - F.doy(r[0], r[1]) == 11], '== A. Dates eleven days later in 1792 than in 1783 (%d), by the day they stand on in 1792' % sum(1 for r in C if F.doy(r[3], r[4]) - F.doy(r[0], r[1]) == 11))
follow([r for r in C if F.doy(r[3], r[4]) - F.doy(r[0], r[1]) == 11 and feasts.group(r[0], r[1]) == 'new'], "== B. Of those, the ones that start from a feast's own day in 1783")
follow([r for r in C if F.kind(r) == 'same'], '== C. Dates on the same day in 1783 and 1792, by that day')
