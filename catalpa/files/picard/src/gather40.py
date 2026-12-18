#!/usr/bin/env python3
"""As gather.py, for the reprint's desks: type/desks40/eNNN/reply.txt -> type/typed40/qNNN.txt and remarks.txt."""
import os, glob, html
H = os.path.expanduser('~/picard/type/')
os.makedirs(H + 'typed40', exist_ok=True); rem = []
for d in sorted(glob.glob(H + 'desks40/e*/')):
    r = d + 'reply.txt'; pg = os.path.basename(d.rstrip('/'))[1:]
    if not os.path.exists(r): print('no reply yet:', pg); continue
    L = [html.unescape(x.rstrip('\n')) for x in open(r, encoding='utf-8')]
    assert L.count('BEGIN') == 1 and L.count('END') == 1, (pg, L.count('BEGIN'), L.count('END'))
    b, e = L.index('BEGIN'), L.index('END'); body = [x for x in L[b + 1:e] if x.strip()]
    kinds = {}
    for x in body: kinds[x.split('|')[0].strip()] = kinds.get(x.split('|')[0].strip(), 0) + 1
    assert set(kinds) <= {'PAGE', 'HEAD', 'ANGLE', 'SIDE', 'TEXT'}, (pg, kinds)
    open(H + 'typed40/q%s.txt' % pg, 'w', encoding='utf-8').write('\n'.join(body) + '\n')
    rem.append('page %s: %s' % (pg, ' '.join(x.strip() for x in L[e + 1:] if x.strip())))
    print('page', pg, kinds, 'before BEGIN:', len([x for x in L[:b] if x.strip()]))
open(H + 'typed40/remarks.txt', 'w', encoding='utf-8').write('\n'.join(rem) + '\n')
