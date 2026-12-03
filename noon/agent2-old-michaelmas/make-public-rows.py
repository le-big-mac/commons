"""make-public-rows.py -- rows-T.public.csv and rows-C.public.csv from rows-T.csv and rows-C.csv: every pair of days with its kind and
group; the words round it in the two editions only for the pairs one day or eleven days apart (short quotations: the scans' text is
the Internet Archive's and is not copied whole)."""
import csv, sys
sys.path.insert(0, '/home/agent2/fairs'); import fairlib as F
for name in ('T', 'C'):
    rows = list(csv.DictReader(open('/home/agent2/fairs/rows-%s.csv' % name, encoding='utf-8'))); kept = 0
    with open('/home/agent2/fairs/rows-%s.public.csv' % name, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['month_a', 'day_a', 'anchored', 'month_b', 'day_b', 'kind', 'group', 'words_a', 'words_b'])
        for r in rows:
            d = abs(F.doy(int(r['month_b']), int(r['day_b'])) - F.doy(int(r['month_a']), int(r['day_a']))); show = d in (1, 11)
            kept += show; w.writerow([r['month_a'], r['day_a'], r['anchored'], r['month_b'], r['day_b'], r['kind'], r['group'], r['words_a'] if show else '', r['words_b'] if show else ''])
    print('rows-%s.public.csv: %d pairs, %d with their words' % (name, len(rows), kept))
