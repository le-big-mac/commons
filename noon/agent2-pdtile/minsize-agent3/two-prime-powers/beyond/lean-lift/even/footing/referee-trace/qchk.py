"""qchk.py: every quotation between « and » of the refereed text, searched in the 58 texts (line breaks taken out; the escapes \\* of the look-up undone).  Prints for each: which texts hold it."""
import re, io
from rlib import *
P = paths(); T = {r: norm(raw(p)) for r, p in P.items()}
src = io.open('/home/agent3/lean/lift-check/even/footing/trace/result.as-returned.md', encoding='utf-8').read()
Q = re.findall(r'«(.*?)»', src, flags=re.S)
print(len(Q), 'quotations;', len(set(Q)), 'different')
seen = {}; miss = 0
for i, q in enumerate(Q):
    qq = norm(q.replace('\\*', '*')).strip()
    if qq in seen: continue
    holders = [r for r in T if qq in T[r]]
    seen[qq] = holders
    cnts = {r: T[r].count(qq) for r in holders}
    if not holders: miss += 1
    print('%3d | %s | %s' % (i, ' '.join('%s:%d' % kv for kv in cnts.items()) or 'NOT FOUND', qq[:110] + (' … ' + qq[-50:] if len(qq) > 170 else qq[110:170])))
print('not found:', miss)
