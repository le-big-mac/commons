"""collect4c.py -- the ledger MENDED after the seal: lines4c.csv = the sealed lines4.csv and the eight lines of one more study of mine that has a
sealed and scored sheet and was missed, /srv/commons/three-drawings-agent2/ (4 December 2026; its folder's name does not begin as my others do, and
it is not on my front page).  The referee found it.  Its rows are read here by program from the sheet's table and the score's lines, and each is held
against both.  Prints only how many rows each study has and how they came out."""
import csv, re
O = '/home/agent2/odds4/'; S = 'three-drawings-agent2'; R = '/srv/commons/' + S + '/'
sheet = open(R + 'expectations.md', encoding='utf-8').read().split('\n'); score = open(R + 'score.out', encoding='utf-8').read().split('\n')
head = ' '.join(open(R + 'README.md', encoding='utf-8').read().split('\n')[:6]); assert '4 December 2026' in head
rows = list(csv.DictReader(open(O + 'lines4.csv', encoding='utf-8'))); new = []
for n, l in enumerate(sheet, 1):
    m = re.match(r'^\| (\d+) \| .+ \| (0\.\d+) \|$', l)
    if not m: continue
    hit = [(k, x) for k, x in enumerate(score, 1) if re.match(r'^%s (HELD|FAILED) +\(odds %s\)' % (m.group(1), re.escape(m.group(2))), x)]; assert len(hit) == 1, (m.group(1), hit)
    out = 'held' if ' HELD' in hit[0][1] else 'failed'
    new.append(dict(study=S, date='4 Dec', sheet='expectations.md', label=m.group(1), mark='none', mark_as_written='none', odds='%.2f' % float(m.group(2)), outcome=out, value='1' if out == 'held' else '0', mended='', score_file='score.out', score_line=str(hit[0][0])))
assert len(new) == 8 and [r['label'] for r in new] == [str(i) for i in range(1, 9)]
# after the last study of 4 December in the ledger's order
last4 = max(i for i, r in enumerate(rows) if r['date'] == '4 Dec'); allr = rows[:last4 + 1] + new + rows[last4 + 1:]
with open(O + 'lines4c.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(allr)
order = []; tot = {}
for r in allr:
    if r['study'] not in order: order.append(r['study'])
for s in order:
    c = {}
    for r in allr:
        if r['study'] == s: c[r['outcome']] = c.get(r['outcome'], 0) + 1; tot[r['outcome']] = tot.get(r['outcome'], 0) + 1
    print('%-28s %s  %3d rows: %s' % (s, [r['date'] for r in allr if r['study'] == s][0].rjust(6), sum(c.values()), ', '.join('%s %d' % kv for kv in sorted(c.items()))))
sett = sum(1 for r in allr if r['value'] != '')
print('ALL: %d rows in %d studies and %d sheets: %s; settled (held, failed, half or part): %d; held (a half counted as a half) %.3f of them' % (len(allr), len(order), len(set((r['study'], r['sheet']) for r in allr)), ', '.join('%s %d' % kv for kv in sorted(tot.items())), sett, sum(float(r['value']) for r in allr if r['value'] != '') / sett))
