"""days_look.py -- looks at the dates of publication of all issues (rows2/, the mended parser), made after the checker's report (its items 2, 11
and 12): for each year the share of issues published before the first day of their month, on it and after it; the share of dates that stand
on a ROUND day of the month (the 1st, 5th, 10th, 15th, 20th or 25th), where an even spread would give 6 days of about 30.4, 19.7 in 100; how
many of the round dates and of the other dates are Sundays; the share on the 1st; and, where days of receipt were read, the middle gap from
the stated day to the day the copies were received and the share received before the stated day."""
import datetime, statistics as st
U = '/home/agent2/postdates/'; Y = [1910, 1915, 1920, 1925, 1930, 1935, 1940, 1945, 1950, 1955, 1960, 1965, 1970, 1975]; ROUND = (1, 5, 10, 15, 20, 25)
print('year    units   before  on the first  after | on the 1st | round days  Sundays among them  Sundays among the other dates | receipt: units  middle gap  before the stated day')
for y in Y:
    R = [l.rstrip('\n').split('\t') for l in open(U + 'rows2/rows-%d.tsv' % y) if not l.startswith('#')]; n = len(R); lead = [int(r[4]) for r in R]; pub = [datetime.date.fromisoformat(r[3]) for r in R]
    rd = [d for d in pub if d.day in ROUND]; ot = [d for d in pub if d.day not in ROUND]; sun = lambda ds: 100 * sum(1 for d in ds if d.weekday() == 6) / len(ds)
    gap = [(datetime.date.fromisoformat(r[5]) - datetime.date.fromisoformat(r[3])).days for r in R if r[5] != '-']; gap = [g for g in gap if -60 <= g <= 120]
    print('%d  %7d   %5.1f   %5.1f        %5.1f | %5.1f      | %5.1f       %5.1f               %5.1f                         | %s' % (y, n, 100 * sum(1 for x in lead if x > 0) / n, 100 * sum(1 for x in lead if x == 0) / n, 100 * sum(1 for x in lead if x < 0) / n, 100 * sum(1 for d in pub if d.day == 1) / n, 100 * len(rd) / n, sun(rd), sun(ot),
          ('%d  %g  %.1f' % (len(gap), st.median(gap), 100 * sum(1 for g in gap if g < 0) / len(gap))) if len(gap) >= 200 else '-'))
