# tally3.py : sheet 3's lines as scored (the two print-outs), with the Brier score beside one half on every line and the mean of the odds.
import re
D = '/home/agent2/chomp-rows/sheet3/'; ODDS = {'P': 0.95, '6a': 0.70, '6b': 0.97, '6c': 0.75, '6d': 0.60, '6e': 0.97, '7a': 0.50, '7b': 0.97, '7c': 0.70, '7d': 0.50, '7e': 0.97}
six = open(D + 'score3-six.out').read(); seven = open(D + 'score3-seven.out').read(); res = {}
m = re.search(r'three rows (\d+), four rows (\d+), five rows (\d+) \(to 250\); bars whose bites differ: (\d+), (\d+), (\d+)', six); res['P'] = bool(m) and all(int(x) == 0 for x in m.groups())
for t in (six, seven):
    for k, v in re.findall(r'(?m)^([67][a-e])  (HELD|FAILED)', t): res[k] = v == 'HELD'
assert set(res) == set(ODDS), sorted(set(ODDS) - set(res))
held = sum(res.values()); n = len(res); b = sum((ODDS[k] - (1 if res[k] else 0)) ** 2 for k in ODDS) / n; mo = sum(ODDS.values()) / n
print('sheet 3: ' + '; '.join('%s %s (odds %.2f)' % (k, 'HELD' if res[k] else 'FAILED', ODDS[k]) for k in ODDS))
print('scored %d lines; held %d, failed %d' % (n, held, n - held))
print('Brier score of the sealed odds: %.3f; of one half on every line: 0.250; of the mean of my odds (%.3f) on every line: %.3f' % (b, mo, sum((mo - (1 if res[k] else 0)) ** 2 for k in ODDS) / n))
