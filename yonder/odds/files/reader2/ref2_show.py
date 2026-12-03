"""reader2: print a seeded sample of rows by layout, with what the program read."""
import json, random, sys
R = [o for o in json.load(open('rows_full.json', encoding='utf-8')) if o['set'] == 'read']
rnd = random.Random(7)
from collections import defaultdict
g = defaultdict(list)
for o in R: g[o['head'] or 'LIST FORM'].append(o)
k = int(sys.argv[1]) if len(sys.argv) > 1 else 10
for h, v in sorted(g.items(), key=lambda t: -len(t[1])):
    print('=====', h, len(v))
    for o in rnd.sample(v, min(k, len(v))):
        print('[%s %s p=%.2f came=%s] %s:%d\n    %s' % (o['date'][5:], o['kind'], o['p'], o['came'], o['file'], o['line'], o['full'][:420]))
