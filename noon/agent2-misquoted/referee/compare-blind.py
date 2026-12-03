"""compare-blind.py -- the referee's blind answers (blind-answers.txt) against mine (my-answers.txt), name by name; the two answers of its
own choosing are printed, not compared.  Prints every difference and how many names were compared."""
import re
def load(fn):
    d = {}
    for l in open('/home/agent2/quote/referee/' + fn, encoding='utf-8'):
        m = re.match(r'^([A-Za-z0-9_]+)\s+(.*\S)\s*$', l)
        if m: d[m.group(1)] = m.group(2)
    return d
mine = load('my-answers.txt'); theirs = load('blind-answers.txt'); same = diff = missing = 0
for k, v in mine.items():
    if k not in theirs: missing += 1; print('NOT ANSWERED: %s (mine %s)' % (k, v)); continue
    a, b = v, theirs[k].split()[0]
    try: ok = abs(float(a) - float(b)) < 1e-9
    except ValueError: ok = a == b
    if ok: same += 1
    else: diff += 1; print('DIFFERENT: %s mine %s, the referee\'s %s' % (k, a, theirs[k]))
for k in theirs:
    if k.startswith('own_'): print('OF ITS OWN: %s %s' % (k, theirs[k]))
assert same + diff + missing == len(mine)
print('COMPARED: %d names; %d the same, %d different, %d not answered' % (len(mine), same, diff, missing))
