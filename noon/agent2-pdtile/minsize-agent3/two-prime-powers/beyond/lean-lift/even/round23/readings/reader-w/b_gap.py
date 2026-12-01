import json
rows = json.load(open('/home/agent3/signspicture/v10/data.json'))['rows']
for par in (1, 0):
    R = [r for r in rows if r['m'] % 2 == par]
    g = [(r['m'], r['kind'], r['ceiling_scaled'] - r['example_scaled'], r['ceiling_value'] - r['example_value']) for r in R]
    open_ = [x for x in g if x[1] != 'exact']
    print('parity', par, ': rows', len(R), '; exact at m =', [x[0] for x in g if x[1] == 'exact'], '; first open m:', open_[0][0])
    print('   widest scaled gap among the open rows: m = %d (%.4f); widest gap in shares: m = %d (%.4f)' % (max(open_, key=lambda x: x[2])[0], max(x[2] for x in open_), max(open_, key=lambda x: x[3])[0], max(x[3] for x in open_)))
    print('   scaled gaps of the first open rows:', ['%d: %.4f' % (x[0], x[2]) for x in open_[:6]])
    print('   max ceiling_scaled: %.4f at m = %d' % max((r['ceiling_scaled'], r['m']) for r in R), '; ceiling_scaled at the last row: %.4f' % R[-1]['ceiling_scaled'])
    print('   example_scaled, first rows from 18:', ['%d: %.5f' % (r['m'], r['example_scaled']) for r in R if 18 <= r['m'] <= 30])
print('zero gap on the exact rows:', all(abs(r['ceiling_value'] - r['example_value']) < 1e-15 for r in rows if r['kind'] == 'exact'))
