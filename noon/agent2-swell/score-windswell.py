"""score-windswell.py : the sheet expectations-windswell.md scored to its letter from the model's first run.
    python -I score-windswell.py windswell.first-run.out > score-windswell.out"""
import re, sys
t = open(sys.argv[1], encoding='utf-8').read(); V = {}
for m in re.finditer(r'^VARIANT U>=\s*(\d+) sector (\d+) law (\w) : line / storm (\S+(?: line)?) ; second reading / storm (\S+) ; with scatter \(median\) (\S+)', t, re.M):
    V[(int(m.group(1)), int(m.group(2)), m.group(3))] = (None if m.group(4).startswith('no') else float(m.group(4)), None if m.group(5) == 'none' else float(m.group(5)))
assert len(V) == 12, len(V)
p = V[(10, 30, 'a')]; TIE = 0.005; held = 0; rows = []
def verdict(name, ok, tie, what):
    global held; mark = 'TIE' if tie else ('HELD' if ok else 'FAILED'); held += (mark == 'HELD'); rows.append(mark); print('%-3s %-6s %s' % (name, mark, what))
verdict('W1', p[0] is not None, False, 'a line is found in the primary run: %s' % ('yes' if p[0] is not None else 'no'))
if p[0] is None:
    for nm in ('W2', 'W3', 'W4'): verdict(nm, False, False, 'scored as failed: no line in the primary run')
else:
    r = p[0]
    verdict('W2', r >= 1.05, abs(r - 1.05) < TIE, 'the ratio is %.3f (1.05 or more asked)' % r)
    verdict('W3', 1.10 <= r <= 1.45, min(abs(r - 1.10), abs(r - 1.45)) < TIE, 'the ratio is %.3f (between 1.10 and 1.45 asked)' % r)
    if p[1] is None: verdict('W4', False, False, 'the primary run has no second reading')
    else: verdict('W4', abs(p[1] - 1) < abs(r - 1), abs(abs(p[1] - 1) - abs(r - 1)) < TIE, 'the second reading\'s ratio is %.3f against the line\'s %.3f (the second nearer 1 asked)' % (p[1], r))
n = sum(1 for v in V.values() if v[0] is not None and v[0] > 1); verdict('W5', n >= 9, False, '%d of the %d variants have a ratio above 1 (at least nine asked); variants with no line: %d' % (n, len(V), sum(1 for v in V.values() if v[0] is None)))
print('TALLY: %s' % ', '.join('%d %s' % (rows.count(k), k) for k in ('HELD', 'FAILED', 'TIE') if rows.count(k)))
