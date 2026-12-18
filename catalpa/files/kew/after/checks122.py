#!/usr/bin/env python3
"""checks122.py (after the checker's report 122; not sealed): the stakes that report names, made again by my own program (kew.modern, the
sealed function): one row's day changed at a time, and the rows whose journal heading carries no word.
Writes after/out/checks122.out."""
import os, sys
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.expanduser('~/kew/src')); import kew
stars = kew.stars; out = []; P = out.append
T1, EQ = kew.load(); J = kew.places(kew.join(T1, EQ)); base = kew.modern(J)
for r in J: r['back'] = int(round(stars.jd_of(*r['ty']) - stars.jd_of(r['y'], r['m'], r['d'])))
def trial(nm, fn):
    Q = [dict(r) for r in J]; n = 0
    for r in Q:
        s = fn(r)
        if s: r['jd'] += s; n += 1 if r['w'] > 0 else 0
    v = kew.modern(Q); P('%-96s %2d weighted rows moved; constant %.4f (%+.4f); sum of squares %.2f (his setting %.2f)' % (nm + ':', n, v['K'], v['K'] - base['K'], v['ss'], base['ss']))
tday = lambda r, y, m, d: r['star'] == 'G' and r['ty'] == (y, m, d)
trial('"1727, Monday morning, February 19": if the weekday is right, the row a day later than he has it', lambda r: 1.0 if tday(r, 1727, 2, 19) else 0.0)
trial('"1726, Friday, October 11": if the weekday is right and the date is the 14th, the row three days later', lambda r: 3.0 if tday(r, 1726, 10, 11) else 0.0)
trial('the same row on the 7th, the Friday before', lambda r: -4.0 if tday(r, 1726, 10, 11) else 0.0)
# the rows without a word in the journal's heading (after/out/journal.out; the first of May 1726 is told in the text and counted with the words)
NOWORD_BACK = [(1725, 12, 11), (1725, 12, 12), (1725, 12, 17), (1725, 12, 21), (1726, 1, 3), (1726, 3, 6), (1726, 3, 22), (1726, 4, 7), (1726, 12, 26), (1727, 12, 29)]
NOWORD_LEFT = [('G', (1726, 4, 23)), ('G', (1727, 6, 6)), ('G', (1727, 6, 7)), ('C35', (1726, 11, 26))]
assert all(any(r['star'] == 'G' and r['ty'] == d and r['back'] for r in J) for d in NOWORD_BACK) and all(any(r['star'] == s and r['ty'] == d and not r['back'] and r['hour'] < 12 for r in J) for s, d in NOWORD_LEFT)
trial('the 10 rows he set back whose heading has no word, put on the table\'s day again', lambda r: 1.0 if (r['star'] == 'G' and r['ty'] in NOWORD_BACK) else 0.0)
trial('the 4 morning rows he left whose heading has no word, set a day earlier', lambda r: -1.0 if (r['star'], r['ty']) in NOWORD_LEFT else 0.0)
P('hours of the three nights of June 1726 (civil, at Kew): ' + '; '.join('table %d June: %.2f h' % (r['ty'][2], r['hour']) for r in J if r['star'] == 'G' and r['ty'][:2] == (1726, 6) and r['ty'][2] in (6, 7, 8)))
open(kew.HH + 'after/out/checks122.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
