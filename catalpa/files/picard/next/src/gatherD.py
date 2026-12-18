#!/usr/bin/env python3
"""File the typists' typed tables (type/desks/tNNNx/reply.txt -> type/typed/tNNNx.txt, what stands between BEGIN
and END) and set the two typings of each page side by side: rows that differ, cell by cell.
usage: gatherD.py"""
import os, glob, html, difflib, re
H = os.path.expanduser('~/picard/next/type/')
os.makedirs(H + 'typed', exist_ok=True); rem = []
def norm(c): return re.sub(r'\s+', ' ', c.strip()).replace('−', '-').replace('–', '-').replace('—', '-')
T = {}
for d in sorted(glob.glob(H + 'desks/t*/')):
    r = d + 'reply.txt'; nm = os.path.basename(d.rstrip('/'))
    if not os.path.exists(r): print('no reply yet:', nm); continue
    L = [html.unescape(x.rstrip('\n')) for x in open(r, encoding='utf-8')]
    if L.count('BEGIN') != 1 or L.count('END') != 1: print('ODD REPLY (BEGIN/END):', nm); continue
    b, e = L.index('BEGIN'), L.index('END'); body = [x for x in L[b + 1:e] if x.strip()]
    open(H + 'typed/%s.txt' % nm, 'w', encoding='utf-8').write('\n'.join(body) + '\n')
    rem.append('%s: %s' % (nm, ' '.join(x.strip() for x in L[e + 1:] if x.strip())))
    T[nm] = [[norm(c) for c in x.split('|')] for x in body]
open(H + 'typed/remarks.txt', 'w', encoding='utf-8').write('\n'.join(rem) + '\n')
out = []
for pg in sorted(set(k[:-1] for k in T)):
    if pg + 'a' not in T or pg + 'b' not in T: out.append('%s: one typing only so far' % pg); continue
    A = [r for r in T[pg + 'a'] if r[0] == 'ROW']; B = [r for r in T[pg + 'b'] if r[0] == 'ROW']
    ka = [' '.join(r[1:3]).lower() for r in A]; kb = [' '.join(r[1:3]).lower() for r in B]
    out.append('%s: rows %d and %d; cells per row %s and %s' % (pg, len(A), len(B), sorted(set(len(r) - 1 for r in A)), sorted(set(len(r) - 1 for r in B))))
    if len(A) == len(B): pairs = list(zip(range(len(A)), range(len(B)))); onlya = onlyb = []
    else:
        sm = difflib.SequenceMatcher(None, ka, kb, autojunk=False); pairs = []; onlya = []; onlyb = []
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == 'equal': pairs += list(zip(range(i1, i2), range(j1, j2)))
            else: onlya += list(range(i1, i2)); onlyb += list(range(j1, j2))
    nd = 0; nc = 0
    for i, j in pairs:
        a, b = A[i], B[j]; n = max(len(a), len(b))
        for k in range(1, n):
            ca = a[k] if k < len(a) else '(none)'; cb = b[k] if k < len(b) else '(none)'; nc += 1
            if ca.replace(' ', '').lower() != cb.replace(' ', '').lower():
                nd += 1; out.append('   row %d cell %d: a "%s"  |  b "%s"   [%s]' % (i + 1, k, ca, cb, ' '.join(a[1:4])[:40]))
    for i in onlya: out.append('   in a only: ' + ' | '.join(A[i][1:]))
    for j in onlyb: out.append('   in b only: ' + ' | '.join(B[j][1:]))
    out.append('   cells compared %d, differing %d' % (nc, nd))
open(H + 'compare.out', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('\n'.join(out))
