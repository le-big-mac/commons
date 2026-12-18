#!/usr/bin/env python3
"""The typed pages as data: typist a's typing of each page with the decisions laid on (data/c1744/PAGE.txt).
Rule: where the two typings differ and exactly one of them has a question mark in the cell, the other's reading is
taken ("one typist read it"); where both have a question mark the cell keeps a question mark (the program then
reads an unread fraction as the middle of what it can be, and says so); where both give a figure and differ, the
decision must stand in type/decisions.tsv or the program stops. The headings' full stops are not differences.
usage: todata.py"""
import os, re, glob, difflib
H = os.path.expanduser('~/picard/third/')
def norm(c): return re.sub(r'\s+', ' ', c.strip()).replace('−', '-').replace('–', '-').replace('—', '-')
def key(r):
    k = re.sub(r'[^a-z]', '', r[1].lower()) if len(r) > 1 else ''
    return r[0] + ':' + k.replace('f', 's')[:14]
DEC = {}
for l in open(H + 'type/decisions.tsv', encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    p = l.rstrip('\n').split('\t'); DEC[(p[0], p[1], p[2])] = p[3]
os.makedirs(H + 'data/c1744', exist_ok=True); log = []
for fa in sorted(glob.glob(H + 'type/typed/*a.txt')):
    pg = os.path.basename(fa)[:-5]; fb = fa[:-5] + 'b.txt'
    A = [[norm(c) for c in x.rstrip('\n').split('|')] for x in open(fa, encoding='utf-8') if x.strip()]
    B = [[norm(c) for c in x.rstrip('\n').split('|')] for x in open(fb, encoding='utf-8') if x.strip()]
    ia = [i for i, r in enumerate(A) if r[0] not in ('TEXT', 'HEAD', 'HEAD2')]; ib = [i for i, r in enumerate(B) if r[0] not in ('TEXT', 'HEAD', 'HEAD2')]
    ka = [key(A[i]) for i in ia]; kb = [key(B[i]) for i in ib]
    sm = difflib.SequenceMatcher(None, ka, kb, autojunk=False); pairs = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal' or (tag == 'replace' and i2 - i1 == j2 - j1): pairs += list(zip(range(i1, i2), range(j1, j2)))
        elif (pg, '%d-%d' % (i1, i2), '-') in DEC or (pg, '%d-%d' % (i1 + 1, i2), '-') in DEC or any(k[0] == pg and k[2] == '-' for k in DEC): log.append('%s lines %d to %d: as typist a (decisions.tsv)' % (pg, i1 + 1, i2))
        else: raise SystemExit('%s: lines %d-%d of a and %d-%d of b do not pair and no decision stands' % (pg, i1 + 1, i2, j1 + 1, j2))
    for i, j in pairs:
        a, b = A[ia[i]], B[ib[j]]
        for k in range(1, max(len(a), len(b))):
            ca = a[k] if k < len(a) else ''; cb = b[k] if k < len(b) else ''
            if ca.replace(' ', '').lower() == cb.replace(' ', '').lower(): continue
            if a[0] == 'T' and ca.rstrip('.') == cb.rstrip('.'): continue
            if k == 1 and a[0] in ('A', 'S', 'ROW') and re.sub(r'[^a-z]', '', ca.lower()) == re.sub(r'[^a-z]', '', cb.lower()): continue
            if (pg, str(i + 1), str(k)) in DEC: a[k] = DEC[(pg, str(i + 1), str(k))]; log.append('%s line %d cell %d: "%s" (decisions.tsv; a "%s", b "%s")' % (pg, i + 1, k, a[k], ca, cb)); continue
            qa, qb = '?' in ca, '?' in cb
            if qa and not qb: a[k] = cb; log.append('%s line %d cell %d: "%s" (typist b read it; a "%s")' % (pg, i + 1, k, cb, ca))
            elif qb and not qa: log.append('%s line %d cell %d: "%s" (typist a read it; b "%s")' % (pg, i + 1, k, ca, cb))
            elif qa and qb: log.append('%s line %d cell %d: "%s" kept (both unsure; b "%s")' % (pg, i + 1, k, ca, cb))
            else: raise SystemExit('%s line %d cell %d: a "%s", b "%s": both give a figure and no decision stands' % (pg, i + 1, k, ca, cb))
    open(H + 'data/c1744/%s.txt' % pg, 'w', encoding='utf-8').write('\n'.join(' | '.join(r) for r in A) + '\n')
open(H + 'data/todata.out', 'w', encoding='utf-8').write('\n'.join(log) + '\n'); print('\n'.join(log)); print('pages written:', len(glob.glob(H + 'data/c1744/*.txt')))
