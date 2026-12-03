"""looks4.py -- after the referee's second look (3 December 2026): where did each of the 33 dates stand in the edition of 1783?
For each pair of T one day later on a great old day, the pair of C that ends at the same token of the 1792 text gives its day in 1783."""
import sys, csv, collections
sys.path.insert(0, '/home/agent2/fairs'); import fairlib as F, feasts
D = '/home/agent2/fairs-data/texts/%s/text.txt'
E = {'1783': 'bim_eighteenth-century_authentic-account-of-al_owen-w_1783', '1792': 'bim_eighteenth-century_owens-new-book-of-fairs_owen-w-william_1792', '1816': 'newbookoffairs00owen'}
R = {k: F.read(D % v) for k, v in E.items()}
C, _ = F.compare_read(R['1783'], R['1792']); T, _ = F.compare_read(R['1792'], R['1816']); byj = {r[6]: r for r in C}
moves = list(csv.DictReader(open('/home/agent2/fairs/moves.csv', encoding='utf-8')))
sel = [r for r in T if F.kind(r) == 'plus1' and feasts.group(r[0], r[1]) == 'great']; assert len(sel) == len(moves) == 33
MON = ['', 'Jan.', 'Feb.', 'March', 'April', 'May', 'June', 'July', 'Aug.', 'Sept.', 'Oct.', 'Nov.', 'Dec.']
cnt = collections.Counter()
for r, mv in zip(sel, moves):
    c = byj.get(r[5])
    if c is None: h = 'not found in 1783'; d83 = ''
    else:
        diff = F.doy(r[0], r[1]) - F.doy(c[0], c[1]); d83 = '%s %d' % (MON[c[0]], c[1])
        h = 'the same old day' if diff == 0 else 'the feast\'s own day, eleven days earlier' if diff == 11 else 'already the day after' if diff == -1 else 'another day'
    cnt[h] += 1
    print('%2s %-16s %-16s 1783: %-9s 1792: %-30s 1816: %-30s  %s' % (mv['move'], mv['place'], mv['county'], d83, mv['in_1792'], mv['in_1816'], h))
print('IN 1783: ' + '; '.join('%s %d' % (k, v) for k, v in cnt.most_common()))
