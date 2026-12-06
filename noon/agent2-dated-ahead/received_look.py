"""received_look.py: the day the two copies were received against the stated day of publication, for the named magazines.

Written after the checker's report (its item 11): from 1910 to 1930 the catalog prints, after the day of publication,
"2 c." and the day the two deposit copies were received.  days_look.py gives the gap for ALL units; this gives it for
the units of the named magazines in the scored years that have such days (1915, 1925, 1930; the title reader does not
fit the volume of 1910, and 1920 was not scored).  Writes nothing but what it prints.
"""
import csv, datetime, statistics as st
U = '/home/agent2/postdates/'
def gaps(path, named):
    out = []
    for r in csv.reader(open(path, encoding='utf-8'), delimiter='\t'):
        if r[0].startswith('#'): continue
        pub, rec = (r[4], r[6]) if named else (r[3], r[5])
        if rec == '-': continue
        g = (datetime.date.fromisoformat(rec) - datetime.date.fromisoformat(pub)).days
        if abs(g) <= 120: out.append((g, r[0] if named else ''))
    return out
def say(tag, g):
    n = len(g); b = sum(1 for x, _ in g if x < 0); s = sum(1 for x, _ in g if x == 0); a = n - b - s
    print('%-28s %5d units with a day of receipt: received before the stated day %4d (%4.1f in 100), on it %4d, after it %5d; middle gap %s days' % (tag, n, b, 100 * b / n, s, a, ('%.1f' % st.median(x for x, _ in g)).rstrip('0').rstrip('.')))
    return n, b
tot = [0, 0]; names = {}
for y in (1915, 1925, 1930):
    g = gaps(U + 'panel/panel-%d.tsv' % y, True); n, b = say('named magazines, %d' % y, g); tot[0] += n; tot[1] += b
    for x, m in g: names.setdefault(m, [0, 0]); names[m][0] += 1; names[m][1] += x < 0
    say('all units, %d' % y, gaps(U + 'rows2/rows-%d.tsv' % y, False))
print('NAMED MAGAZINES, the three years together: %d units with a day of receipt; received before the stated day %d (%.0f in 100)' % (tot[0], tot[1], 100 * tot[1] / tot[0]))
print('MAGAZINES with such units: %d; with the copies before the stated day at least once: %d; never: %d' % (len(names), sum(1 for m in names if names[m][1] > 0), sum(1 for m in names if names[m][1] == 0)))
print('by magazine (units with a day of receipt, of which received before the stated day): ' + '; '.join('%s %d, %d' % (m, names[m][0], names[m][1]) for m in sorted(names)))
