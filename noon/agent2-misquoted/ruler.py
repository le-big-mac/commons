"""ruler.py -- twenty made-up draws from each rival rule, scored with score1.py: how often each line HOLDS under each rule."""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import score1, importlib
mu = importlib.import_module('made-up')
names = None
for rule in mu.RULES:
    held = None
    for d in range(20):
        S, P = mu.make(rule, random.Random(1000 * mu.RULES.index(rule) + d))
        rows, out = score1.score(S, P)
        if names is None: names = [o[0] for o in out]
        if held is None: held = [0] * len(out)
        for i, o in enumerate(out): held[i] += o[1] == 'H'
    if rule == mu.RULES[0]: print('%-32s' % 'rule' + ' '.join('%-4s' % n.split()[0] for n in names))
    print('%-32s' % rule + ' '.join('%-4d' % h for h in held))
print('(how many of twenty made-up draws HELD)')
