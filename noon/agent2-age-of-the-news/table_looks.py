"""table_looks.py TABLES.tsv -- the world in days, from the 33 "LATEST DATES" tables of 1848 as two blind readers read them.
Spellings of one place are joined (JOIN below).  For each place: on how many tables it stands, the youngest age any table gives
it, the median age over its tables, the age on the first table after each change of its day (the news then is as fresh as the table
ever shows it), and its day on the table of 12 September.  An AGE is the table's day less the entry's day.  A table is only as fresh as
its keeper made it: an entry left standing looks older than the news was; the age just after a change suffers least from that.
Prints the places from the nearest to the furthest by the median of their ages just after a change."""
import csv, datetime, sys, collections
JOIN = {'cubahavana': 'cuba', 'brazilrio': 'riodejaneiro', 'brazil': 'riodejaneiro', 'capegdhope': 'capeofgoodhope', 'portocabello': 'puertocabello', 'copenhagn': 'copenhagen', 'valetto': 'malta', 'losangelos': 'cityofangels', 'missionarystation': 'oregon', 'oregoncity': 'oregon'}
NAME = {'cuba': 'Havana (Cuba)', 'riodejaneiro': 'Rio de Janeiro', 'capeofgoodhope': 'Cape of Good Hope', 'puertocabello': 'Puerto Cabello', 'malta': 'Malta (Valetta)', 'cityofangels': 'City of Angels (Los Angeles)', 'oregon': 'Oregon', 'neworleans': 'New Orleans', 'constantinoe': 'Constantinople', 'jamestn': 'Jamestown (St Helena)', 'stgeorge': 'St George (Bermuda)', 'vandiemansland': "Van Diemen's Land", 'newzealand': 'New Zealand', 'sandwichislands': 'Sandwich Islands (Hawaii)', 'cityofmexico': 'City of Mexico', 'veracruz': 'Vera Cruz', 'lapaz': 'La Paz (Lower California)', 'santafe': 'Santa Fe', 'hongkong': 'Hong Kong', 'stpetersburg': 'St Petersburg', 'hayti': 'Hayti', 'rivergambia': 'River Gambia', 'montevideo': 'Monte Video', 'britishguiana': 'British Guiana', 'stdomingo': 'St Domingo', 'stmartins': "St Martin's", 'stthomas': 'St Thomas', 'buenosayres': 'Buenos Ayres'}
R = [r for r in csv.DictReader(open(sys.argv[1], encoding='utf-8', newline=''), delimiter='\t', quoting=csv.QUOTE_NONE)]
P = collections.defaultdict(list)
for r in R:
    k = JOIN.get(r['key'].rstrip('+'), r['key'].rstrip('+'))
    if r['day']: P[k].append((datetime.date.fromisoformat(r['date']), datetime.date.fromisoformat(r['day']), r['place']))
def med(a): a = sorted(a); n = len(a); return a[n // 2] if n % 2 else (a[n // 2 - 1] + a[n // 2]) / 2
rows = []
for k, v in P.items():
    v.sort(); ages = [(t - d).days for t, d, p in v]; fresh = [(t - d).days for (t0, d0, p0), (t, d, p) in zip(v, v[1:]) if d > d0]; back = sum(1 for (t0, d0, p0), (t, d, p) in zip(v, v[1:]) if d < d0)
    s12 = next(((t - d).days for t, d, p in v if t == datetime.date(1848, 9, 12)), None)
    rows.append((med(fresh) if fresh else 9999, k, len(v), min(ages), med(ages), fresh, back, s12))
rows.sort()
print('%-30s %6s %8s %7s %9s %8s %s' % ('place', 'tables', 'youngest', 'median', 'changes', 'after a', 'on 12 Sept'))
print('%-30s %6s %8s %7s %9s %8s' % ('', '', '', '', '', 'change'))
for m, k, n, lo, md, fresh, back, s12 in rows:
    print('%-30s %6d %8d %7s %9d %8s %s%s' % (NAME.get(k, k.capitalize()), n, lo, md, len(fresh), '-' if m == 9999 else m, '-' if s12 is None else s12, '   (went backward %d time%s)' % (back, '' if back == 1 else 's') if back else ''))
print('%d places with a day on at least one table; %d with at least one change' % (len(rows), sum(1 for r in rows if r[5])))
