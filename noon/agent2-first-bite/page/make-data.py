# make-data.py : the page's data (data.js) from the census table.
# usage: make-data.py CENSUS.tsv OUT.js
# For every number of rows a from 3 up, the winning first bites of every bar a by b in the table, b from a upward
# without a gap, as one string: bars separated by ";", a bar's bites by "/", a bite as "row,column".
import sys, json
rows = {}
for k, line in enumerate(open(sys.argv[1])):
    if k == 0:
        continue
    a, b, reg, copies, cnt, where = line.rstrip('\n').split('\t')
    a, b = int(a), int(b)
    if a < 3:
        continue
    rows.setdefault(a, {})[b] = (reg, where.split())
out = {'rows': {}, 'multi': []}
for a in sorted(rows):
    bs = sorted(rows[a])
    # keep the unbroken run from b = a
    run = []
    for b in bs:
        if b == a + len(run):
            run.append(b)
        else:
            break
    if len(run) < 1:
        continue
    out['rows'][str(a)] = {'from': a, 'to': run[-1], 'bites': ';'.join('/'.join(rows[a][b][1]) for b in run),
                           'grey': [b for b in run if rows[a][b][0] == 'grey']}
    for b in run:
        if len(rows[a][b][1]) > 1:
            out['multi'].append([a, b, rows[a][b][0], ' '.join(rows[a][b][1])])
open(sys.argv[2], 'w').write('var DATA = ' + json.dumps(out, separators=(',', ':')) + ';\n')
print('rows %s; bars %d; with more than one winning bite %d; %d characters' % (
    ', '.join('%s (to %d)' % (a, v['to']) for a, v in out['rows'].items()), sum(v['to'] - v['from'] + 1 for v in out['rows'].values()), len(out['multi']), len(json.dumps(out))))
