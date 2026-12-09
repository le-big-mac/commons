"""make-numbers.py DATADIR : every figure of the write-up and the page, from the kept answers and print-outs -> numbers.json, and the
chart's rows -> page/data.js.  A figure in the words is written @@N:KEY@@ and a table @@TABLE:NAME@@; nothing is typed by hand.
The chart's unit is a DATED NUMBER of a paper or a magazine: a scan that carries its own date (the day rule sealed with sheet 1); two
scans of one number (the same date and the same title once its date and volume are cut off) are one; and the few scans whose date
is a catalogue's date of a BOOK or a yearly volume (named by hand below) are counted apart and not drawn."""
import collections, csv, importlib.util, json, os, re, sys
U = os.path.dirname(os.path.abspath(__file__)) + '/'; D = sys.argv[1].rstrip('/') + '/'
spec = importlib.util.spec_from_file_location('joiners2', U + 'joiners2.py'); J = importlib.util.module_from_spec(spec); spec.loader.exec_module(J)
ns = {}; exec(compile(open(U + 'joiners2_eye.py', encoding='utf-8').read(), 'joiners2_eye.py', 'exec'), ns); J.EYE_WORD.update(ns['EYE_WORD']); J.EYE_SCAN.update(ns['EYE_SCAN'])
N = {}; T = {}
# a scan's title without its date, volume and issue; a few by hand, each because the Archive's title is an article's, a bundle's or a code
BY_HAND = {'jstor-25751526': 'The Advocate of Peace', 'jstor-25751525': 'The Advocate of Peace', 'literary-digest-the': 'The Literary Digest',
           'sim_jama_1897-11-20_29_21_0': 'The Journal of the American Medical Association', 'sim_jama_1897-11-20_29_21': 'The Journal of the American Medical Association',
           'xt7k3j391r85': 'The Climax (Richmond, Kentucky)', 'xt7xks6j3k1q': 'The Climax (Richmond, Kentucky)', 'xt7s1r6n1908': 'The Adair County News',
           'bhumika-bhaskar-part-12-by-swami-vidyananda-sarasw': 'Bhumika Bhaskar', '19100127': 'The Baptist Record',
           '19310807-Sea_Coast_Echo': 'The Sea Coast Echo', '19991128-Sea_Coast_Echo': 'The Sea Coast Echo',
           # its record: "Newspaper published in Deseronto, Ontario."; on a page about the New-York Tribune it needs its place
           'the-tribune-december-1889': 'The Tribune (Deseronto, Ontario)'}
MONTH = r'(?:Jan|Feb|March|April|May\b|June|July|Aug|Sept|Oct|Nov|Dec)'
def tidy(f):
    i = str(f.get('identifier'))
    for k, v in BY_HAND.items():
        if i.startswith(k): return v
    t = re.sub(r'\s+', ' ', str(f.get('title')))
    t = re.split(r'\s+\(?\d{4}\b|\s+\(|\s+' + MONTH + r'|\.\s+-\s|\.?:\s|\s+-\s|,\s|;\s', t)[0].strip(' .,')
    return t[:70]
rows = []
for h in J.hits:
    f = h['fields']; c, w, t = J.cls(h); rows.append(dict(scan=str(f.get('identifier')), inner=str(f.get('file_basename') or ''), day=J.day(f), year=J.year(f), cls=c, name=tidy(f)))
# a PLACE is a scan, or one file inside a scan that is a bundle of many (one bundle has the line in two of its files)
N['PLACES'] = len(rows); N['SCANS'] = len(set(r['scan'] for r in rows)); assert len(set((r['scan'], r['inner']) for r in rows)) == len(rows), 'a place in two rows'
dated = [r for r in rows if r['day']]; N['DATED_SCANS'] = len(dated)
# two scans of one number are one; if they disagreed the program would stop
nums = {}
for r in dated:
    k = (r['day'], r['name'])
    if k in nums: assert nums[k]['cls'] == r['cls'], ('two scans of one number read differently', k)
    else: nums[k] = r
nums = sorted(nums.values(), key=lambda r: (r['day'], r['name'])); N['TWICE'] = N['DATED_SCANS'] - len(nums)
# books and yearly volumes whose record carries a full date: that date is a catalogue's, not the print's own (one, of 2025, has 1988 in its title)
BOOKS = ('Heartthrobs in prose and verse dear to the American people', 'The Super Years', 'Streams in the Desert & Springs in the Valley', 'Spray From the Ocean of Thought', "The Old Farmer's Almanac", 'Bhumika Bhaskar', 'Tarbells Teacher GD 89')
books = [r for r in nums if r['name'] in BOOKS]; assert len(books) == len(BOOKS) == len(set(r['name'] for r in books)), sorted(r['name'] for r in books)
N['BOOKS'] = len(books); N['BOOKS_FROM_1989'] = sum(1 for r in books if r['day'] >= '1989'); N['BOOKS_AND'] = sum(1 for r in books if r['cls'] == 'and'); N['BOOKS_BUT'] = sum(1 for r in books if r['cls'] == 'but'); assert N['BOOKS_AND'] + N['BOOKS_BUT'] == N['BOOKS']
T['BOOKS'] = '\n'.join('| %s | %s | %s |' % (r['day'][:4], r['name'], r['cls']) for r in books)
nums = [r for r in nums if r['name'] not in BOOKS]; N['NUMBERS'] = len(nums); assert N['DATED_SCANS'] == N['NUMBERS'] + N['TWICE'] + N['BOOKS']
# a scan that holds MORE THAN ONE number (the checker's third look listed them; named here by title): parts of the Congressional Record, a
# year's proceedings, school-year volumes of one paper, a run of eighteen months, and a month of a paper in one scan.  Each is dated
# to its first day and stands in its own decade.
RUNS = ('Congressional Record', 'Proceedings of the National Association of Elocutionists', 'The Canadian', 'Willoughby Independent', 'Salisbury Advertiser', 'The Tribune (Deseronto, Ontario)', 'The Glenwood Post', 'Daily Press', 'North Hastings Review', 'The Streetsville Review and Port Credit Herald')
runs = [r for r in nums if r['name'] in RUNS]; assert set(r['name'] for r in runs) == set(RUNS), sorted(set(RUNS) - set(r['name'] for r in runs)); N['RUNS'] = len(runs)
c = collections.Counter(r['cls'] for r in nums); N['AND'], N['BUT'], N['NEITHER'], N['UNREAD'] = c['and'], c['but'], c['other'], c['none']; assert sum(c.values()) == len(nums)
dec = collections.defaultdict(collections.Counter)
for r in nums: dec[int(r['day'][:4]) // 10 * 10][r['cls']] += 1
DEC = list(range(1870, 2000, 10)); assert all(1870 <= int(r['day'][:4]) < 2000 for r in nums)
T['DECADES'] = '\n'.join('| %ds | %s | %s | %s |' % (d, dec[d]['and'] or '', dec[d]['but'] or '', (dec[d]['other'] + dec[d]['none']) or '') for d in DEC)
for d in DEC: N['AND_%d' % d], N['BUT_%d' % d], N['BOTH_%d' % d] = dec[d]['and'], dec[d]['but'], dec[d]['and'] + dec[d]['but']
but = sorted(r['day'] for r in nums if r['cls'] == 'but'); first = next(r for r in nums if r['cls'] == 'but' and r['day'] == but[0])
N['FIRST_BUT_DAY'], N['FIRST_BUT_NAME'], N['FIRST_BUT_YEAR'] = first['day'], first['name'], first['day'][:4]
N['AND_BEFORE_FIRST_BUT'] = sum(1 for r in nums if r['cls'] == 'and' and r['day'] < but[0]); N['BUT_BEFORE_1895'] = sum(1 for r in nums if r['cls'] == 'but' and r['day'] < '1895')
turn = next(d for d in DEC if dec[d]['but'] > dec[d]['and']); N['TURN'] = turn
N['AND_FROM_1940'] = sum(1 for r in nums if r['cls'] == 'and' and r['day'] >= '1940'); N['BUT_FROM_1940'] = sum(1 for r in nums if r['cls'] == 'but' and r['day'] >= '1940')
N['LAST_AND_YEAR'] = max(r['day'] for r in nums if r['cls'] == 'and')[:4]
ya = sorted(int(r['day'][:4]) for r in nums if r['cls'] == 'and'); yb = sorted(int(r['day'][:4]) for r in nums if r['cls'] == 'but')
N['AND_FIRST_YEAR'], N['AND_LAST_YEAR'], N['BUT_FIRST_YEAR'], N['BUT_LAST_YEAR'] = ya[0], ya[-1], yb[0], yb[-1]
N['AND_BEFORE_BUT_YEAR'] = sum(1 for y in ya if y < yb[0]); N['AND_FROM_TURN'] = sum(1 for y in ya if y >= turn); N['BUT_FROM_TURN'] = sum(1 for y in yb if y >= turn)
top = lambda c: max(DEC, key=lambda d: dec[d][c]); N['AND_TOP_DEC'], N['BUT_TOP_DEC'] = top('and'), top('but')
fb = next(d for d in DEC if dec[d]['but']); N['FIRST_BUT_DEC'] = fb; N['AND_BEFORE_BUT_DEC'] = sum(1 for y in ya if y < fb); N['AND_IN_BUT_DEC'], N['BUT_IN_BUT_DEC'] = dec[fb]['and'], dec[fb]['but']
# titles that stand on both sides of the chart, and two of them with their years
ta = collections.defaultdict(list); tb2 = collections.defaultdict(list)
for r in nums:
    if r['cls'] == 'and': ta[r['name']].append(int(r['day'][:4]))
    if r['cls'] == 'but': tb2[r['name']].append(int(r['day'][:4]))
N['BOTH_TITLES'] = len(set(ta) & set(tb2)); years = lambda ys: (', '.join(str(y) for y in sorted(ys)[:-1]) + ' and ' + str(sorted(ys)[-1])) if len(ys) > 1 else str(ys[0])
N['ATLANTA_AND'], N['ATLANTA_BUT'], N['LATIMES_AND'], N['LATIMES_BUT'] = years(ta['The Atlanta Constitution']), years(tb2['The Atlanta Constitution']), years(ta['The Los Angeles Times']), years(tb2['The Los Angeles Times'])
# all scans by the record's year
P = [('before 1880', 0, 1879), ('1880 to 1899', 1880, 1899), ('1900 to 1949', 1900, 1949), ('1950 to 1999', 1950, 1999), ('2000 on', 2000, 2099)]
tb = []
for name, lo, hi in P:
    k = collections.Counter(r['cls'] for r in rows if r['year'] is not None and lo <= r['year'] <= hi); tb.append('| %s | %d | %d | %d |' % (name, k['and'], k['but'], k['other'] + k['none']))
    if name == '1880 to 1899': N['REC_AND_1880'], N['REC_BUT_1880'] = k['and'], k['but']; N['REC_SHARE_1880'] = '%.1f' % (100 * k['and'] / (k['and'] + k['but']))
    if name == '2000 on': N['REC_AND_2000'], N['REC_BUT_2000'] = k['and'], k['but']
T['RECORD_YEARS'] = '\n'.join(tb); N['NO_YEAR'] = sum(1 for r in rows if r['year'] is None)
ka = collections.Counter(r['cls'] for r in rows); N['ALL_AND'], N['ALL_BUT'], N['ALL_NEITHER'], N['ALL_UNREAD'] = ka['and'], ka['but'], ka['other'], ka['none']
N['EYE_WORDS'], N['EYE_SCANS'] = len(J.EYE_WORD), len(J.EYE_SCAN)
# the numbers, one row each (for the write-up's fold)
T['NUMBERS'] = '\n'.join('| %s | %s | %s |' % (r['day'], r['name'], {'and': 'and', 'but': 'but', 'other': 'neither', 'none': 'not read'}[r['cls']]) for r in nums)
# the sheets
for k, f in (('1', 'score-1.out'), ('2', 'score-2.out'), ('3', 'score-3.out'), ('4', 'score-4.out')):
    if not os.path.exists(U + f): continue
    s = open(U + f, encoding='utf-8').read(); v = re.findall(r'(?m)^LINE\s+(\d+) \(odds ([\d.]+)\): (HELD|FAILED|NO VERDICT)', s)
    N['S%s_LINES' % k] = len(v); N['S%s_HELD' % k] = sum(1 for x in v if x[2] == 'HELD'); N['S%s_FAILED' % k] = sum(1 for x in v if x[2] == 'FAILED'); N['S%s_NONE' % k] = sum(1 for x in v if x[2] == 'NO VERDICT')
    m = re.search(r'Brier[^\d]*([\d.]+)[^\d]+([\d.]+)[^\d]+([\d.]+)', s)
    if m: N['S%s_BRIER' % k], N['S%s_FLAT' % k], N['S%s_MEAN' % k] = m.group(1), m.group(2), m.group(3)
s1 = open(U + 'score-1.out', encoding='utf-8').read()
m = re.search(r'(?m)^LINE 11 .*"eternal spring is in my heart": (\d+) places; "\.\.\. in my soul": (\d+)', s1); assert m; N['HEART'], N['SOUL'] = '{:,}'.format(int(m.group(1))), m.group(2)
m = re.search(r'(?m)^LINE 10 .*âme (\d+), coeur (\d+), not read (\d+)', s1); assert m; N['AME'], N['COEUR'], N['AME_UNREAD'] = m.group(1), m.group(2), m.group(3)
# sheet 1 as posted, and with line 6 failed as the sheet's own words have it (the checker's reading); the Brier from the sealed odds
v1 = dict((int(n), (float(o), v)) for n, o, v in re.findall(r'(?m)^LINE\s+(\d+) \(odds ([\d.]+)\): (HELD|FAILED|NO VERDICT)', s1)); assert len(v1) == 12 and v1[6][1] == 'NO VERDICT'
br = lambda vv: sum((o - (v == 'HELD')) ** 2 for o, v in vv) / len(vv)
posted = [x for x in v1.values() if x[1] != 'NO VERDICT']; alt = posted + [(v1[6][0], 'FAILED')]
N['S1_BRIER_POSTED'] = '%.3f' % br(posted); N['S1_BRIER_ALT'] = '%.3f' % br(alt); N['S1_ALT_FAILED'] = N['S1_FAILED'] + 1; N['S1_ALT_NONE'] = N['S1_NONE'] - 1
assert N['S1_BRIER_POSTED'] == N.get('S1_BRIER', N['S1_BRIER_POSTED']), (N['S1_BRIER_POSTED'], N.get('S1_BRIER'))
ga = open(U + 'gather-A.out', encoding='utf-8').read()
m = re.search(r'"l\'hiver est sur ma tête": (\d+) places', ga); assert m; N['FR_HIVER'] = m.group(1)
m = re.search(r'"printemps éternel est dans mon": (\d+) places', ga); assert m; N['FR_PRINTEMPS'] = m.group(1)
N['NOT_DRAWN'] = N['NEITHER'] + N['UNREAD']; N['PLACES_C'] = '{:,}'.format(N['PLACES']); N['SCANS_C'] = '{:,}'.format(N['SCANS']); N['DRAWN'] = N['AND'] + N['BUT']
N['WITH_YEAR'] = sum(1 for r in rows if r['year'] is not None); N['LATE_PLACES'] = sum(1 for r in rows if r['year'] is not None and r['year'] >= 1960); N['LATE_DATED'] = sum(1 for r in rows if r['year'] is not None and r['year'] >= 1960 and r['day'])
N['UNDATED'] = '{:,}'.format(N['PLACES'] - N['DATED_SCANS'])
# the Tribune: the letters' date lines and the days to their printing (looks/tribune-letters.out), sheet 4's asking (gather-4.out)
import datetime
tl = dict(re.findall(r'(?m)^FIG (\w+) (.+)$', open(U + 'looks/tribune-letters.out', encoding='utf-8').read()))
N['DELAY'], N['DELAY_MIN'], N['DELAY_MAX'], N['LETTERS_OTHER'] = tl['hugo_gap'], tl['others_min'], tl['others_max'], tl['others']; assert N['DELAY'] == str((datetime.date(1876, 1, 10) - datetime.date(1875, 11, 1)).days)
N['COPY_DAYS'] = (datetime.date(1876, 1, 16) - datetime.date(1876, 1, 10)).days; N['DIGEST_DAYS'] = (datetime.date(1876, 2, 12) - datetime.date(1876, 1, 10)).days
g4 = open(U + 'gather-4.out', encoding='utf-8').read(); w4 = dict(re.findall(r'(?m)^"(\w+)": (\d+) pages in all', g4)); assert len(w4) == 6, w4
for k, v in w4.items(): N['RARE_' + k.upper()] = v
m = re.search(r'pages named: (\d+); by two or more words: (\d+) \(read: (\d+)\); by Gavarni or Goya alone: (\d+) \(read: (\d+)\)', g4); assert m
N['RARE_NAMED'], N['RARE_TWO'], N['RARE_ALONE'] = m.group(1), m.group(2), m.group(4); assert '1876-01-10 p2 | Gavarni Goya Merimee lilacs | not admitted' in g4
lp = dict(re.findall(r'(?m)^FIG (\w+) (.+)$', open(U + 'looks/life-in-paris.out', encoding='utf-8').read())); N['LIP_LETTERS'], N['LIP_FIRST'], N['LIP_LAST'] = lp['letters'], lp['first'], lp['last']; assert lp['dinner'] == '0' and lp['translator'] == '0'
if os.path.exists(U + 'score-3.out'):
    s3 = open(U + 'score-3.out', encoding='utf-8').read(); m = re.search(r'pages of the sweep read: (\d+); admitted: (\d+)', s3); assert m; N['SWEEP_READ'], N['SWEEP_ADMITTED'] = m.group(1), m.group(2)
N = {k: (str(v) if not isinstance(v, str) else v) for k, v in N.items()}
json.dump({'N': N, 'T': T}, open(U + 'numbers.json', 'w', encoding='utf-8'), indent=1, sort_keys=True)
data = {'and': sorted([int(r['day'][:4]), r['name']] for r in nums if r['cls'] == 'and'), 'but': sorted([int(r['day'][:4]), r['name']] for r in nums if r['cls'] == 'but'), 'decades': DEC}
open(U + 'page/data.js', 'w', encoding='utf-8').write('const SCANS = ' + json.dumps(data, ensure_ascii=False) + ';\n')
print('numbers.json: %d figures, %d tables; page/data.js: %d and %d rows' % (len(N), len(T), len(data['and']), len(data['but'])))
print('dated scans %s -> numbers %s (and %s, but %s, neither %s, not read %s); first but %s %s; the decade where but passes and: %s' % (N['DATED_SCANS'], N['NUMBERS'], N['AND'], N['BUT'], N['NEITHER'], N['UNREAD'], N['FIRST_BUT_DAY'], N['FIRST_BUT_NAME'], N['TURN']))
print(T['DECADES'])
