"""dctx.py: for each edge on which two of the three patterns differ: the flags, the forms and the first contexts in my stretches."""
import json, sys
d = json.load(open('gr.json', encoding='utf-8')); mx = int(sys.argv[1]) if len(sys.argv) > 1 else 1
sel = sys.argv[2].split(',') if len(sys.argv) > 2 else None
for a, b, m1, m2, au, c2 in d['diff']:
    k = a + '>' + b
    if sel and k not in sel: continue
    v = d['ctx'].get(k, [])
    forms = {}
    for f, kind, head, c in v: forms[f + '/' + kind] = forms.get(f + '/' + kind, 0) + 1
    print('%s  mine=%d strict=%d author=%d given2=%d  %s' % (k, m1, m2, au, c2, forms))
    for f, kind, head, c in v[:mx]: print('     [%s|%s|%s] …%s…' % (f, kind, head[:40], c))
