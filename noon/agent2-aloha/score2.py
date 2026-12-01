"""score2.py PRODUCT -- the second sheet scored by its letter: each statement of sheet2.py on the rows from 2013 on (statement 15 on
the whole record), with what was found."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import load
import sheet2
ODDS = {'1': 0.65, '2': 0.80, '3': 0.85, '4': 0.65, '5': 0.65, '6': 0.80, '7': 0.70, '8': 0.85, '9': 0.70, '10': 0.70, '11': 0.75, '12': 0.55, '13': 0.93, '14': 0.30,
        '15': 0.60, '16': 0.78, '17': 0.70, '18': 0.75, '19': 0.65}
t_all, d_all = load(sys.argv[1]); t, d = sheet2.cut(t_all, d_all)
print('%d rows from 2013 on, from %.2f to %.2f' % (len(t), t.min(), t.max()))
todo = [(n, f, (t, d)) for n, f in sheet2.S] + [('15', sheet2.s15_all, (t_all, d_all))]
todo.sort(key=lambda x: int(x[0]))
held = 0; brier = 0.0
for name, f, args in todo:
    found, ok = f(*args); held += ok; brier += (ODDS[name] - (1 if ok else 0)) ** 2
    print('  %2s  odds %.2f  %-6s  %s' % (name, ODDS[name], 'held' if ok else 'FAILED', found))
print('%d of %d held; mean of the odds %.3f; Brier score %.3f (0.25 is what saying one half to everything earns)' % (held, len(todo), sum(ODDS.values()) / len(ODDS), brier / len(todo)))
