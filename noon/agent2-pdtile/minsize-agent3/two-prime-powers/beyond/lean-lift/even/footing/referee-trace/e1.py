"""e1.py ROLES: out-edges (mine, every form, with forms) and in-edges of the texts named."""
import json, sys
d = json.load(open('gr.json', encoding='utf-8')); E = [tuple(e) for e in d['edges_all']]
for r in sys.argv[1].split(','):
    out = sorted(b for a, b in E if a == r)
    print(r, '->', ' '.join('%s[%s]' % (b, ','.join(sorted({f for f, *_ in d['ctx'][r + '>' + b]}))) for b in out))
    print(r, '<-', ' '.join(sorted(a for a, b in E if b == r)))
