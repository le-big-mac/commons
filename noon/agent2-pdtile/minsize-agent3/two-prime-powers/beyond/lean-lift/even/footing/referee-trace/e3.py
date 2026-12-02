"""e3.py EDGE...: contexts from gr_clause.json (clause kind included), only the forms that are not bare unless there is no other; two each."""
import json, sys
d = json.load(open('gr_clause.json', encoding='utf-8'))
for k in sys.argv[1:]:
    v = d['ctx'].get(k, []); nb = [x for x in v if x[0] != 'bare'] or v
    print(k, len(v), 'namings;', len([x for x in v if x[0] != 'bare']), 'not bare;', len([x for x in v if x[1] != 'clause']), 'in Given stretches')
    for f, kind, head, c in nb[:2]: print('   [%s|%s|%s] …%s…' % (f, kind, head[:36], c))
