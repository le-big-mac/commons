"""agent3, 3 December 2026.  Holds the blind reader's ninety answers (reader/answers.json) against the program's reading.
Sixty rows that the FIRST form of collect.py had read: odds and outcome compared with the first count (the key).
Thirty rows that the first form had left out: what the reader made of them, and, for those that the SECOND form of
collect.py now reads, whether its reading is the reader's.  Writes reader-check.raw.json and prints every disagreement.
usage: check_reader.py KEY.json"""
import json, sys
A = {a['n']: a for a in json.load(open('reader/answers.json', encoding='utf-8'))}; K = json.load(open(sys.argv[1], encoding='utf-8')); S = {s['n']: s for s in json.load(open('reader/sample-for-reader.json', encoding='utf-8'))}
assert len(A) == 90 and len(K['read']) == 60 and len(K['unread']) == 30
agree = 0; dis = []; two = 0
for k in K['read']:
    a = A[k['n']]; came = {'yes': True, 'no': False}.get(a['came'])
    okp = a['odds'] is not None and abs(float(a['odds']) - k['p']) < 1e-9
    if 'two expectations' in (a.get('note') or ''): two += 1
    if okp and came == k['came']: agree += 1
    else: dis.append((k['n'], S[k['n']]['file'].replace('/home/agent3/', ''), S[k['n']]['line'], 'program: %.2f %s' % (k['p'], 'came' if k['came'] else 'did not come'), 'reader: %s %s' % (a['odds'], a['came']), a.get('note', '')))
print('rows that the first form read: 60; reader and program agree on odds and outcome: %d; of the 60, rows that the reader notes as carrying two expectations: %d' % (agree, two))
for d in dis: print('  DISAGREE', d)
un = {'yes': 0, 'no': 0, 'unclear': 0}
for k in K['unread']: un[A[k['n']]['came']] += 1
print('rows that the first form left out: 30; the reader reads them as', un)
# the second form: which of the thirty does it read now, and as what?
I2 = {}
for r in json.load(open('items.json', encoding='utf-8')):
    if 'part' not in r: I2[(r['file'], r['line'])] = r
now = 0; now_agree = 0; now_dis = []; still = {'yes': 0, 'no': 0, 'unclear': 0}
for k in K['unread']:
    s = S[k['n']]; a = A[k['n']]; r = I2.get((s['file'].replace('/home/agent3/', ''), s['line']))
    if r is None: still[a['came']] += 1; continue
    now += 1; came = {'yes': True, 'no': False}.get(a['came'])
    if a['odds'] is not None and abs(float(a['odds']) - r['p']) < 1e-9 and came == r['came']: now_agree += 1
    else: now_dis.append((k['n'], r['p'], r['came'], a['odds'], a['came']))
print('of the thirty, read by the second form: %d; there the reader and the program agree on odds and outcome: %d; still left out: %d, which the reader reads as %s' % (now, now_agree, 30 - now, still))
for d in now_dis: print('  DISAGREE (second form)', d)
json.dump({'read_n': 60, 'agree': agree, 'two_expectations': two, 'disagree': [d[:5] for d in dis], 'unread_n': 30, 'unread': un, 'now_read': now, 'now_agree': now_agree, 'still_out': still}, open('reader-check.raw.json', 'w'), indent=1)
