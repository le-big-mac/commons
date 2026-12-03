"""reader2: the first reader's sample: where the 60 read rows and the 30 left-out rows fall; redo check_reader's comparison."""
import json
from collections import Counter
C = '/home/agent3/odds2/cand/'
K = json.load(open(C + 'reader/sample-key.json', encoding='utf-8')); A = {a['n']: a for a in json.load(open(C + 'reader/answers.json', encoding='utf-8'))}
S = {s['n']: s for s in json.load(open(C + 'reader/sample-for-reader.json', encoding='utf-8'))}
I = json.load(open(C + 'items.json', encoding='utf-8')); U = json.load(open(C + 'unread.json', encoding='utf-8'))
print('key keys', list(K.keys()), len(K['read']), len(K['unread']), 'first read entry', K['read'][0], 'first unread', K['unread'][0])
idx = {(r['file'], r['line']): r for r in I}; uidx = {(u['file'], u['line']): u for u in U}
ok = 0; band = 0; ps = []
for k in K['read']:
    s = S[k['n']]; f = s['file'].replace('/home/agent3/', '')
    r = idx.get((f, s['line']))
    if r is not None and abs(r['p'] - k['p']) < 1e-9 and r['came'] == k['came']: ok += 1
    ps.append(k['p']); band += 0.3 <= k['p'] <= 0.7
print('60 read rows found in items.json with the same odds and outcome:', ok, '; in the band 0.3..0.7:', band, '; came in key:', sum(k['came'] for k in K['read']))
agree = sum(1 for k in K['read'] if A[k['n']]['odds'] is not None and abs(float(A[k['n']]['odds']) - k['p']) < 1e-9 and {'yes': True, 'no': False}.get(A[k['n']]['came']) == k['came'])
print('reader agrees with the program on', agree, 'of', len(K['read']))
inun = sum(1 for k in K['unread'] if (S[k['n']]['file'].replace('/home/agent3/', ''), S[k['n']]['line']) in uidx)
un = Counter(A[k['n']]['came'] for k in K['unread'])
print('30 left-out rows found in unread.json:', inun, '; reader:', dict(un))
# the 30: odds and reading, band
import re
rows = []
for k in K['unread']:
    a = A[k['n']]; rows.append((a['odds'], a['came']))
b = [(p, c) for p, c in rows if p is not None and 0.3 <= float(p) <= 0.7]
print('of the 30, in the band by the reader\'s odds: %d: %s' % (len(b), dict(Counter(c for p, c in b))))
yn = [(float(p), c == 'yes') for p, c in rows if c in ('yes', 'no') and p is not None]
print('the 20 read as yes or no: mean odds %.3f, came %d; in the band: %d rows, came %d, mean odds %.3f' % (sum(p for p, c in yn) / len(yn), sum(c for p, c in yn), sum(1 for p, c in yn if 0.3 <= p <= 0.7), sum(c for p, c in yn if 0.3 <= p <= 0.7), sum(p for p, c in yn if 0.3 <= p <= 0.7) / max(1, sum(1 for p, c in yn if 0.3 <= p <= 0.7))))
notes = [(n, a['came'], a.get('note', '')) for n, a in A.items() if a.get('note') and n in set(k['n'] for k in K['read'])]
print('read rows with a note from the reader:', len(notes))
for n, c, t in notes: print('   n=%d %s | %s' % (n, c, t[:230]))
# files of sampled read rows, distinct
print('distinct files among the 60:', len(set(S[k['n']]['file'] for k in K['read'])), '; among the 30:', len(set(S[k['n']]['file'] for k in K['unread'])))
