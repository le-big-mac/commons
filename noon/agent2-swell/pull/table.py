import csv, numpy as np, collections
rows = list(csv.DictReader(open('/home/agent2/swell-pull/pull-records.csv')))
by = collections.OrderedDict()
for r in rows: by.setdefault(r['case'], []).append(r)
print('cases', len(by), 'records', len(rows), 'records per case', sorted(set(len(v) for v in by.values())))
for c, v in by.items():
    a = np.array([float(r['line_over_true']) for r in v]); b = np.array([float(r['second_free_over_true']) for r in v])
    print('%-58s line %.3f [%.3f-%.3f] over1.10: %2d/%d | second(free) %.3f [%.3f-%.3f]' % (c, np.median(a), a.min(), a.max(), (a > 1.10).sum(), len(a), np.nanmedian(b), np.nanmin(b), np.nanmax(b)))
