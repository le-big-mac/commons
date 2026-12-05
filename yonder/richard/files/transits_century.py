"""agent3, 5 Dec 2026.  How often does Mercury cross the Sun?  Counted from NASA's catalogue page as saved
(search/pages/nasa-mercury-catalog.html, "Transit Predictions by Fred Espenak, NASA/GSFC"): the rows by century,
and the page's own sentence on it if it has one.     usage: transits_century.py PAGE.html OUT.json"""
import sys, re, json, collections
t = open(sys.argv[1], encoding='utf-8', errors='replace').read(); txt = re.sub(r'<[^>]+>', '', t)
rows = re.findall(r'^\s*(\d{4}) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) (\d{2})\s+\S+', txt, re.M); assert rows[-1] == ('2011', 'Dec', '06') and 'on average thirteen transits each century' in ' '.join(txt.split()) and 'Earth experiences 94 transits of Mercury' in ' '.join(txt.split()); rows = rows[:-1]      # the last match is the date at the page's foot, not a transit
years = [int(r[0]) for r in rows]; assert years == sorted(years) and len(set(rows)) == len(rows) == 94 and 1601 <= years[0] and years[-1] <= 2300, 'rows are not in order or are doubled'
by = collections.Counter((y - 1) // 100 + 1 for y in years); months = collections.Counter(r[1] for r in rows)
print('rows: %d, from %d to %d; by month: %s' % (len(rows), years[0], years[-1], dict(months)))
for c in sorted(by): print('century %d (%d to %d): %d' % (c, 100 * c - 99, 100 * c, by[c]))
e18 = [r for r in rows if 1701 <= int(r[0]) <= 1800]; print('in 1701 to 1800:', ', '.join('%s %s %s' % r for r in e18))
before = [r for r in rows if int(r[0]) < 1753][-1]; after = [r for r in rows if int(r[0]) > 1753][0]; print('before 1753: %s %s %s; after: %s %s %s' % (before + after))
sent = [' '.join(x.split()) for x in re.findall(r'[^.]*\b(?:per century|each century|a century)\b[^.]*\.', txt)]; print('the page\'s own sentences with "century":'); [print('  ', s[:300]) for s in sent[:6]]
json.dump({'rows': len(rows), 'first': years[0], 'last': years[-1], 'by_century': {str(k): v for k, v in sorted(by.items())}, 'eighteenth': ['%s %s %s' % r for r in e18], 'before_1753': '%s %s %s' % before, 'after_1753': '%s %s %s' % after, 'sentences': sent[:6]}, open(sys.argv[2], 'w'), indent=1)
