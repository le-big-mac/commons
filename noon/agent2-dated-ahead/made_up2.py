"""made_up2.py OUTDIR -- a made-up case for the scorer of sheet 2, built so that every line's outcome is known from the design (written before the seal).
Eleven magazines, twelve units each a year; in 1910 and 1915 only five of them (so those two years are NOT scored).  Every magazine's units have
one lead, but Fortune's alternate 8 days below and above it.  Four magazines stand at the year's BASE (1920: 8, 1925: 9, 1930: 12, 1935: 14,
1940: 13, 1945: 6, 1950: 6, 1955: 4, 1960: 4, 1965: 6, 1970: 7, 1975: 9; 1910 and 1915: 7); the three women's magazines too, but 20 each in
1940, and 3, 0 and 25 in 1945; Popular Science 6, but 14 in 1930; the three comic books 45, but Detective Comics 25 in 1955.
THE DESIGN SAYS: the panel's lead is the base in every scored year but 1940 (20) and 1945 (6).  Line 1 HELD (below 5 in two years: 1955, 1960);
2 HELD (6 against 20); 3 HELD (largest in 1940); 4 HELD (all but one magazine-year above 0); 5 FAILED (Detective Comics 1955); 6 HELD (only
Fortune's units lie more than 10 days apart); 7 HELD (all issues' upper quartile is made 5 in every year: the panel is at or above it in 10 of
the 12 scored years); 8 HELD (9 against 4); 9 FAILED (Popular Science 14 in 1930); 10 FAILED (the Woman's Home Companion 25 against 20)."""
import datetime, os, sys
OUT = sys.argv[1].rstrip('/'); YEARS = [1910, 1915, 1920, 1925, 1930, 1935, 1940, 1945, 1950, 1955, 1960, 1965, 1970, 1975]
BASE = dict(zip(YEARS, [7, 7, 8, 9, 12, 14, 13, 6, 6, 4, 4, 6, 7, 9])); AT = ['Esquire', 'Fortune', 'Outdoor Life', 'Sunset']; W = ["Ladies' Home Journal", "McCall's", "Woman's Home Companion"]; C = ['Action Comics', 'Detective Comics', "Walt Disney's Comics and Stories"]
os.makedirs(OUT + '/panel', exist_ok=True); os.makedirs(OUT + '/rows', exist_ok=True)
for y in YEARS:
    L = {m: BASE[y] for m in AT + W}; L['Popular Science'] = 14 if y == 1930 else 6
    for m in C: L[m] = 45
    if y == 1955: L['Detective Comics'] = 25
    if y == 1940: L.update({m: 20 for m in W})
    if y == 1945: L.update(dict(zip(W, [3, 0, 25])))
    if y in (1910, 1915): L = {m: L[m] for m in ('Popular Science', 'Esquire', 'Fortune', 'Outdoor Life', 'Sunset')}
    with open('%s/panel/panel-%d.tsv' % (OUT, y), 'w', encoding='utf-8') as f:
        f.write('#magazine\tform\tissue_year\tissue_month\tpublished\tlead_days\treceived\tat\tpage_index\n')
        for m, ld in L.items():
            for mo in range(1, 13):
                d = ld + ((8 if mo % 2 else -8) if m == 'Fortune' else 0); pub = datetime.date(y, mo, 1) - datetime.timedelta(days=d)
                f.write('\t'.join(str(x) for x in (m, 'old', y, mo, pub.isoformat(), d, '-', 0, 0)) + '\n')
            if m == 'Sunset': f.write('\t'.join(str(x) for x in (m, 'old', y, 1, (datetime.date(y, 1, 1) - datetime.timedelta(days=ld)).isoformat(), ld, '-', 5, 0)) + '\n')          # one unit twice (it must count once)
    with open('%s/rows/rows-%d.tsv' % (OUT, y), 'w', encoding='utf-8') as f:          # all issues: 100 units with leads -20 ... 5, so made that the upper quartile is 5
        f.write('#form\tissue_year\tissue_month\tpublished\tlead_days\treceived\tat\tpage_index\n')
        for i in range(100): f.write('\t'.join(str(x) for x in ('old', y, 6, '%d-06-01' % y, 5 if i >= 60 else -20, '-', 0, 0)) + '\n')
print('made-up case for sheet 2 written')
