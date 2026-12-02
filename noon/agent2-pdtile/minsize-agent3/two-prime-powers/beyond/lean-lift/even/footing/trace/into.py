"""into.py X[,X…] n: for every text A whose Given stretches name text X, the words that follow each naming (n chars), by stretch head."""
import json, sys, re
from lib58 import *
P = paths(); G = json.load(open('gv.json', encoding='utf-8')); n = int(sys.argv[2])
for X in sys.argv[1].split(','):
    tok = re.compile(r'(?<![A-Za-z0-9_/`.])' + re.escape(X) + r'(?![A-Za-z0-9′⁺″‴_*])')
    print('=====', X)
    for A, S in G.items():
        if A == X: continue
        rows = []
        for s in S:
            for m in tok.finditer(s['text']):
                pre = s['text'][max(0, m.start() - 12):m.start()]
                rows.append('[%s] %s⟦%s⟧%s' % ('LIST' if s['kind'] == 'list' else s['head'].replace('[above] ', '^')[:34], pre, X, s['text'][m.end():m.end() + n]))
        if rows:
            print('--', A, len(rows))
            for x in rows: print('     ', x)
