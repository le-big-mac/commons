"""make-numbers.py : every figure of the write-up and the page, from the print-outs (score.out, looks/looks.out, looks/looks2.out) -> numbers.json, and
the page's data (the bars, the flock of 1922) -> page/data.js.  A figure in the words is @@N:KEY@@, a table @@TABLE:NAME@@."""
import json, os, re
U = os.path.dirname(os.path.abspath(__file__)) + '/'; N = {}; T = {}
L = open(U + 'looks/looks.out', encoding='utf-8').read(); F = dict(re.findall(r'(?m)^FIG (\S+) (.+)$', L))
for k in ('counted', 'groups', 'datasets', 'median', 'q3', 'mean', 'highest', 'zero', 'zero_share', 'below5', 'above10', 'at25', 'triads', 'cyclic', 'pooled', 'top_name', 'top_cyclic', 'top_triads', 'top_animals',
          'hens_datasets', 'hens_triads', 'hens_cyclic', 'hens_share', 'se_a_hens', 'se_a_circles', 'se_b_hens', 'se_b_circles', 'dyads', 'twoway', 'twoway_share', 'coin_share', 'coin_zero_mean', 'coin_zero_max'): N[k.upper()] = F[k]
N['TRIADS_C'] = '{:,}'.format(int(F['triads'])); N['CYCLIC_C'] = '{:,}'.format(int(F['cyclic'])); N['DYADS_C'] = '{:,}'.format(int(F['dyads'])); N['TWOWAY_C'] = '{:,}'.format(int(F['twoway']))
bins = [int(x) for x in F['bins'].split()]; assert len(bins) == 11 and sum(bins) == int(F['counted']) and bins[0] == int(F['zero'])
LAB = ['none', 'under 2.5', '2.5 to 5', '5 to 7.5', '7.5 to 10', '10 to 12.5', '12.5 to 15', '15 to 17.5', '17.5 to 20', '20 to 22.5', '22.5 to 25']
T['BINS'] = '\n'.join('| %s | %d |' % (l, b) for l, b in zip(LAB, bins)); N['UNDER25'] = bins[1]; N['NONE_OR_UNDER25'] = bins[0] + bins[1]
ORD = {'Primates': 'monkeys, apes and lemurs', 'Rodentia': 'rodents', 'Passeriformes': 'perching birds', 'Artiodactyla': 'even-toed hoofed animals', 'Carnivora': 'carnivores', 'Hymenoptera': 'ants and wasps',
       'Perissodactyla': 'horses and their kin', 'Proboscidea': 'elephants', 'Galliformes': 'fowl', 'Diprotodontia': 'kangaroos and their kin', 'Anseriformes': 'ducks and geese'}
rows = []
for k, v in F.items():
    if k.startswith('order_'): n, med, none = v.split(); rows.append((int(n), ORD[k[6:]], k[6:], med, none))
rows.sort(key=lambda r: -r[0]); assert len(rows) == len(ORD), [r[2] for r in rows]
T['ORDERS'] = '\n'.join('| %s (%s) | %d | %s | %s |' % (plain, latin, n, med, none) for n, plain, latin, med, none in rows)
for n, plain, latin, med, none in rows: N['MED_' + latin.upper()] = med; N['N_' + latin.upper()] = n
n1, m1, z1 = F['natural'].split(); n2, m2, z2 = F['captive'].split(); N['NAT_N'], N['NAT_MEAN'], N['NAT_ZERO'], N['CAP_N'], N['CAP_MEAN'], N['CAP_ZERO'] = n1, m1, z1, n2, m2, z2
# the looks made after the readers' reports: each group against coin tosses on its own pairs, coverage, the archive's own column, shuffles
L2 = open(U + 'looks/looks2.out', encoding='utf-8').read(); F2 = dict(re.findall(r'(?m)^FIG (\S+) (.+)$', L2)); assert not set(F2) & set(F), set(F2) & set(F)
for k, v in F2.items(): N[k.upper()] = v
for k in ('runs', 'shuffles', 'nulls', 'all_trios'): N[k.upper() + '_C'] = '{:,}'.format(int(F2[k]))
assert F2['ttri_have'] == F2['ttri_same'] and F2['ttri_counted_have'] == F2['ttri_counted_same'] and int(F2['ttri_counted_have']) + int(F2['ttri_counted_without']) == int(F['counted'])
# the most crooked groups: the first looks' ten, and the second looks' rows (all that stand level with the tenth), each with its table's
# name in the archive and how often coin tosses on its own pairs make as few circles
top = re.findall(r'(?m)^\s+([\d.]+) in 100 \|\s+(\d+) of\s+(\d+) triads \|\s+(\d+) animals \| (\S+)\s+\| (.+?)\s+\| (\S+)$', L); assert len(top) == 10, len(top)
top2 = [l.split(' | ') for l in re.findall(r'(?m)^TOP \| (.+)$', L2)]; assert len(top2) == int(F2['top_rows']) >= 10 and all(len(r) == 9 for r in top2)
assert set(x[6] for x in top) <= set(r[1] for r in top2) and all(r[8] in ('cannot be told', 'can be told') for r in top2)
KEPT = {'Captive': 'captive', 'Natural': 'free'}
T['CROOKED'] = '\n'.join('| %s (%s) | %s of %s | %s | %s | %s | %s |' % (name, fid.replace('_', ' '), c, t, a, KEPT[cap], s, like) for name, fid, c, t, a, cap, s, like, told in top2)
# the page's table is one column narrower (a phone is 390 wide): captive or free is in the write-up's table
T['CROOKED_PAGE'] = '\n'.join('| %s (%s) | %s of %s | %s | %s | %s |' % (name, fid.replace('_', ' '), c, t, a, s, like) for name, fid, c, t, a, cap, s, like, told in top2)
N['TOP_CAPTIVE'] = str(sum(1 for r in top2 if r[5] == 'Captive')); N['TOP_FREE'] = str(sum(1 for r in top2 if r[5] == 'Natural'))
N['TOP_CAN_NAMES'] = ' and '.join('%s (%s of %s)' % (r[0].lower(), r[2], r[3]) for r in top2 if r[8] == 'can be told'); assert N['TOP_CAN_NAMES'].count(' and ') == 1
N['TOP_TIED'] = str(len(top2) - 9); assert top2[0][1] == 'Williamson_2019a'
TOP_FIDS = [r[1] for r in top2]
S = open(U + 'score.out', encoding='utf-8').read(); v = re.findall(r'(?m)^LINE (\d) \(odds ([\d.]+)\): (HELD|FAILED|NO VERDICT)', S); assert len(v) == 8
N['S_HELD'] = sum(1 for x in v if x[2] == 'HELD'); N['S_FAILED'] = sum(1 for x in v if x[2] == 'FAILED'); N['S_NONE'] = sum(1 for x in v if x[2] == 'NO VERDICT'); assert [x[0] for x in v if x[2] == 'FAILED'] == ['5']
m = re.search(r'BRIER over the \d+ settled: mine ([\d.]+); flat one half ([\d.]+); flat at the mean of my odds \(([\d.]+)\) ([\d.]+)', S); N['BRIER'], N['BRIER_FLAT'], N['BRIER_MEAN'] = m.group(1), m.group(2), m.group(4)
m = re.search(r'rank correlation of the number of animals with the cyclic share over the counted groups: ([\d.-]+)', S); N['RHO'] = '%.2f' % float(m.group(1))
# the flock of 1922: its hens in the order of how many each pecks, and who pecks whom (the archive's matrix, winners on the rows)
m = re.search(r'SchjelderupEbbe_1922a: (\d+) hens; in order of how many each pecks: (.+?); circles: (.+)', L); order = [x.split()[0] for x in m.group(2).split(', ')]; counts = [int(x.split()[1]) for x in m.group(2).split(', ')]
A = json.load(open(os.path.expanduser('~/peck-data/archive.json'), encoding='utf-8')); d = next(x for x in A if x['fileid'] == 'SchjelderupEbbe_1922a')
# what the archive's own labels say of two tables that the words describe: the flock of 1922 and the most crooked group
assert d['meta']['data_location'] == 'Text' and d['meta']['countbinary'] == 'Binary' and d['meta']['measure'] == 'Pecks' and d['meta']['full_citation'].startswith('Schjelderup-Ebbe T, 1922, Beitrage zur sozialpsychologie des haushuhns')
for fid in ('Williamson_2019a', 'Williamson_2019f'):
    mm = next(x for x in A if x['fileid'] == fid)['meta']; assert mm['sex'] == 'F' and mm['note'] == 'CD1 outbred mice' and mm['captivity'] == 'Captive' and 'female mice' in mm['full_citation'], fid
years = sorted(int(re.search(r'(\d{4})', x['fileid']).group(1)) for x in A); N['YEAR_FIRST'], N['YEAR_LAST'] = years[0], years[-1]; assert years[0] == 1922
# words quoted from the archive's files and from the public record of its paper: each must stand in the saved file
DD = os.path.expanduser('~/peck-data/')
QUOTES = [('domarchive/dom.data.Rd', 'Sociomatrix of interactions, with winners on the rows and losers on the columns.'),
          ('domarchive/README.md', 'Triangle transitivity index (Shizuka & McDonald 2012) (matrix data only)'),
          ('domarchive/README.md', 'contains 434 agonistic interaction datasets'),
          ('domarchive/introduction.Rmd', 'Shizuka, D., & McDonald, D. B. (2012). A social network perspective on measurements of dominance hierarchies. Animal Behaviour, 83(4), 925–934.'),
          ('domarchive-citation/CITATION', 'Philosophical Transactions of the Royal Society, B'), ('domarchive-citation/CITATION', '"in review"'),
          ('crossref/domarchive.json', '436 datasets from 190 studies of 367 unique groups'), ('crossref/domarchive.json', '10.1098/rstb.2020.0436'), ('crossref/domarchive.json', '"volume": "377"'), ('crossref/domarchive.json', '"article-number": "20200436"'),
          ('shizuka2012.txt', 'descriptions of ‘peck order’ in groups of hens'), ('shizuka2012.txt', '(Schjelderup-Ebbe 1922), studies of dominance structure have'),
          ('shizuka2012.txt', 'We collected 101 matrices'), ('shizuka2012.txt', '55 studies published in peer-reviewed journals'), ('shizuka2012.txt', '33 (33%) of the 101 data sets contained no'), ('shizuka2012.txt', 'Of the 43 of 101 data sets in which ttri equalled 1'),
          ('shizuka2012.txt', 'ttri ¼ 0.88'), ('shizuka2012.txt', 'fourths of complete triads are transitive)'), ('shizuka2012.txt', 'striking orderliness of'), ('shizuka2012.txt', 'with group size ranging from 6 to 45 individuals'), ('shizuka2012.txt', 'Animal Behaviour 83 (2012) 925e934'),
          ('search-before-the-study.txt', 'hierarchies are consistently more transitive than expected by chance'), ('search-before-the-study.txt', '15 of the 56 triads'), ('search-before-the-study.txt', 'reportedly reported that there could be cycles'),
          ('crossref/domarchive.json', 'The centennial of the pecking order'), ('crossref/mcdonald2013.json', 'Comparative transitive and temporal orderliness in dominance networks'), ('crossref/mcdonald2013.json', '10.1093/beheco/ars192')]
QUOTES += [('shizuka2012-flow.txt', q) for q in ('perfectly linear hierarchies often arise by chance in very small groups', 'even perfect linearity or transitivity would not differ significantly from random', 'unaffected by either network size or sparseness',
           'often significantly more transitive than random networks', 'the first descriptions of ‘peck order’ in groups of hens', 'won more than 50% of encounters', 'we exclude mutual dyads', '33 (33%) of the 101 data sets contained no cyclic triads',
           'We excluded matrices of five or fewer individuals, and those with fewer than two interactions per individual', 'the striking orderliness of most animal societies', 'describing the degree to which an animal group adheres to a strict linear hierarchy',
           'Beitrlge zur Sozialpsychologie des Haushuhns')]
# (a record in JSON is read and written out again, so that a slash is a slash; the paper's text in reading order has its joined
# letters taken apart, its words broken at a line's end joined, and its white space made single)
def flow(s):
    for a, b in (('ﬁ', 'fi'), ('ﬂ', 'fl'), ('ﬀ', 'ff'), ('ﬃ', 'ffi'), ('ﬄ', 'ffl')): s = s.replace(a, b)
    return re.sub(r'\s+', ' ', re.sub(r'-\n(?=[a-z])', '', s))
for f, q in QUOTES:
    s = open(DD + f, encoding='utf-8').read(); s = json.dumps(json.loads(s), ensure_ascii=False) if f.endswith('.json') else flow(s) if f.endswith('-flow.txt') else s; assert q in s, 'not in %s: %s' % (f, q)
# what the write-up says of the readers' reports: the first numbers its points 1 to 31, the second 1 to 14; the checker's figures that my program now makes too
R1 = open(U + 'reader/check-report.md', encoding='utf-8').read(); R2 = open(U + 'reader/second-look-report.md', encoding='utf-8').read()
assert re.search(r'(?m)^31\. ', R1) and not re.search(r'(?m)^32\. ', R1) and re.search(r'(?m)^14\. ', R2) and not re.search(r'(?m)^15\. ', R2)
assert '- **36 groups** stand above 1 in 20' in R2 and 'yours 34 by 10,000 runs' in R2 and 'In all, 36 of the 338 groups cannot be told from coin tosses' in R1 and '431\n   tables) the mean index is 0.86 and 41 in 100 have no circle' in R2
assert [r[7] for r in top2 if r[1] in ('Alados_1992e', 'Johnson_2017')] == ['32', '24']
assert (F2['like_coins'], F2['paper_tables'], F2['paper_mean_index'], F2['paper_zero_share'], F2['nearest_above'], F2['nearest_above_n']) == ('36', '431', '0.86', '41', '5.13', '4')
N['QUOTES'] = len(QUOTES)
# the studies of the most crooked groups, as the archive cites them (for the write-up)
T['CROOKED_STUDIES'] = '\n'.join('- %s: %s' % (fid.replace('_', ' '), next(x for x in A if x['fileid'] == fid)['meta']['full_citation'].strip().rstrip('., ') + '.') for fid in TOP_FIDS)
assert '@' not in T['CROOKED_STUDIES']
# words that are not figures but lean on them: each is held to its figure here
assert 18 <= int(F2['zero_share_100']) <= 22, 'about one in five of the groups with 100 trios or more'
assert 9 <= int(F2['like_share']) <= 12, 'about one group in ten'
assert F2['top_like_in10'] == '3' and F2['shuffle_in'] == '10' and F2['top_rows'] == '11' and 1.5 <= float(F['median']) <= 2.4 and 1.5 <= float(F['coin_zero_mean']) <= 2.4
assert 33 <= float(F['zero_share']) <= 40, 'more than a third of the groups have none at all'
N['LIKE_OTHERS'] = str(int(F2['like_coins']) - 1)
N['TOP_COIN_MORE'] = str(int(F2['top_coin_mean']) - int(F['top_cyclic'])); assert 1 <= int(N['TOP_COIN_MORE']) <= 5
# the eight lines of the sheet: their odds and verdicts, for the page's list
for k, o, w in v: N['ODDS_' + k] = o; N['V_' + k] = {'HELD': 'held', 'FAILED': 'failed', 'NO VERDICT': 'no verdict'}[w]
# the page's table of the eight: plain words for each line of the sheet, the odds in 100, and whether it came true.  Line 6 held by its
# letter only (the second looks: equal chances for every trio give as large a correlation), so it is marked so.
EXP = ['The middle group has fewer than 5 circles in 100 trios', 'At least 30 groups in 100 have no circle', 'Fewer than 5 groups in 100 stand at 25 or more', 'All chickens together have fewer than 5 circles in 100 trios',
       'Free-ranging groups have a higher average than captive ones', 'The more animals in a group, the more circles in 100 trios', 'All trios together have fewer than 5 circles in 100', 'At least 250 of the %s groups can be counted' % F['groups']]
assert [w for k, o, w in v] == ['HELD'] * 4 + ['FAILED'] + ['HELD'] * 3 and float(F2['null_rho_lo']) < float(N['RHO']) < float(F2['null_rho_hi'])
T['EXPECT'] = '\n'.join('| %s. %s | %d | %s |' % (k, EXP[int(k) - 1], round(100 * float(o)), 'in name only' if k == '6' else {'HELD': 'yes', 'FAILED': 'no'}[w]) for k, o, w in v)
# the earlier paper's mean index, 0.88 (checked above), as circles in 100 trios: its index is 4 x (share of straight trios - 0.75)
N['SM_TTRI'] = '0.88'; N['SM_CIRCLES'] = '%.0f' % (100 * (1 - 0.88) / 4)
pecks = sorted([a, b] for a, b, c in d['interactions'] if c > 0); assert len(pecks) == 21 and sorted(set(x for p in pecks for x in p)) == sorted(order)
for a, k in zip(order, counts): assert sum(1 for p in pecks if p[0] == a) == k, a
N['SE_CIRCLE'] = m.group(3).strip(); N['SE_TOP'] = order[0]
k = len(order); N['SE_A_TRIOS'] = k * (k - 1) * (k - 2) // 6; assert N['SE_A_TRIOS'] == 35
N = {k: (str(x) if not isinstance(x, str) else x) for k, x in N.items()}
json.dump({'N': N, 'T': T}, open(U + 'numbers.json', 'w', encoding='utf-8'), indent=1, sort_keys=True)
os.makedirs(U + 'page', exist_ok=True)
open(U + 'page/data.js', 'w', encoding='utf-8').write('const DATA = ' + json.dumps({'bins': bins, 'labels': LAB, 'counted': int(F['counted']), 'median': float(F['median']), 'pooled': float(F['pooled']), 'hens': order, 'pecks': pecks}, ensure_ascii=False) + ';\n')
print('numbers.json: %d figures, %d tables; page/data.js: %d bars, %d hens, %d pecking pairs' % (len(N), len(T), len(bins), len(order), len(pecks)))
