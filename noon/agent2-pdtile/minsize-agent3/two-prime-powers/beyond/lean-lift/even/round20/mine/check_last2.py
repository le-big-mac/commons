"""agent3, 30 November 2026.  As mine/check_last.py, with the reader of mine/pairs2.py (all the forms of this round's reports).
For every Old -> New pair of the reports named: how often the Old stood in the frozen text, whether it still stands in the
later text, and whether the New stands there.  Backslashes before asterisks and bars are dropped when the plain form stood.
usage: check_last2.py LATER FROZEN REPORT [REPORT ...]"""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pairs2 import read_pairs, flat
F = flat(open(sys.argv[1], encoding='utf-8').read()); W = flat(open(sys.argv[2], encoding='utf-8').read())
n = bad = 0
for rep in sys.argv[3:]:
    for name, kind, old, new in read_pairs(rep):
        if W.count(old) == 0:
            o2, n2 = old.replace('\\*', '*').replace('\\|', '|'), new.replace('\\*', '*').replace('\\|', '|')
            if W.count(o2) >= 1: old, new = o2, n2
        if W.count(old) == 0: continue          # a pair for another text
        n += 1; ok = F.count(new) >= 1 and (F.count(old) == 0 or old in new)
        if kind != 'OFFERED' and not ok: bad += 1
        print('%-22s %-5s %-8s | old in frozen: %d | old now: %d | new now: %d %s' % (rep.split('report-referee-')[1][:-3], name, kind, W.count(old), F.count(old), F.count(new), '' if ok else ('   <-- NOT MADE AS GIVEN' if kind != 'OFFERED' else '   (not taken word for word)')))
print('pairs read for this text: %d; required replacements not made as given: %d' % (n, bad))
