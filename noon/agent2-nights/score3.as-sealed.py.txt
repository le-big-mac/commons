"""score3.py TABLE.csv -- score the third sealed sheet (expectations-3.md) by the letter, from the measures of the kept-back nights (kind held)."""
import csv, sys
import numpy as np
ODDS = {1: .82, 2: .90, 3: .85, 4: .90, 5: .88}
R = [r for r in csv.DictReader(open(sys.argv[1], encoding='utf-8')) if r['kind'] == 'held']
late = np.array([float(r['blue']) for r in R if r['period'] in 'IJ']); early = np.array([float(r['blue']) for r in R if r['period'] in 'GH'])
s1 = float(np.mean(late > 0.25)); s4 = float(np.mean(early > 0.25)); out = {}
out[1] = (0.20 <= s1 <= 0.33, 'kept-back nights of 1875-1929: %d; more than a quarter blue: %d (%.3f)' % (len(late), int(np.sum(late > 0.25)), s1))
out[2] = (np.median(late) < 0.10, 'their median BLUE: %.3f' % np.median(late))
out[3] = (np.mean(late < 0.05) >= 0.5, 'share of them with BLUE below 0.05: %.3f' % np.mean(late < 0.05))
out[4] = (s4 < 0.20, 'kept-back nights of 1825-1874: %d; more than a quarter blue: %d (%.3f)' % (len(early), int(np.sum(early > 0.25)), s4))
out[5] = (s1 > s4, '%.3f against %.3f' % (s1, s4))
for i in sorted(out): print('%d. %-6s (odds %.2f) %s' % (i, 'HELD' if out[i][0] else 'FAILED', ODDS[i], out[i][1]))
held = [i for i in out if out[i][0]]
print('%d of %d statements held (the odds add up to %.1f; Brier score %.3f); failed: %s' % (len(held), len(out), sum(ODDS.values()), sum((ODDS[i] - (i in held)) ** 2 for i in out) / len(out), [i for i in out if not out[i][0]] or 'none'))
