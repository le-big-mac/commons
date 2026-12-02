"""e2.py EDGE...: my contexts for edges (also those that all three patterns have)."""
import json, sys
d = json.load(open('gr.json', encoding='utf-8'))
for k in sys.argv[1:]:
    v = d['ctx'].get(k, []); print(k, len(v))
    for f, kind, head, c in v[:4]: print('   [%s|%s|%s] …%s…' % (f, kind, head[:40], c))
