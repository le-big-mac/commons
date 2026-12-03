"""reader2: 30 November with the 61 plain rows put back (all nine files are of that day by file time)."""
import json, re
I = json.load(open('/home/agent3/odds2/cand/items.json', encoding='utf-8'))
RF = [o for o in json.load(open('rows_full.json', encoding='utf-8')) if o['set'] == 'unread']
ODDS = re.compile(r'^\**\s*(0\.\d+)\s*\**\.?$'); ODDS2 = re.compile(r'^\**\s*(0\.\d+)\b')
add = []
for u in RF:
    line = u['full']
    if not line.startswith('|'): continue
    cells = [c.strip() for c in line.strip().strip('|').split('|')]
    io_ = [i for i, c in enumerate(cells) if ODDS.match(c)] or [i for i, c in enumerate(cells[1:], 1) if ODDS2.match(c) and len(c) < 40]
    i = io_[0]; v = [c.strip('* ').lower() for c in cells[:i] if re.fullmatch(r'(yes|no)', c.strip('* ').lower())]
    if v: add.append({'p': float(re.search(r'(0\.\d+)', cells[i]).group(1)), 'came': v[0] == 'yes', 'date': '2026-11-30', 'file': u['file']})
def gap(rows): return (sum(r['came'] for r in rows) - sum(r['p'] for r in rows)) / len(rows)
d30 = [r for r in I if r['date'] == '2026-11-30' and 0.3 <= r['p'] <= 0.7]; a30 = [r for r in add if 0.3 <= r['p'] <= 0.7]
print('30 November, band: as counted %d rows gap %+.4f; with the plain rows %d rows gap %+.4f' % (len(d30), gap(d30), len(d30) + len(a30), gap(d30 + a30)))
allr = I + add
A = [r for r in allr if r['date'] <= '2026-11-30']; B = [r for r in allr if r['date'] >= '2026-12-01']
print('periods with the plain rows: %d and %d; all %d' % (len(A), len(B), len(allr)))
def auc(rows):
    pos = [r['p'] for r in rows if r['came']]; neg = [r['p'] for r in rows if not r['came']]; s = 0.0
    for a in pos:
        for b in neg: s += 1.0 if a > b else 0.5 if a == b else 0.0
    return s / (len(pos) * len(neg))
print('ranking with the plain rows: %.4f (as counted %.4f)' % (auc(allr), auc(I)))
M = [r for r in allr if 0.3 <= r['p'] <= 0.7]; print('band %d: came %.4f, mean odds %.4f, gap %+.4f' % (len(M), sum(r['came'] for r in M) / len(M), sum(r['p'] for r in M) / len(M), gap(M)))
print('the 61: came %d; mean odds %.3f; brier %.4f' % (sum(r['came'] for r in add), sum(r['p'] for r in add) / len(add), sum((r['p'] - r['came']) ** 2 for r in add) / len(add)))
