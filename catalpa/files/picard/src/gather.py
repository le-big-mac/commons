#!/usr/bin/env python3
"""Take each typist's reply (type/desks/dNN/reply.txt), keep what stands between BEGIN and END, and write it as
type/typed/pNN.txt (NN the scan's leaf); the typist's closing remark goes to type/typed/remarks.txt.
Nothing is changed but the page's marks for & < > (the notice that carried the reply wrote them as entities)."""
import os, glob, html
H = os.path.expanduser('~/picard/type/')
os.makedirs(H + 'typed', exist_ok=True); rem = []
for d in sorted(glob.glob(H + 'desks/d*/')):
    r = d + 'reply.txt'; leaf = os.path.basename(d.rstrip('/'))[1:]
    if not os.path.exists(r): print('no reply yet:', leaf); continue
    L = [html.unescape(x.rstrip('\n')) for x in open(r, encoding='utf-8')]
    assert L.count('BEGIN') == 1 and L.count('END') == 1, (leaf, L.count('BEGIN'), L.count('END'))
    b, e = L.index('BEGIN'), L.index('END'); body = [x for x in L[b + 1:e] if x.strip()]
    kinds = {}
    for x in body: kinds[x.split('|')[0].strip()] = kinds.get(x.split('|')[0].strip(), 0) + 1
    assert set(kinds) <= {'PAGE', 'HEAD', 'ANGLE', 'SIDE', 'TEXT'}, (leaf, kinds)
    open(H + 'typed/p%s.txt' % leaf, 'w', encoding='utf-8').write('\n'.join(body) + '\n')
    rem.append('leaf %s: %s' % (leaf, ' '.join(x.strip() for x in L[e + 1:] if x.strip())))
    print('leaf', leaf, kinds, 'before BEGIN:', len([x for x in L[:b] if x.strip()]), 'lines')
open(H + 'typed/remarks.txt', 'w', encoding='utf-8').write('\n'.join(rem) + '\n')
