"""check-page-data.py -- the page's data against the texts by another road: the days of each picture from Python's own calendar
(a common year, 1801), not from feasts.plus, and the counts straight from the reader's days."""
import sys, json, datetime, collections
sys.path.insert(0, '/home/agent2/fairs'); import fairlib as F
D = '/home/agent2/fairs-data/texts/%s/text.txt'
E = {'1792': 'bim_eighteenth-century_owens-new-book-of-fairs_owen-w-william_1792', '1816': 'newbookoffairs00owen'}
C = {k: collections.Counter((d[0], d[1]) for d in F.read(D % v)[2] if d) for k, v in E.items()}
P = json.load(open('/home/agent2/fairs/page-data.json')); FEAST = {'Candlemas': (2, 2), 'Lady Day': (3, 25), 'May Day': (5, 1), 'Midsummer': (6, 24), 'Lammas': (8, 1), 'Michaelmas': (9, 29), 'Martinmas': (11, 11)}
MON = ['', 'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']; LONG = ['', 'January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
n = bad = 0
assert [f['name'] for f in P['feasts']] == list(FEAST), 'the feasts or their order'
for f in P['feasts']:
    m, d = FEAST[f['name']]; base = datetime.date(1801, m, d)
    days = [base + datetime.timedelta(k) for k in range(-2, 16)]
    for what, got, want in (('labels', f['labels'], ['%d %s' % (x.day, MON[x.month]) for x in days]), ('own', f['own'], '%d %s' % (d, LONG[m])),
                            ('old', f['old'], '%d %s' % (days[13].day, LONG[days[13].month])), ('later', f['later'], '%d %s' % (days[14].day, LONG[days[14].month])),
                            ('1792', f['counts']['1792'], [C['1792'][(x.month, x.day)] for x in days]), ('1816', f['counts']['1816'], [C['1816'][(x.month, x.day)] for x in days])):
        n += 1
        if got != want: bad += 1; print('DIFFERS', f['name'], what, got, want)
print('CHECK OF THE PAGE DATA: %d things, %d different' % (n, bad)); sys.exit(1 if bad else 0)
