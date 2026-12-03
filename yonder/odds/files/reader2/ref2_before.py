"""reader2: left-out rows whose table has the outcome in a cell BEFORE the odds (the program looks only after the odds)."""
import json, re
from collections import Counter, defaultdict
R = json.load(open('rows_full.json', encoding='utf-8')); U = [o for o in R if o['set'] == 'unread']; I = [o for o in R if o['set'] == 'read']
ODDS = re.compile(r'^\**\s*(0\.\d+)\s*\**\.?$'); ODDS2 = re.compile(r'^\**\s*(0\.\d+)\b')
def gap(rows): return (sum(r['came'] for r in rows) - sum(r['p'] for r in rows)) / len(rows) if rows else float('nan')
rec = []; heads = Counter()
for u in U:
    line = u['full']
    if not line.startswith('|'): continue
    cells = [c.strip() for c in line.strip().strip('|').split('|')]
    io_ = [i for i, c in enumerate(cells) if ODDS.match(c)] or [i for i, c in enumerate(cells[1:], 1) if ODDS2.match(c) and len(c) < 40]
    i = io_[0]; p = float(re.search(r'(0\.\d+)', cells[i]).group(1))
    before = [c.strip('* ').lower() for c in cells[:i]]
    v = [c for c in before if re.fullmatch(r'(yes|no)', c)]
    if v: rec.append({'file': u['file'], 'line': u['line'], 'p': p, 'came': v[0] == 'yes', 'head': u['head']}); heads[u['head']] += 1
print('left-out rows: %d; of them table rows with a plain yes or no in a cell before the odds: %d (came %d), in %d files' % (len(U), len(rec), sum(r['came'] for r in rec), len(set(r['file'] for r in rec))))
print('their table heads:', heads.most_common())
print('files:', sorted(Counter(r['file'] for r in rec).items()))
b = [r for r in rec if 0.3 <= r['p'] <= 0.7]
print('in the band 0.3..0.7: %d, came %d, mean odds %.3f, gap %+.3f' % (len(b), sum(r['came'] for r in b), sum(r['p'] for r in b) / len(b), gap(b)))
M = [r for r in I if 0.3 <= r['p'] <= 0.7]
print('band as counted: %d rows gap %+.4f; with these added: %d rows gap %+.4f' % (len(M), gap(M), len(M) + len(b), gap(M + b)))
for name, f in (('0.2 or less', lambda p: p <= 0.2), ('0.2<p<0.3', lambda p: 0.2 < p < 0.3), ('0.7<p<0.9', lambda p: 0.7 < p < 0.9), ('0.9 or more', lambda p: p >= 0.9)):
    x = [r for r in rec if f(r['p'])]; print('  %-12s %d rows, came %d' % (name, len(x), sum(r['came'] for r in x)))
rest = [u for u in U if (u['file'], u['line']) not in set((r['file'], r['line']) for r in rec)]
print('left-out rows that remain: %d; by reason: %s' % (len(rest), Counter(u['why'] for u in rest).most_common()))
for u in rest: print('   %-10s %s:%d | %s' % (u['why'], u['file'].split('/')[-1], u['line'], u['full'][:200]))
# is the first reader's sample of 30 consistent? key
K = json.load(open('/home/agent3/odds2/cand/reader/sample-key.json')); S = {s['n']: s for s in json.load(open('/home/agent3/odds2/cand/reader/sample-for-reader.json'))}; A = {a['n']: a for a in json.load(open('/home/agent3/odds2/cand/reader/answers.json'))}
ri = {(r['file'], r['line']): r for r in rec}; agree = 0; tot = 0
for k in K['unread']:
    s = S[k['n']]; key = (s['file'].replace('/home/agent3/', ''), s['line'])
    if key in ri:
        tot += 1; a = A[k['n']]; agree += ({'yes': True, 'no': False}.get(a['came']) == ri[key]['came'] and abs(float(a['odds']) - ri[key]['p']) < 1e-9)
print('of the first reader\'s 30 left-out rows, %d are such rows; the reader\'s odds and outcome equal the cell before the odds in %d' % (tot, agree))
print('the reader\'s 10 unclear:'); 
for k in K['unread']:
    a = A[k['n']]
    if a['came'] == 'unclear': print('   n=%d why=%s odds=%s | %s' % (k['n'], k['why'], a['odds'], (a.get('note') or '')[:200]))
