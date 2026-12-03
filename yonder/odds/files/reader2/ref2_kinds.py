"""reader2: the kinds of sheet (told by the file's name): which names fall where; projects; a seeded sample of wordings by kind."""
import json, random, os, re
from collections import Counter, defaultdict
R = [o for o in json.load(open('rows_out.json', encoding='utf-8'))]
byk = defaultdict(Counter)
for r in R: byk[r['kind']][os.path.basename(r['file'])] += 1
for k, c in sorted(byk.items(), key=lambda t: -sum(t[1].values())):
    print('== %s: rows %d, files (by name) %d' % (k, sum(c.values()), len(c)))
    print('   ', ', '.join('%s %d' % (n[6:-3], v) for n, v in c.most_common(45)))
proj = Counter('/'.join(r['file'].split('/')[:2]) for r in R)
print('rows by project:', proj.most_common(8), 'share of the two largest: %.3f' % (sum(v for k, v in proj.most_common(2)) / len(R)))
fproj = Counter('/'.join(f.split('/')[:2]) for f in set(r['file'] for r in R)); print('files by project:', fproj.most_common(6))
rnd = random.Random(11)
for k in ('search', 'referee', 'reader', 'second look', 'author', 'other', 'planner'):
    v = [r for r in R if r['kind'] == k and len(re.sub(r'[^a-zA-Z]', '', r['text'] or '')) >= 25]
    print('== sample of wordings, kind %s (%d rows with wording)' % (k, len(v)))
    for r in rnd.sample(v, min(14, len(v))): print('   [%.2f %s] %s' % (r['p'], 'Y' if r['came'] else 'n', (r['text'] or '')[:170]))
