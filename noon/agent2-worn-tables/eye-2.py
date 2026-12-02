"""eye-2.py KEY REPORT OUT.csv -- from the classers' lines for the chain sheets (KEY: which leaves each sheet shows), what the eye says that the
program had wrong: 'notlog' for a copy whose note says that the table is not one of logarithms of numbers (a traverse table, a table of
antilogarithms); 'drop' with the leaf for a sheet where exactly one of the end pages b, e is not the main table while c and d are."""
import csv, re, sys
key, rep, out = sys.argv[1:4]
K = {int(r['sheet']): r for r in csv.DictReader(open(key))}
L = {int(m.group(1)): (m.group(2, 3, 4, 5, 6, 7), m.group(8)) for m in re.finditer(r'^sheet (\d\d): a=(.) b=(.) c=(.) d=(.) e=(.) f=(.) \|(.*)$', open(rep, encoding='utf-8').read(), re.M)}
assert set(L) == set(K), (len(L), len(K))
rows = []
for s in sorted(K):
    lab, note = L[s]; it = K[s]['identifier']
    m = re.search(r'NOT a table of logarithms|antilogarithm table|traverse table', note, re.I)
    if m: rows.append((it, 'notlog', '', m.group(0))); continue
    bad = [k for k, x in zip('bcde', lab[1:5]) if x != 'M']
    if bad in (['b'], ['e']): rows.append((it, 'drop', K[s][bad[0]], bad[0] + '=' + lab['abcdef'.index(bad[0])]))
with open(out, 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['identifier', 'what', 'leaf', 'why']); w.writerows(rows)
for r in rows: print(*r)
print('%d not tables of logarithms of numbers; %d end leaves dropped' % (sum(r[1] == 'notlog' for r in rows), sum(r[1] == 'drop' for r in rows)))
