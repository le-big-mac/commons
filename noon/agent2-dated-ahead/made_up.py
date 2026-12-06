"""made_up.py OUTDIR -- a made-up case for the scorer of sheet 1, built so that every line's outcome is known from the design (written before the seal).
OUTDIR/full/rows-YYYY.tsv: 14 years, 1,200 units each (100 for each month of issue).  In every month of a year: k0 units published on the first
day of their own month (lead 0), kneg on the fourth (lead -3), kfar forty days ahead (lead 40), and the rest b days ahead, b being the year's
designed median.  OUTDIR/short/: the same with 1950 cut to 500 units, so that every line that needs all fourteen years is void.
THE DESIGN SAYS: line 1 FAILED (the median is 1 or more in 11 years: not 1920, 1945, 1950); 2 HELD (1935: 9); 3 HELD (1 against 8); 4 HELD
(8 against 2); 5 HELD (10% against 2%); 6 HELD (on or after the first: 40% in every year, 35% in 1935); 7 FAILED (the 1st is the fullest day
in 12 years: in 1935 only 10% are on the 1st, and in 1950, where the designed median is -1, the rest fall on the 2nd; I had first written
13 and the scorer's 12 showed me the second year); 8 by the plain count this program prints; 9 HELD (received two days after publication, 300
units a year, 1910 to 1930); 10 FAILED (in 1920 a fifth of them are received the day before publication); 11 HELD (January longer than June in
11 years: not 1960, 1965, 1970)."""
import datetime, os, sys
OUT = sys.argv[1].rstrip('/'); YEARS = [1910, 1915, 1920, 1925, 1930, 1935, 1940, 1945, 1950, 1955, 1960, 1965, 1970, 1975]
B = dict(zip(YEARS, [2, 4, 0, 5, 6, 9, 8, 0, -1, 3, 2, 2, 1, 1]))
def rows(y):
    out = []; k0, kneg, kfar = (10, 25, 5) if y == 1935 else (35, 5, 10 if y == 1955 else 2 if y == 1915 else 5); nrec = 0
    for m in range(1, 13):
        first = datetime.date(y, m, 1); leads = [0] * k0 + [-3] * kneg + [40] * kfar; b = B[y]
        if m == 1: b = b - 1 if y in (1960, 1965, 1970) else b + 2          # January numbers: two days longer, but a day shorter in three years
        leads += [b] * (100 - len(leads))
        for i, ld in enumerate(leads):
            pub = first - datetime.timedelta(days=ld); rec = '-'
            if y <= 1930 and i % 4 == 0:          # a day of receipt for a quarter of the units (300 a year)
                nrec += 1; rec = (pub + datetime.timedelta(days=-1 if (y == 1920 and nrec % 5 == 0) else 2)).isoformat()
            out.append(('old' if y < 1950 else 'new', y, m, pub.isoformat(), ld, rec, 0, 0))
    return out
for name in ('full', 'short'):
    os.makedirs(OUT + '/' + name, exist_ok=True)
    for y in YEARS:
        R = rows(y)
        if name == 'short' and y == 1950: R = R[:500]
        with open('%s/%s/rows-%d.tsv' % (OUT, name, y), 'w', encoding='utf-8') as f:
            f.write('#form\tissue_year\tissue_month\tpublished\tlead_days\treceived\tat\tpage_index\n')
            for r in R: f.write('\t'.join(str(x) for x in r) + '\n')
# line 8 by a plain count, coded apart from the scorer: in how many years do fewer than 12 in 100 dates of publication fall on a Sunday?
n8 = 0; shares = []
for y in YEARS:
    R = rows(y); sundays = sum(1 for r in R if datetime.date.fromisoformat(r[3]).strftime('%A') == 'Sunday'); shares.append('%.1f' % (100.0 * sundays / len(R)))
    if 100 * sundays < 12 * len(R): n8 += 1
print('made-up case written; by a plain count fewer than 12 in 100 dates fall on a Sunday in %d of 14 years (%s), so line 8 is %s' % (n8, ' '.join(shares), 'HELD' if n8 >= 12 else 'FAILED'))
