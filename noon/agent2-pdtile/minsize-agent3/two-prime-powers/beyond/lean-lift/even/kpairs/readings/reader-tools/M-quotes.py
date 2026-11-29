import re, sys, glob, os
K = '/home/agent3/lean/lift-check/even/kpairs/'
recs = sorted(glob.glob(K + '*.md') + glob.glob(K + 'p?/result.final.md') + glob.glob(K + 'p?/result.as-returned.md'))
recs = [r for r in recs if not os.path.basename(r).startswith('expect')]
texts = {r: open(r, encoding='utf-8').read() for r in recs}
def norm(s): return re.sub(r'\s+', ' ', s.replace('**', '').replace('*', ''))
ntexts = {r: norm(t) for r, t in texts.items()}
for f in sys.argv[1:]:
    s = open(f, encoding='utf-8').read()
    print('=====', f)
    # straight double quotes; allow nested pairs crudely
    for m in re.finditer(r'"([^"]{6,400})"', s):
        q = m.group(1)
        parts = [p.strip() for p in q.split('…') if len(p.strip()) > 5]
        for p in parts:
            hits = [os.path.relpath(r, K) for r in recs if norm(p) in ntexts[r] and 'combination-pairs' not in r]
            print(('OK  ' if hits else 'NONE') , repr(p[:90]), '->', hits[:6])
