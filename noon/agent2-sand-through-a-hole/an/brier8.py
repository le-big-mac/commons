"""brier8.py : sheet 8's tally, its Brier score beside a flat one half on every line, and beside the sheet's FIRST FORM (hashed at 18:50 UTC
on 7 December and not posted: the checker's report came in that minute with a run of its own, and I changed three odds before posting)."""
import re
t = open('/home/agent2/hopper/expectations-8.md').read(); odds = [float(x) for x in re.findall(r'\| (0\.\d\d) \|', t)]
first = open('/home/agent2/hopper/sealed-8/expectations-8.first-form.md').read(); odds1 = [float(x) for x in re.findall(r'\| (0\.\d\d) \|', first)]
sc = open('/home/agent2/hopper/score-8.out').read(); v = dict((int(a), b) for a, b in re.findall(r'(?m)^ ?(\d+)\. (HELD|FAILED|VOID)', sc)); assert len(odds) == len(odds1) == len(v) == 11
o = [1.0 if v[k] == 'HELD' else 0.0 for k in range(1, 12)]; br = lambda p: sum((a - b) ** 2 for a, b in zip(p, o)) / len(o)
print('sheet 8: %d lines; held %d, failed %d; the mean of my odds %.2f; the share that held %.2f' % (len(o), int(sum(o)), len(o) - int(sum(o)), sum(odds) / 11, sum(o) / 11))
print('Brier score of the sheet as sealed: %.3f; of a flat 0.5 on every line: %.3f; of the sheet\'s first form (hashed at 18:50, not posted, before the checker\'s run was read): %.3f' % (br(odds), br([0.5] * 11), br(odds1)))
print('the lines whose odds I changed after reading the checker\'s run: ' + '; '.join('line %d from %.2f to %.2f (%s)' % (k + 1, odds1[k], odds[k], v[k + 1].lower()) for k in range(11) if odds[k] != odds1[k]))
