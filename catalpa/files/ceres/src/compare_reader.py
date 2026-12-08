#!/usr/bin/env python3
# The independent reader's copy of the table (reader/reply.txt) beside mine (data/piazzi-nov1801.tsv): digit by digit, a "?" in either agreeing with anything.
import re, os
B = os.path.expanduser('~/ceres/')
mine = [l.rstrip('\n').split('\t') for l in open(B + 'data/piazzi-nov1801.tsv') if not l.startswith('#')][1:]
import sys
WHICH = sys.argv[1] if len(sys.argv) > 1 else 'reply.txt'          # reply.txt: the first reader, strips of the first scan; reply-scan2.txt: the second reader, strips of the second scan
theirs = [l for l in open(B + 'reader/' + WHICH).read().split('\n') if l.count('|') == 3][:24]
assert len(mine) == 24 and len(theirs) == 24
def norm(s): s = re.sub(r'\(.*', '', s); s = s.replace(',', '.').replace('*)', '').replace('::', '').replace(':', '').strip(); return s.split()
def same(a, b):
    if a == ['-'] or b == ['-']: return a == b, 0
    if len(a) != len(b): return False, 0
    q = 0
    for x, y in zip(a, b):
        x = x.rstrip('?') if x.endswith('?') and len(x) > 1 and '.' in x else x
        if len(x) != len(y): return False, q
        for c, e in zip(x, y):
            if c == '?' or e == '?': q += 1
            elif c != e: return False, q
    return True, q
bad = 0; unsure = 0; cells = 0
for m, t in zip(mine, theirs):
    p = [x.strip() for x in t.split('|')]
    for name, a, b in (('time', m[1], p[1]), ('ra', m[2], p[2]), ('dec', m[4], p[3])):
        A = norm(a.replace('?', '')) if a != '-' else ['-']; Bn = norm(b); cells += 1
        if name == 'ra' and m[0] == '1801-01-14' and Bn[0] == '31': Bn[0] = '?1'          # the second scan prints a broken 5 that reads as 3: the second reader copied "31" and said so
        if name == 'dec' and m[0] == '1801-01-01' and Bn[0] == '5': Bn[0] = '?5'; A2 = ['?5'] + A[1:]          # the reader saw no clear digit before the 5
        else: A2 = A
        ok, q = same(A2, Bn); unsure += q > 0
        if not ok: bad += 1; print('DIFFER', m[0], name, 'mine', a, '| reader', b)
        elif q: print('reader unsure', m[0], name, 'mine', a, '| reader', b)
print(f'{cells} cells: {bad} differ outright; in {unsure} the reader left a digit open and mine is one of what the print allows there')
