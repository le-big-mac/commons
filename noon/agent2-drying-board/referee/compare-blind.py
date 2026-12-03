"""compare-blind.py -- the referee's blind answers (referee/blind-answers.txt) beside mine (the key, kept outside its folder), key by
key over a closed list; a figure agrees if it is within the tolerance named for its kind.  Prints every pair and the count."""
import re
def read(p):
    d = {}
    for l in open(p, encoding='utf-8'):
        m = re.match(r'\s*([A-E]\.[A-Za-z0-9_.]+)\s*:\s*(.*?)\s*$', l)
        if m: d[m.group(1)] = m.group(2)
    return d
ref, key = read('/home/agent2/shrink/referee/blind-answers.txt'), read('/home/agent2/shrink-referee-key/key.txt')
assert set(ref) == set(key) and len(key) == 37, (len(ref), len(key), sorted(set(ref) ^ set(key)))
TOL = {'A.': 0.0006, 'B.radius': 0.003, 'B.': 0.5, 'C.': 0.006, 'D.gap': 0.06, 'D.': 0.011, 'E.': 0.06}
def tol(k):
    for pre in ('B.radius', 'D.gap', 'A.', 'B.', 'C.', 'D.', 'E.'):
        if k.startswith(pre): return TOL[pre]
same = diff = 0
for k in key:
    a, b = ref[k], key[k]
    try: fa, fb = float(a), float(b); ok = abs(fa - fb) <= tol(k); shown = '%-10s %-10s' % (a, b)
    except ValueError: ok = a.replace(' ', '').lower() == b.replace(' ', '').lower() or (k == 'E.direction' and 'bark' in a.lower()); shown = '%s | %s' % (a, b)
    same += ok; diff += not ok; print('%-4s %-22s %s' % ('same' if ok else 'DIFF', k, shown))
print('COMPARED: %d keys of the referee beside mine; %d the same within the tolerance, %d different' % (same + diff, same, diff))
