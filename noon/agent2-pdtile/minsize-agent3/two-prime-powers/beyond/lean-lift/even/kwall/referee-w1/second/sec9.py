"""Second look: parse section 9 of the text as it now stands; check that each "Old" is in the text as returned and
each "New" is in the text as it stands (before section 9); then apply all Old -> New to the returned text and
diff the result against the text as it stands (before section 9): what is left is a change that section 9 does not list."""
import re, difflib, sys
OLD = open('/home/agent3/lean/lift-check/even/kwall/w1/result.as-returned.md').read()
CUR = open('/home/agent3/lean/lift-check/even/kwall/w1/result.as-at-second-look.md').read()
i9 = CUR.index('\n## 9. Changes after the referee')
BODY, S9 = CUR[:i9 + 1], CUR[i9 + 1:]
lines = S9.split('\n')
entries = []       # (label, place, old, new)
k = 0
def grab_quote(k):
    """from line k on: skip blank lines, then take the lines starting with '>'; return (text, next k)"""
    while k < len(lines) and lines[k].strip() == '': k += 1
    q = []
    if k < len(lines) and lines[k].strip() == '~~~':
        k += 1
        while k < len(lines) and lines[k].strip() != '~~~':
            q.append(lines[k]); k += 1
        return '\n'.join(q), k + 1
    while k < len(lines) and lines[k].startswith('>'):
        s = lines[k][1:]
        if s.startswith(' '): s = s[1:]
        q.append(s); k += 1
    return '\n'.join(q), k
cur = None
while k < len(lines):
    L = lines[k]
    m = re.match(r'^(\d+\.\d+|[A-Z]\.\d+|\S+)\s+\*Place:\*(.*)$', L)
    if m:
        label = m.group(1); rest = m.group(2)
        cur = dict(label=label, place=rest[:90], old=None, new=None, raw=L)
        entries.append(cur)
        if rest.rstrip().endswith('*Old:*'):
            cur['old'], k = grab_quote(k + 1); continue
        if rest.rstrip().endswith('*New:*') or rest.rstrip().endswith('*Added:*'):
            cur['new'], k = grab_quote(k + 1); continue
    elif cur is not None and L.strip().startswith('*New:*') or (cur is not None and L.strip().startswith('*Added:*')):
        cur['new'], k = grab_quote(k + 1); continue
    elif cur is not None and L.strip().startswith('*Old:*'):
        cur['old'], k = grab_quote(k + 1); continue
    k += 1
norm = lambda s: re.sub(r'\s+', ' ', s).strip()
print('entries found:', len(entries))
work = OLD
for e in entries:
    o, n = e['old'], e['new']
    so = 'none' if o is None else ('exact' if o in OLD else ('after whitespace normalisation' if norm(o) in norm(OLD) else 'NOT FOUND'))
    sn = 'none' if n is None else ('exact' if n in BODY else ('after whitespace normalisation' if norm(n) in norm(BODY) else 'NOT FOUND'))
    cnt_o = OLD.count(o) if o else 0
    applied = ''
    if o and n and o in work:
        if work.count(o) == 1:
            work = work.replace(o, n); applied = 'applied'
        else:
            applied = 'old occurs %d times in the working text, first replaced' % work.count(o); work = work.replace(o, n, 1)
    elif o and n:
        applied = 'NOT APPLIED (old not in working text)'
    print('%-6s old in returned: %-10s (%d x)  new in current: %-10s  %s   | %s' % (e['label'], so, cnt_o, sn, applied, e['place'].strip()[:70]))
    if so == 'NOT FOUND': print('     OLD>', o[:300].replace('\n', ' // '))
    if sn == 'NOT FOUND': print('     NEW>', n[:300].replace('\n', ' // '))
# residual
a = work.split('\n'); b = BODY.split('\n')
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
nres = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal': continue
    nres += 1
    print('RESIDUAL %s: returned+section9 lines %d-%d, current lines %d-%d' % (tag, i1 + 1, i2, j1 + 1, j2))
    for x, y in zip(a[i1:i2], b[j1:j2]):
        wa = re.findall(r'\S+|\s+', x); wb = re.findall(r'\S+|\s+', y)
        s2 = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
        for t, p1, p2, q1, q2 in s2.get_opcodes():
            if t != 'equal':
                print('    %s: [%s] -> [%s]' % (t, ''.join(wa[p1:p2])[:700], ''.join(wb[q1:q2])[:1500]))
    if (i2 - i1) != (j2 - j1):
        for y in b[j1 + (i2 - i1):j2]: print('    added line: ' + y[:1500])
        for x in a[i1 + (j2 - j1):i2]: print('    removed line: ' + x[:700])
print('residual places:', nres)
