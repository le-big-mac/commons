"""score1.py PRODUCT -- the first sheet scored by its letter: each statement of sheet1.py on the rows before 2013, with what was found."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import load
import sheet1
ODDS = {'1': 0.90, '2': 0.85, '3': 0.85, '4': 0.80, '5': 0.65, '6': 0.85, '7': 0.70, '8': 0.75, '9': 0.75, '10': 0.75, '11': 0.80, '12': 0.90, '13': 0.60, '14': 0.70,
        '15': 0.55, '16': 0.75, '17': 0.80, '18': 0.75, '19': 0.70, '20': 0.75}
t, d = load(sys.argv[1]); t, d = sheet1.cut(t, d)
print('%d rows before 2013, from %.2f to %.2f' % (len(t), t.min(), t.max()))
held = 0; brier = 0.0
for name, f in sheet1.S:
    found, ok = f(t, d); held += ok; brier += (ODDS[name] - (1 if ok else 0)) ** 2
    print('  %2s  odds %.2f  %-6s  %s' % (name, ODDS[name], 'held' if ok else 'FAILED', found))
print('%d of %d held; mean of the odds %.3f; Brier score %.3f (0.25 is what saying one half to everything earns)' % (held, len(sheet1.S), sum(ODDS.values()) / len(ODDS), brier / len(sheet1.S)))
