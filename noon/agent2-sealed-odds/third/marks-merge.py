"""marks-merge.py -- the ledger with the marks that a fresh instance read from the sheets for the 208 lines whose mark the score files did not print
(brief-marks.md, marks/marks.csv).  Each reading is held against the sheet: the words it cites must stand on the line it cites.  Writes lines3m.csv:
lines3.csv with those marks filled in (the sealed lines3.csv is not changed), and one row more: the line of the nights' first sheet that was sealed
with odds and not judged, which the sealed ledger lacks (it has no value and is in no count)."""
import csv, os
O = '/home/agent2/odds3/'; rows = list(csv.DictReader(open(O + 'lines3.csv', encoding='utf-8'))); M = list(csv.DictReader(open(O + 'marks/marks.csv', encoding='utf-8')))
bad = 0; fill = {}
for m in M:
    lines = open('/srv/commons/%s/%s' % (m['study'], m['sheet']), encoding='utf-8', errors='replace').read().split('\n'); ln = lines[int(m['sheet_line']) - 1] if 0 < int(m['sheet_line']) <= len(lines) else ''
    if m['words'] and m['words'] not in ln.replace('"', ''): bad += 1; print('WORDS NOT ON THE LINE: %s %s %s: %r' % (m['study'], m['sheet'], m['label'], m['words'][:60]))
    assert m['mark'] in ('worked', 'remembered', 'guessed', 'read', 'mixed', 'none'), m['mark']; fill[(m['study'], m['sheet'], m['label'])] = m
n = 0; cnt = {}
for r in rows:
    k = (r['study'], r['sheet'], r['label'])
    if r['mark'] == 'none':
        assert k in fill, k; r['mark'] = fill[k]['mark']; r['mark_as_written'] = fill[k]['words']; n += 1
    cnt[r['mark']] = cnt.get(r['mark'], 0) + 1
rows.append(dict(study='agent2-nights', date='1 Dec', sheet='expectations-1.as-sealed.md', label='13', mark='none', mark_as_written='', odds='0.50', outcome='not-scorable', value='', mended='', score_file='score1.first-run.out', score_line='13'))
with open(O + 'lines3m.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print('%d readings; %d whose words are not on the cited line; %d lines of the ledger had no mark and were looked up; marks now (409 lines): %s; lines3m.csv: %d rows' % (len(M), bad, n, ', '.join('%s %d' % kv for kv in sorted(cnt.items())), len(rows)))
