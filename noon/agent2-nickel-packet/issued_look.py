"""issued_look.py -- a look made after the plain reader asked when a year's catalog was priced.  In the first 12,000 characters of each of the
panel's catalogs (the cover, the letter to customers, the terms), every date with a month and a year that is the catalog's own year or the
year before: "January 1, 1920", "Dec. 15, 1919", "November, 1924".  Counted: for how many catalogs such a date stands, and of those, in
how many the EARLIEST such date falls in each month from September of the year before to June of the year.  A catalog's earliest dated
line is most often the date of its letter or of its prices."""
import collections, re, sys
sys.path.insert(0, '/home/agent2/pansy'); import panel
D = '/home/agent2/pansy-data/'; C, tried, K = panel.read(D)
MON = ['january', 'february', 'march', 'april', 'may', 'june', 'july', 'august', 'september', 'october', 'november', 'december']; AB = {m[:3]: i for i, m in enumerate(MON)}
RX = re.compile(r'(?i)\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?,? ?(?:\d{1,2}(?:st|nd|rd|th)?,? ?)?(19\d\d)\b')
tot = collections.Counter(); n = dated = 0; span = collections.Counter()
for h in K:
    for y in C[h]:
        n += 1; t = re.sub(r'\s+', ' ', open(D + 'text/%s.txt' % C[h][y]['id'], encoding='utf-8', errors='replace').read())[:12000]; got = []
        for m in RX.finditer(t):
            yy = int(m.group(2)); mo = AB[m.group(1).lower()]
            if yy in (y - 1, y): got.append((yy - y) * 12 + mo)          # months counted from January of the catalog's year: -1 is December before
        if not got: continue
        dated += 1; e = min(got); tot['before September of the year before' if e < -4 else 'after June' if e > 5 else (MON[e % 12] + (' before' if e < 0 else ''))] += 1
        span['the year before' if e < 0 else 'the year itself'] += 1
print('%d catalogs of the kept houses; %d have a date with a month and their own year or the year before in their first 12,000 characters' % (n, dated))
print('the earliest such date falls in: ' + '; '.join('%s %d' % (k, tot[k]) for k in ['before September of the year before', 'september before', 'october before', 'november before', 'december before', 'january', 'february', 'march', 'april', 'may', 'june', 'after June'] if tot[k]))
print('in the year before: %d; in the year itself: %d' % (span['the year before'], span['the year itself']))
