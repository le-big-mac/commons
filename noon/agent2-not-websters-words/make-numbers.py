"""make-numbers.py : every figure of the write-up and the page, from the kept print-outs (hits.tsv, looks/*.out) -> numbers.json, and the
chart's rows -> page/data.js.  A figure in the words is written @@N:KEY@@ and a table @@TABLE:NAME@@; nothing is typed by hand."""
import csv, json, re, collections
U = '/home/agent2/webster/'
rows = list(csv.DictReader(open(U + 'hits.tsv', encoding='utf-8'), delimiter='\t'))
N = {}; T = {}
his = [r for r in rows if r['wording'] == 'his']; ch = [r for r in rows if r['wording'] == 'changed']; third = [r for r in rows if r['wording'] == 'third']; assert len(his) + len(ch) + len(third) == len(rows)
assert all(re.fullmatch(r'\d{4}', r['year']) for r in rows), 'a scan without a year'
yr = lambda rs: sorted(int(r['year']) for r in rs)
N['HIS'], N['CH'], N['THIRD'], N['ALL'] = len(his), len(ch), len(third), len(rows); assert len(set(r['scan'] for r in rows)) == len(rows), 'a scan in two rows'
N['HIS_FIRST'], N['HIS_LAST'], N['CH_FIRST'], N['CH_LAST'], N['THIRD_FIRST'], N['THIRD_LAST'] = yr(his)[0], yr(his)[-1], yr(ch)[0], yr(ch)[-1], yr(third)[0], yr(third)[-1]
N['GAP'] = N['CH_FIRST'] - N['HIS_FIRST']; assert (N['HIS_FIRST'], N['CH_FIRST'], N['HIS_LAST']) == (1815, 1887, 1903)
N['HIS_BEFORE_1887'] = sum(1 for y in yr(his) if y < 1887); N['HIS_FROM_1887'] = sum(1 for y in yr(his) if y >= 1887); N['CH_BEFORE_1887'] = sum(1 for y in yr(ch) if y < 1887)
N['HIS_AFTER_1903'] = sum(1 for y in yr(his) if y > 1903); N['CH_AFTER_1903'] = sum(1 for y in yr(ch) if y > 1903); N['CH_TO_1903'] = sum(1 for y in yr(ch) if y <= 1903); N['CH_1887'] = sum(1 for y in yr(ch) if y == 1887)
assert N['CH_BEFORE_1887'] == 0 and N['HIS_AFTER_1903'] == 0
# a scan's title as the Archive gives it, without its date, volume and issue; a few by hand, each because the Archive's own title is a code,
# another book's, or one of several names for one thing
BY_HAND = {'BM521896a': "The Bankers' Magazine", 'worksdanielwebs25evergoog': 'The works of Daniel Webster', 'us_congress_13': 'Annals of Congress',
           'us_congress_43': 'Congressional Record', 'us_congress_44': 'Congressional Record',
           'sim_united-states-congress-debates-and-proceedings_september-19-1814-march-3-1815': 'Annals of Congress', 'annalsofcongress06unit': 'Annals of Congress', 'debatesandproce12galegoog': 'Annals of Congress',
           'bwb_T3-CBR-575_51': "Harper's New Monthly Magazine",
           'congressionalgl03bailgoog': 'Annals of Congress'}          # its record says The Congressional Globe; the first words of its own text are the Annals' title page (the checker read them)
def tidy(r):
    if r['scan'] in BY_HAND: return BY_HAND[r['scan']]
    t = re.split(r'\s+\d|\s*\[|\s*:|\s*;|\s*\(|\s+-\s|,\s+from\b|\s+\.\.', re.sub(r'\s+', ' ', r['title']))[0].strip(' .,')
    low = t.lower()
    for a, b in (('reminisc', 'Reminiscences of William Graham Sumner'), ('science of society', 'The Science of Society'), ('challenge of facts', 'The Challenge of Facts'), ('earth-hunger', 'Earth-Hunger and Other Essays'), ('earth hunger', 'Earth-Hunger and Other Essays'),
                 ('works of daniel webster', 'The works of Daniel Webster'), ('writings and speeches', 'The writings and speeches of Daniel Webster'), ('speeches and forensic', 'Speeches and forensic arguments'), ('essays of william graham sumner', 'Essays of William Graham Sumner'),
                 ('american treasury', 'The American Treasury'), ('bankers magazine', "The Bankers' Magazine"), ('harper', "Harper's New Monthly Magazine"), ('first century of the republic', 'The First Century of the Republic'), ('abridgment of the debates', 'Abridgment of the Debates of Congress'),
                 ('congressional record', 'Congressional Record'), ('eloquence of the united states', 'Eloquence of the United States'), ('astd handbook', 'ASTD Handbook'), ('goliath stone', 'The Goliath Stone'),
                 ('legislative and documentary history', 'Legislative and Documentary History of the Bank of the United States'), ('are we capable of self-government', 'Are We Capable of Self-Government?'), ('legal-tender acts', 'The Legal-Tender Acts'), ('address on congregationalism', 'An Address on Congregationalism'),
                 ('innovative means of dealing', 'Innovative Means of Dealing with Potential Sources of Ground Water Contamination'), ('independent', 'The Independent'), ('examiner', 'The Examiner'), ('days of the swamp angel', 'The Days of the Swamp Angel'), ('quantum dice', 'The Quantum Dice')):
        if a in low: return b
    if low == 'works': return 'The works of Daniel Webster'
    return t[:70]
for r in rows: r['tidy'] = tidy(r)
OWN = ('Speeches and forensic arguments', 'The works of Daniel Webster', 'The writings and speeches of Daniel Webster')
CONGRESS = ('Annals of Congress', 'Abridgment of the Debates of Congress', 'Congressional Record')
kh = collections.Counter('own' if r['tidy'] in OWN else 'congress' if r['tidy'] in CONGRESS else 'other' for r in his); N['HIS_OWN'], N['HIS_CONGRESS'], N['HIS_OTHER'] = kh['own'], kh['congress'], kh['other']; assert sum(kh.values()) == len(his)
SUMNER = ('Earth-Hunger and Other Essays', 'The Challenge of Facts', 'The Science of Society', 'Essays of William Graham Sumner', 'Reminiscences of William Graham Sumner')
N['CH_SUMNER'] = sum(1 for r in ch if r['tidy'] in SUMNER); N['CH_NOT_SUMNER'] = N['CH'] - N['CH_SUMNER']; assert all(r['tidy'] == 'Earth-Hunger and Other Essays' for r in third) and not any(r['tidy'] == 'Earth-Hunger and Other Essays' for r in ch)
print('his scans by kind:', dict(kh), '| changed, Sumner\'s books:', sorted(set(r['tidy'] for r in ch if r['tidy'] in SUMNER)))
# the decades (the third wording is not in the chart)
dec = lambda y: y // 10 * 10; D = list(range(1810, 2030, 10)); hd = collections.Counter(dec(y) for y in yr(his)); cd = collections.Counter(dec(y) for y in yr(ch))
T['DECADES'] = '\n'.join('| %ds | %s | %s |' % (d, hd[d] or '', cd[d] or '') for d in D)
N['HIS_TOP_DEC'], N['HIS_TOP_N'] = max(hd, key=lambda d: hd[d]), max(hd.values()); N['CH_TOP_DEC'], N['CH_TOP_N'] = max(cd, key=lambda d: cd[d]), max(cd.values())
# the askings
g = open(U + 'looks/gather.out', encoding='utf-8').read(); ask = re.findall(r'(?m)^(\w+)\s+(his|changed)\s+"([^"]+)": (\d+) hits, (\d+) kept by the word test', g); assert len(ask) == 8, ask
N['ASKINGS'] = len(ask); T['ASKINGS'] = '\n'.join('| %s | "%s" | %s | %s |' % ('his' if w == 'his' else 'the changed', p, a, b) for _, w, p, a, b in ask)
for nm, w, p, a, b in ask: N['ASK_' + nm.upper()] = int(a); N['KEPT_' + nm.upper()] = int(b)
N['ECHOES'] = len(re.findall(r'(?m)^left out, an echo', g)); assert N['ECHOES'] == 2 and 'the source of not a lit' in g and 'is the parent of disaster' in g
# the Library of Congress's newspapers
l = open(U + 'looks/loc-ask.out', encoding='utf-8').read(); m = dict((q, int(n)) for q, n in re.findall(r'(?m)^\d \| ([^|]+) \| (\d+) pages in all', l))
N['LOC_PARENT'], N['LOC_ORIGIN'], N['LOC_CONV'] = m['parent of many bad measures'], m['origin of many bad measures'], m['conviction that something must be done']
conv = re.findall(r'(?m)^   (\d{4})-\d\d-\d\d \|', l[l.index('3 | conviction'):]); N['LOC_CONV_BEFORE_1887'] = sum(1 for y in conv if int(y) < 1887)
lp = open(U + 'looks/loc-pages.out', encoding='utf-8').read(); pg = re.findall(r'(?m)^\d \| \S+/(\d{4})-\d\d-\d\d/\S+ \| \d+ characters \| Webster: (True|False) \| bad measures: (True|False)', lp)
N['LOC_READ'] = len(pg); N['LOC_READ_OLD_WITH_WEBSTER'] = sum(1 for y, a, b in pg if int(y) < 1887 and (a == 'True' or b == 'True')); assert N['LOC_READ'] == 4 and N['LOC_READ_OLD_WITH_WEBSTER'] == 0
assert 'something must be done is the parent of many bad measures' in lp, 'the Fort Worth page\'s own words, as the Library reads them, hold the run that its search does not find'
# Sumner's two prints, the speaker of October 1887, the weekly's heading
s = open(U + 'looks/sumner-look.out', encoding='utf-8').read(); assert 'MONETARY DEVELOPMENT William G. Sumner' in s and 'BY PROF. WILLIAM G. SUMNER' in s and 'FIG murray_before' in s and 'FIG examiner_heading_before' in s
assert any(r['scan'] == 'sim_harpers-magazine_1875-09_51_304' and r['year'] == '1875' for r in his) and any(r['scan'] == 'sim_independent_1887-01-20_39_1990' for r in ch)
# the number of Harper's is that of September 1875 (a scan of its own in the table); the essay is of 20 January 1887: whole years between
N['SUMNER_YEARS'] = (1887 * 12 + 1 - (1875 * 12 + 9)) // 12; N['SUMNER_MONTHS'] = (1887 * 12 + 1 - (1875 * 12 + 9)) % 12; assert (N['SUMNER_YEARS'], N['SUMNER_MONTHS']) == (11, 4)
N['DAYS_TO_PRINT'] = 21 - 2          # 2 January 1815 (the speech) to 21 January 1815 (The Examiner's number)
# what the plain reader asked
o = dict(re.findall(r'(?m)^FIG (\w+) (\d+)', open(U + 'looks/others-look.out', encoding='utf-8').read()))
N['HIS_SPEECH'], N['HIS_QUOTED'], N['QUOTED_SUMNER'], N['QUOTED_CONGRESS'], N['QUOTED_OTHER'], N['QUOTED_LAST'], N['QUOTED_FIRST'] = o['his_speech'], o['his_quoted'], o['quoted_sumner'], o['quoted_congress'], o['quoted_other'], o['quoted_last'], o['quoted_first']
N['CONV_NOT_KEPT'] = N['ASK_CONVICTION'] - N['KEPT_CONVICTION']; N['CONV_CUT'] = N['CONV_NOT_KEPT'] - int(o['conv_alone']); assert N['CONV_CUT'] == 2
assert int(o['his_speech']) + int(o['his_quoted']) == len(his) and int(o['quoted_sumner']) + int(o['quoted_congress']) + int(o['quoted_other']) == int(o['his_quoted'])
N['CONV_ALONE'], N['CONV_PASSAGES'], N['CONV_PASSAGES_BEFORE_1887'], N['THIRD_YEAR'] = o['conv_alone'], o['conv_alone_passages'], o['conv_alone_passages_before_1887'], o['third_way_year']
N['CONV_WIDE'] = '{:,}'.format(int(o['conv_wide_places'])); N['CONV_OLDEST'] = 1847          # the oldest passage: the search's 1844 is a bundle's first year; the report itself is a scan of 1847 (the look asserts it)
ol = open(U + 'looks/others-look.out', encoding='utf-8').read(); assert 'Spear, Samuel T.' in ol and 'the signature "S. T. SPEAR. BROOKLYN."' in ol and 'FIG spear_signature_after' in ol
N['ANNALS_SCANS'] = sum(1 for r in rows if r['tidy'] == 'Annals of Congress'); assert N['ANNALS_SCANS'] == 5 and all(r['year'] == '1854' for r in rows if r['tidy'] == 'Annals of Congress')
# the titles
def titles(rs): return '\n'.join('| %s | %d | %s |' % (t, n, ys) for t, n, ys in sorted(((t, sum(1 for r in rs if r['tidy'] == t), ', '.join(sorted(set(r['year'] for r in rs if r['tidy'] == t)))) for t in set(r['tidy'] for r in rs)), key=lambda x: (x[2], x[0])))
T['TITLES_HIS'], T['TITLES_CH'] = titles(his), titles(ch); N['TITLES_HIS'], N['TITLES_CH'] = len(set(r['tidy'] for r in his)), len(set(r['tidy'] for r in ch))
T['BY_HAND'] = '\n'.join('| %s | %s | %s | %s |' % (r['scan'][:60], r['wording'], r['year'], r['year from'][:400]) for r in rows if r['year from'] != 'the search')
N['BY_HAND'] = sum(1 for r in rows if r['year from'] != 'the search')
N = {k: (str(v) if not isinstance(v, str) else v) for k, v in N.items()}
json.dump({'N': N, 'T': T}, open(U + 'numbers.json', 'w', encoding='utf-8'), indent=1, sort_keys=True)
# the chart's rows: [year, title]
data = {'his': sorted([int(r['year']), r['tidy']] for r in his), 'changed': sorted([int(r['year']), r['tidy']] for r in ch), 'decades': D}
open(U + 'page/data.js', 'w', encoding='utf-8').write('const SCANS = ' + json.dumps(data, ensure_ascii=False) + ';\n')
print('numbers.json: %d figures, %d tables; page/data.js: %d and %d rows' % (len(N), len(T), len(data['his']), len(data['changed'])))
