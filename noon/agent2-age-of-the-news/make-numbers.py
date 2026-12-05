"""make-numbers.py -- every figure the write-up and the page's folds use, taken from the study's own tables and print-outs (none is typed
into the words).  Writes numbers.json and prints how many."""
import collections, csv, datetime, json, re
U = '/home/agent2/datelines/'; N = {}
def rd(f): return list(csv.DictReader(open(U + f, encoding='utf-8', newline=''), delimiter='\t', quoting=csv.QUOTE_NONE))
def med(a): a = sorted(a); n = len(a); return a[n // 2] if n % 2 else (a[n // 2 - 1] + a[n // 2]) / 2
def num(x): return ('%d' % x) if float(x) == int(x) else ('%.1f' % x)
def th(n): return '{:,}'.format(n)
D = datetime.date.fromisoformat
# the three sheets
for i in (1, 2, 3):
    s = open(U + 'score-%d.out' % i, encoding='utf-8').read(); m = re.search(r'SCORE: (\d+) lines scored, (\d+) held, (\d+) failed, (\d+) void; the odds said ([\d.]+) on average; Brier ([\d.]+) \(the same odds on every line would score ([\d.]+)\)', s)
    for k, v in zip(('scored', 'held', 'failed', 'void', 'odds', 'brier', 'flat'), m.groups()): N['S%d_%s' % (i, k.upper())] = v
    N['S%d_HASH' % i] = open(U + 'seal-%d.hash' % i).read().strip()
N['VOID_12'] = str(int(N['S1_VOID']) + int(N['S2_VOID'])); N['LINES_ALL'] = str(sum(int(N['S%d_SCORED' % i]) + int(N['S%d_VOID' % i]) for i in (1, 2, 3))); N['HELD_ALL'] = str(sum(int(N['S%d_HELD' % i]) for i in (1, 2, 3))); N['FAILED_ALL'] = str(sum(int(N['S%d_FAILED' % i]) for i in (1, 2, 3))); N['SCORED_ALL'] = str(sum(int(N['S%d_SCORED' % i]) for i in (1, 2, 3)))
# the six issues a year
iss = [l.split('\t') for l in open(U + 'issues.tsv', encoding='utf-8') if l.strip() and l[0].isdigit()]; N['ISSUES'] = str(sum(int(x[1]) for x in iss)); N['YEARS'] = str(len(iss)); N['PAGES'] = th(sum(int(x[2]) for x in iss))
T1 = [r for r in rd('datelines.tsv') if r['head'] == 'caps' and r['shape'] in ('p', 'd')]; N['R1_ALL'] = th(len(T1)); N['R1_ENG'] = str(sum(1 for r in T1 if r['group'] == 'ENG')); N['R1_SF'] = str(sum(1 for r in T1 if r['group'] == 'SF')); N['R1_NO'] = str(sum(1 for r in T1 if r['group'] == 'NO'))
T2 = rd('table2.tsv'); N['R2_ALL'] = th(len(T2))
for g in ('ENG', 'SF', 'NO'): N['R2_' + g] = th(sum(1 for r in T2 if r['group'] == g)); N['R2_' + g + '_V'] = str(sum(1 for r in T2 if r['group'] == g and r['kind'] == 'V'))
def span(g, y0, y1, top=60): return [int(r['age']) for r in T2 if r['group'] == g and y0 <= int(r['issue'][:4]) <= y1 and 0 <= int(r['age']) <= top]
for tag, y0, y1 in (('4249', 1842, 1849), ('5057', 1850, 1857), ('6065', 1860, 1865), ('66', 1866, 1866), ('6770', 1867, 1870), ('7179', 1871, 1879), ('8089', 1880, 1889), ('9099', 1890, 1899), ('0014', 1900, 1914)):
    a = span('ENG', y0, y1); N['E%s_N' % tag] = str(len(a)); N['E%s_MED' % tag] = num(med(a)); N['E%s_YOUNG' % tag] = str(round(100 * sum(x <= 2 for x in a) / len(a))); N['E%s_OLD' % tag] = str(round(100 * sum(x >= 7 for x in a) / len(a)))
for tag, g, y0, y1, top in (('SF5057', 'SF', 1850, 1857, 60), ('SF6065', 'SF', 1860, 1865, 60), ('SF6770', 'SF', 1867, 1870, 60), ('NO4249', 'NO', 1842, 1849, 30), ('NO5057', 'NO', 1850, 1857, 30), ('NO6770', 'NO', 1867, 1870, 30)):
    a = span(g, y0, y1, top); N[tag + '_N'] = str(len(a)); N[tag + '_MED'] = num(med(a))
# the box of 1846
B = sorted(rd('box-1846.tsv'), key=lambda r: r['date']); N['BOX_ISSUES'] = str(len(B))
for k in ('london', 'havre', 'liverpool', 'neworleans'): N['AGREE_' + k.upper()] = str(sum(1 for r in B if r['how_' + k] == 'both')); N['MINE_' + k.upper()] = str(sum(1 for r in B if r['how_' + k] == 'mine'))
N['BOX_MINE'] = str(sum(int(N['MINE_' + k.upper()]) for k in ('london', 'havre', 'liverpool', 'neworleans')))
cuts = {}
for l in open('/home/agent2/datelines-data/box/1846-cuts/cuts.tsv', encoding='utf-8'):
    f = l.rstrip('\n').split('\t')
    if len(f) >= 3 and f[2].startswith('pct:'): cuts[f[0]] = f[1]
c = collections.Counter('recut' if 'recut' in v else 'almanac line' if 'rises' in v else 'look' if 'look' in v else 'page2' if 'page 2' in v else 'words' for v in cuts.values())
N['CUT_ALL'] = str(len(cuts)); N['CUT_WORDS'] = str(c['words']); N['CUT_PAGE2'] = str(c['page2']); N['CUT_RECUT'] = str(c['recut']); N['CUT_ALMANAC'] = str(c['almanac line']); N['CUT_LOOK'] = str(c['look']); N['CUT_OTHER'] = str(c['other'])
ba = [(D(r['date']) - D(r['liverpool'])).days for r in B]; na = [(D(r['date']) - D(r['neworleans'])).days for r in B]
N['BOX_MED'] = num(med(ba)); N['BOX_MIN'] = str(min(ba)); N['BOX_MAX'] = str(max(ba)); N['NO_MED'] = num(med(na)); N['NO_FORWARD'] = str(sum(1 for a, b in zip(B, B[1:]) if b['neworleans'] > a['neworleans']))
N['NO_8_13'] = str(sum(1 for x in na if 8 <= x <= 13)); ld = sorted(set(r['liverpool'] for r in B)); N['LIV_DAYS_ALL'] = str(len(ld)); N['LIV_DAYS_419'] = str(sum(1 for x in ld if x[8:] in ('04', '19'))); N['LIV_FORWARD'] = str(sum(1 for a, b in zip(B, B[1:]) if b['liverpool'] > a['liverpool'])); N['LIV_BACK'] = str(sum(1 for a, b in zip(B, B[1:]) if b['liverpool'] < a['liverpool']))
K = sorted(rd('known-1846.tsv'), key=lambda r: r['date']); ka = [int(r['known_age']) for r in K]; N['KNOWN_MED'] = num(med(ka)); N['KNOWN_MIN'] = str(min(ka)); N['KNOWN_MAX'] = str(max(ka)); N['KNOWN_Q1'] = str(sorted(ka)[len(ka) // 4]); N['KNOWN_Q3'] = str(sorted(ka)[3 * len(ka) // 4])
N['BEHIND'] = str(sum(1 for r in K if int(r['box_age']) > int(r['known_age']))); N['KNOWN_WINTER'] = num(med([int(r['known_age']) for r in K if r['date'][5:7] in ('01', '02', '03', '12')])); N['KNOWN_SUMMER'] = num(med([int(r['known_age']) for r in K if '05' <= r['date'][5:7] <= '10']))
F = [l.rstrip('\n').split('\t') for l in open(U + 'first-printed-1846.tsv', encoding='utf-8') if l.strip() and not l.startswith('#')]; N['FIRST_BATCHES'] = str(len(set(f[0] for f in F))); N['FIRST_PHRASES'] = str(len(F))
best = {}
for f in F: best[f[0]] = min(best.get(f[0], 9), {'named': 0, 'counted': 1, 'steamer': 2}[f[5]])
N['FIRST_NAMED'] = str(sum(1 for v in best.values() if v == 0)); N['FIRST_COUNTED'] = str(sum(1 for v in best.values() if v == 1)); N['FIRST_STEAMER'] = str(sum(1 for v in best.values() if v == 2))
N['BEHIND_COLUMNS'] = str(sum(1 for r in K if r['by'] == 'news columns')); N['BEHIND_BACK'] = str(sum(1 for r in K if r['by'] == 'box, earlier')); N['BOX_ONLY'] = str(sum(1 for r in K if r['by'] == 'box'))
N['KNOWN_APRNOV_MAX'] = str(max(int(r['known_age']) for r in K if '1846-04-01' <= r['date'] <= '1846-11-30'))
def shifted(k):          # the checker's test: every batch counted from the box alone taken to be in print k issues before the box moved
    dates = [r['date'] for r in K]; kn = [D(r['known_day']) for r in K]; out = list(kn)
    for i in range(1, len(K)):
        if kn[i] > kn[i - 1] and K[i]['by'] == 'box':
            for j in range(max(0, i - k), i): out[j] = max(out[j], kn[i])
    return med([(D(d) - x).days for d, x in zip(dates, out)])
N['KNOWN_MED_2'] = num(shifted(2)); N['KNOWN_MED_5'] = num(shifted(5))
s = open(U + 'box-arrivals.out', encoding='utf-8').read(); heads = [l for l in s.split('B. Each move')[0].split('\n') if re.search(r'"[A-Z -]*(?:LATER FROM EUROPE|ARRIVAL OF THE)[A-Z -]*"', l)]
N['BATCHES_ALL'] = str(int(N['LIV_FORWARD']) + 1); N['HEADS'] = str(len(heads)); N['HEADS_SAME'] = str(sum('same morning' in l for l in heads)); N['HEADS_13'] = str(sum(bool(re.search(r'moved [123] issues? later', l)) for l in heads)); N['HEADS_48'] = str(sum(bool(re.search(r'moved [45678] issues later', l)) for l in heads)); N['HEADS_NEVER'] = str(sum('did not move' in l for l in heads))
N['BATCHES_NOSIGN'] = str(int(N['BATCHES_ALL']) - int(N['FIRST_BATCHES']) - int(N['HEADS_SAME']))
# the tables of 1848
T = rd('tables-1848.tsv'); N['TAB_N'] = str(len(set(r['date'] for r in T))); N['TAB_ENTRIES'] = th(len(T)); N['TAB_BOTH'] = th(sum(1 for r in T if r['how'] == 'both')); N['TAB_MINE'] = str(sum(1 for r in T if r['how'] == 'mine')); N['TAB_NODAY'] = str(sum(1 for r in T if r['how'] == 'noday')); N['TAB_DATED'] = th(sum(1 for r in T if r['how'] in ('both', 'mine')))
N['TAB_OPEN'] = str(sum(1 for r in T if r['how'] == 'open')); N['TAB_DIFFER'] = str(int(N['TAB_OPEN']) + int(N['TAB_MINE'])); N['TAB_READ'] = th(sum(1 for r in T if r['how'] in ('both', 'mine', 'open'))); assert not any(r['how'] == 'one' for r in T)
first33 = set(l.split('\t')[1].strip() for l in open('/home/agent2/datelines/readers/key-tables-1848.tsv', encoding='utf-8') if int(l[1:3]) <= 33); N['TAB_DIFFER_NEW'] = str(sum(1 for r in T if r['how'] in ('mine', 'open') and r['date'] not in first33))
oc = sorted((r['date'], r['day']) for r in T if r['key'] == 'oregoncity' and r['day']); oseq = []          # Oregon City's dates in turn, each with the first table that shows it
for d_, day_ in oc:
    if not oseq or day_ > oseq[-1][1]: oseq.append((d_, day_))
assert [x[1] for x in oseq] == ['1848-02-10', '1848-03-08', '1848-04-06', '1848-05-02', '1848-05-20'] and [x[0] for x in oseq] == ['1848-07-31', '1848-08-02', '1848-08-12', '1848-08-21', '1848-10-02'], oseq          # the write-up's section on Oregon names these in words
_M = ['Jan.', 'Feb.', 'Mar.', 'April', 'May', 'June', 'July', 'Aug.', 'Sept.', 'Oct.', 'Nov.', 'Dec.']; _L = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
N['ORE_DATES'] = ', '.join('%s %d from %d %s (%d days old)' % (_M[D(y).month - 1], D(y).day, D(x).day, _L[D(x).month - 1], (D(x) - D(y)).days) for x, y in oseq); N['ORE_DATES_N'] = str(len(oseq))
def far(keys, name):          # of a place's moves, how many follow twelve days or more without a table that dates the place (its first day counts as such a wait)
    v = sorted((r['date'], D(r['day'])) for r in T if r['key'] in keys and r['day']); mv = [(D(b[0]) - D(a[0])).days for a, b in zip(v, v[1:]) if b[1] > a[1]]
    k = sum(1 for g in mv if g >= 12); n = len(mv); W = ['no', 'one', 'two', 'three', 'four', 'five']
    return ('%s’s only move' % name) if n == 1 and k == 1 else ('%s of %s’s %s moves' % ('both' if k == n == 2 else 'all ' + W[k] if k == n else 'none' if k == 0 else W[k], name, W[n]))
N['FAR_GAPS'] = '; '.join([far(['hongkong'], 'Hong Kong'), far(['shanghai'], 'Shanghai'), far(['constantinoe'], 'Constantinople'), far(['newzealand'], 'New Zealand'), far(['oregoncity', 'missionarystation'], 'Oregon')]) + ' follow twelve days or more without a table that dates the place'
td = sorted(set(r['date'] for r in T)); N['TAB_GAP_MAX'] = str(max((D(b) - D(a)).days for a, b in zip(td, td[1:]))); N['TAB_SEARCHED'] = str(sum(1 for l in open('/home/agent2/datelines-data/box/1848/index.tsv', encoding='utf-8') if '1848-05-15' <= l.split('\t')[0] <= '1848-11-15'))
lv = sorted((r['date'], D(r['day'])) for r in T if r['key'] == 'liverpool' and r['day']); mv = [(D(b[0]) - b[1]).days for a, b in zip(lv, lv[1:]) if b[1] > a[1]]; N['LIV48_MIN'] = str(min(mv)); N['LIV48_MAX'] = str(max(mv))
per = collections.Counter(r['date'] for r in T); N['TAB_SMALL'] = str(min(per.values())); N['TAB_BIG'] = str(max(per.values()))
W = json.load(open(U + 'page-data.json', encoding='utf-8'))['world']['places']; N['PLACES'] = str(len(W)); N['PLACES_CH'] = str(sum(1 for p in W if p['ch']))
for k, tag in (('oregon', 'OREGON'), ('hongkong', 'HONGKONG'), ('bombay', 'BOMBAY'), ('constantinoe', 'CONSTANTINOPLE'), ('liverpool', 'LIVERPOOL'), ('london', 'LONDON'), ('paris', 'PARIS'), ('rome', 'ROME'), ('calcutta', 'CALCUTTA'), ('sandwichislands', 'SANDWICH'), ('newzealand', 'NEWZEALAND'), ('cityofangels', 'ANGELS'), ('veracruz', 'VERACRUZ'), ('shanghai', 'SHANGHAI'), ('canton', 'CANTON'), ('santafe', 'SANTAFE'), ('lapaz', 'LAPAZ'), ('sydney', 'SYDNEY'), ('stpetersburg', 'PETERSBURG')):
    p = next(x for x in W if x['k'] == k); N[tag + '_FRESH'] = num(int(p['fresh'] + 0.5)) if p['fresh'] is not None else '-'; N[tag + '_LO'] = str(p['lo']); N[tag + '_HI'] = str(p['hi']); N[tag + '_CH'] = str(p['ch']); N[tag + '_N'] = str(p['n'])
no = sorted((r['date'], (D(r['date']) - D(r['day'])).days) for r in T if r['key'] == 'neworleans' and r['day']); N['NO48_JUNE'] = num(med([a for d, a in no if d < '1848-07-15'])); N['NO48_LATE'] = num(med([a for d, a in no if d >= '1848-08-01' and a >= 0])); N['NO48_N'] = str(len(no))
ore = {r['date']: (D(r['date']) - D(r['day'])).days for r in T if r['key'] in ('oregoncity', 'missionarystation') and r['day']}; chi = {r['date']: (D(r['date']) - D(r['day'])).days for r in T if r['key'] in ('hongkong', 'canton') and r['day']}
sha = {r['date']: (D(r['date']) - D(r['day'])).days for r in T if r['key'] == 'shanghai' and r['day']}; bs = sorted(set(ore) & set(sha)); N['ORE_SHA_TABLES'] = str(len(bs)); N['ORE_SHA_OLDER'] = str(sum(1 for d in bs if sha[d] > ore[d]))
both = sorted(set(ore) & set(chi)); assert all(ore[d] > chi[d] for d in both); N['ORE_CHINA_TABLES'] = str(len(both)); N['ORE_CHINA_MIN'] = str(min(ore[d] - chi[d] for d in both))
json.dump(N, open(U + 'numbers.json', 'w', encoding='utf-8'), indent=0, sort_keys=True); print('%d figures written to numbers.json' % len(N))
for k in ('S1_SCORED', 'S2_VOID', 'S3_HELD', 'ISSUES', 'PAGES', 'R2_ALL', 'CUT_ALL', 'CUT_WORDS', 'CUT_PAGE2', 'CUT_RECUT', 'CUT_ALMANAC', 'CUT_LOOK', 'CUT_OTHER', 'HEADS', 'HEADS_SAME', 'HEADS_13', 'HEADS_48', 'HEADS_NEVER', 'NO48_JUNE', 'NO48_LATE', 'TAB_DATED', 'TAB_SMALL', 'TAB_BIG', 'E6770_YOUNG', 'E0014_OLD', 'KNOWN_WINTER', 'KNOWN_SUMMER', 'LIV_FORWARD', 'NO_FORWARD', 'BOX_MINE', 'FIRST_BATCHES'): print('  %s = %s' % (k, N[k]))
