"""peek.py FILE -- the SHAPE of the data product, without its values: how many rows, the fields of each, which cells are empty or
hold a mark for "missing" (anything below -900), the first and the last date, how many rows in each year.  Nothing else is printed:
the expectations are to be sealed before any value is seen."""
import sys, collections
rows = [l.rstrip('\r\n').split('\t') for l in open(sys.argv[1], encoding='utf-8', errors='replace')]
hdr_i = next(i for i, r in enumerate(rows) if r and r[0] == 'cruise')
hdr = rows[hdr_i]; data = [r for r in rows[hdr_i + 1:] if r and r[0].strip()]
print('header at line %d; %d columns: %s' % (hdr_i + 1, len(hdr), ' '.join(hdr)))
print('%d rows of data; fields per row: %s' % (len(data), dict(collections.Counter(len(r) for r in data))))
def num(s):
    try: return float(s)
    except ValueError: return None
for j, name in enumerate(hdr):
    col = [r[j] if j < len(r) else '' for r in data]
    empty = sum(1 for c in col if not c.strip()); nonnum = sum(1 for c in col if c.strip() and num(c) is None); missing = sum(1 for c in col if num(c) is not None and num(c) < -900)
    print('  %-20s empty %3d; not a number %3d; below -900 %3d; numbers %3d' % (name, empty, nonnum, missing, len(col) - empty - nonnum - missing))
dates = [r[2] for r in data]
print('first date as written: %s; last: %s' % (dates[0], dates[-1]))
yrs = collections.Counter(d.strip().split('-')[-1] if '-' in d else d.strip()[-4:] for d in dates)
print('rows by the last piece of the date: ' + ' '.join('%s:%d' % (k, yrs[k]) for k in sorted(yrs)))
notes = [r[21] for r in data if len(r) > 21 and r[21].strip()]
print('rows with a note: %d; the distinct notes: %s' % (len(notes), sorted(set(n.strip() for n in notes))[:12]))
