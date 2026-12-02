"""whon.py NAME: in which of the 58 texts the whole word NAME stands, how often, and how often in each kind of my stretches."""
import re, json, sys
from rlib import *
P = paths(); G = json.load(open('gx.json', encoding='utf-8')); X = sys.argv[1]
pat = re.compile(r'(?<![A-Za-z0-9_/`.\-])' + re.escape(X) + r'(?![A-Za-z0-9′⁺″‴_\-])')
for r, p in P.items():
    if r == X: continue
    n = len(pat.findall(norm(raw(p))))
    if not n: continue
    k = {}
    for s in G[r]:
        c = len(pat.findall(s['text']))
        if c: k[s['kind']] = k.get(s['kind'], 0) + c
    print('%s: %d anywhere; in stretches: %s' % (r, n, k))
