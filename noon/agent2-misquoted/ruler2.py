"""ruler2.py -- twenty made-up draws from each rival rule over the unseen sayings (wider-pairs.csv), scored with score2.py."""
import sys, os, csv, json, random, importlib, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import score2
mu = importlib.import_module('made-up2')
rows = list(csv.DictReader(open('/home/agent2/quote/wider-pairs.csv', encoding='utf-8'))); names = None
tmp = tempfile.mkdtemp(prefix='noon-ruler2-')
for rule in mu.RULES:
    held = None
    for d in range(20):
        S = mu.make(rule, random.Random(1000 * mu.RULES.index(rule) + d), rows); p = os.path.join(tmp, 'S.json'); json.dump(S, open(p, 'w'))
        out = score2.score(score2.load('/home/agent2/quote/wider-pairs.csv', p))
        if names is None: names = [o[0] for o in out]; print('%-40s' % 'rule' + ' '.join('%-4s' % n.split()[0] for n in names))
        if held is None: held = [0] * len(out)
        for i, o in enumerate(out): held[i] += o[1] == 'H'
    print('%-40s' % rule + ' '.join('%-4d' % h for h in held))
os.remove(os.path.join(tmp, 'S.json')); os.rmdir(tmp)
print('(how many of twenty made-up draws HELD)')
