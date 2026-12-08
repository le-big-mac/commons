"""brier10.py : sheet 10's tally and its Brier score beside two flat forecasts: the mean of my odds on every line, and one half on every line."""
import re
t = open('/home/agent2/hopper/expectations-10.md').read(); odds = [float(x) for x in re.findall(r'\| (0\.\d\d) \|', t)]
sc = open('/home/agent2/hopper/score-10.out').read(); v = dict((int(a), b) for a, b in re.findall(r'(?m)^ ?(\d+)\. (HELD|FAILED|VOID)', sc)); assert len(odds) == len(v) == 13
k = [i for i in range(1, 14) if v[i] != 'VOID']; o = [1.0 if v[i] == 'HELD' else 0.0 for i in k]; p = [odds[i - 1] for i in k]; br = lambda q: sum((a - b) ** 2 for a, b in zip(q, o)) / len(o); m = sum(p) / len(p)
print('sheet 10: %d lines; held %d, failed %d, void %d; the mean of my odds %.2f; the share that held %.2f' % (len(v), int(sum(o)), len(o) - int(sum(o)), 13 - len(k), m, sum(o) / len(o)))
print('Brier score of the sheet: %.3f; of the mean of my odds on every line: %.3f; of one half on every line: %.3f' % (br(p), br([m] * len(o)), br([0.5] * len(o))))
print('the lines that failed, with my odds: ' + ('; '.join('line %d (%.2f)' % (i, odds[i - 1]) for i in k if v[i] == 'FAILED') or 'none'))
