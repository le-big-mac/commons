#!/usr/bin/env python3
"""File the typists' typings (type/desks/NAME/reply.txt -> type/typed/NAME.txt, what stands between BEGIN and END)
and set the two typings of each page side by side: every line but the prose, cell by cell.
usage: gatherT.py"""
import os, glob, html, difflib, re
H = os.path.expanduser('~/picard/third/type/')
os.makedirs(H + 'typed', exist_ok=True); rem = []
def norm(c): return re.sub(r'\s+', ' ', c.strip()).replace('−', '-').replace('–', '-').replace('—', '-')
def key(r):
    k = re.sub(r'[^a-z]', '', r[1].lower().replace('ſ', 's')) if len(r) > 1 else ''
    return r[0] + ':' + k.replace('f', 's')[:14]
T = {}
for d in sorted(glob.glob(H + 'desks/*/')):
    r = d + 'reply.txt'; nm = os.path.basename(d.rstrip('/'))
    if not os.path.exists(r): print('no reply yet:', nm); continue
    L = [html.unescape(x.rstrip('\n')).strip() for x in open(r, encoding='utf-8')]
    if L.count('BEGIN') != 1 or L.count('END') != 1: print('ODD REPLY (BEGIN/END):', nm); continue
    b, e = L.index('BEGIN'), L.index('END'); body = [x for x in L[b + 1:e] if x.strip()]
    open(H + 'typed/%s.txt' % nm, 'w', encoding='utf-8').write('\n'.join(body) + '\n')
    rem.append('%s: %s' % (nm, ' '.join(x.strip() for x in L[e + 1:] if x.strip())))
    T[nm] = [[norm(c) for c in x.split('|')] for x in body]
open(H + 'typed/remarks.txt', 'w', encoding='utf-8').write('\n'.join(rem) + '\n')
out = []
for pg in sorted(set(k[:-1] for k in T)):
    if pg + 'a' not in T or pg + 'b' not in T: out.append('%s: one typing only so far' % pg); continue
    A = [r for r in T[pg + 'a'] if r[0] not in ('TEXT', 'HEAD', 'HEAD2')]; B = [r for r in T[pg + 'b'] if r[0] not in ('TEXT', 'HEAD', 'HEAD2')]
    ka = [key(r) for r in A]; kb = [key(r) for r in B]
    out.append('%s: lines %d and %d (prose and headings apart)' % (pg, len(A), len(B)))
    sm = difflib.SequenceMatcher(None, ka, kb, autojunk=False); pairs = []; onlya = []; onlyb = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal': pairs += list(zip(range(i1, i2), range(j1, j2)))
        elif tag == 'replace' and i2 - i1 == j2 - j1: pairs += list(zip(range(i1, i2), range(j1, j2)))
        else: onlya += list(range(i1, i2)); onlyb += list(range(j1, j2))
    nd = 0; nc = 0
    for i, j in pairs:
        a, b = A[i], B[j]; n = max(len(a), len(b))
        for k in range(0, n):
            ca = a[k] if k < len(a) else '(none)'; cb = b[k] if k < len(b) else '(none)'; nc += 1
            if k == 1 and a[0] in ('A', 'S', 'ROW'):      # names: letters only, long s and accents aside
                fa = re.sub(r'[^a-z]', '', ca.lower()).replace('f', 's'); fb = re.sub(r'[^a-z]', '', cb.lower()).replace('f', 's')
                if fa == fb: continue
            if ca.replace(' ', '').lower() != cb.replace(' ', '').lower():
                nd += 1; out.append('   line %d cell %d: a "%s"  |  b "%s"   [%s]' % (i + 1, k, ca, cb, ' | '.join(a[:3])[:60]))
    for i in onlya: out.append('   in a only (line %d): ' % (i + 1) + ' | '.join(A[i]))
    for j in onlyb: out.append('   in b only (line %d): ' % (j + 1) + ' | '.join(B[j]))
    out.append('   cells compared %d, differing %d' % (nc, nd))
open(H + 'compare.out', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('\n'.join(out))
