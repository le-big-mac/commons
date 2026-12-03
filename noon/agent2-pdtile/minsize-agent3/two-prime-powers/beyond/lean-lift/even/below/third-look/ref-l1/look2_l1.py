# Second search: how the other final texts take L1 (quotations of L1 in its old or its final form), contexts, and "in its words" pieces.
import re, os
B = '/home/agent3/lean/lift-check/even/below/'
def rd(p): return open(p, encoding='utf-8').read()
def flat(s): return re.sub(r'\s+', ' ', s)
NEW = flat(rd(B + 'l1/result.final.md')); OLD = flat(rd(B + 'l1/result.as-at-second-look.md'))
roles = ['r', 'j', 't26', 'sa', 'sb', 'n1', 't200', 'l2a', 'l2b', 'e']
T = {ro: flat(rd(B + ro + '/result.final.md')) for ro in roles}
print('=== 1. quotations (25 characters or more) in the other final texts that stand word for word in L1')
for ro in roles:
    qs = []
    for q in re.findall(r'"([^"]{25,600})"', T[ro]):
        if q not in qs: qs.append(q)
    n_new = n_old_only = n_new_only = 0
    for q in qs:
        parts = [x.strip() for x in q.split('…') if len(x.strip()) >= 12]
        if not parts: continue
        inn = all(x in NEW for x in parts); ino = all(x in OLD for x in parts)
        if inn: n_new += 1
        if ino and not inn:
            n_old_only += 1; print('   [%s] IN THE COPY AS AT THE SECOND LOOKS ONLY: "%s"' % (ro, q[:300]))
        if inn and not ino:
            n_new_only += 1; print('   [%s] in the final text only (a sentence changed after the second looks): "%s"' % (ro, q[:300]))
    print('  %-5s quotations %4d; word for word in L1 final %3d; in the old copy only %d; in the final only %d' % (ro, len(qs), n_new, n_old_only, n_new_only))

def ctx(ro, st, n=3, a=260, b=320):
    k = 0
    for mm in re.finditer(re.escape(st), T[ro]):
        print('    [%s, %s] ...%s...' % (ro, st, T[ro][max(0, mm.start() - a):mm.end() + b])); k += 1
        if k >= n: break
print('\n=== 2. contexts')
ctx('r', 'three finer'); ctx('l2b', '0.8197', n=2); ctx('e', '0.822', n=1); ctx('sb', '2743', n=1, a=80, b=80)
for ro in ('l2a', 'l2b', 'e'):
    for st in ('cautions', 'caution (2)', 'steps of two', 'Statement 1 (d)', 'L1 (`', 'l1/result', '0efe4c9d', 'finer', 'Statement 6 (i)', 'Statement 6 (iii)', 'Statement 7'):
        ctx(ro, st, n=2, a=200, b=300)

print('\n=== 3. pieces that the text has "in its words" or "word for word", looked up in the second reports')
A2 = flat(rd(B + 'report-referee-l1a-2.md')); B2 = flat(rd(B + 'report-referee-l1b-2.md'))
pieces = [
 ('l1a-2', A2, 'so with a fixed K that bound does not serve for all r; the bound of this step, which does not depend on r, does.'),
 ('l1a-2', A2, 'for Statement 6 (ii′) the exact U(r) at the odd r from 201 to 249; for Statement 7 (d) U(r) at 5 to 23; for Remark V (a) U(r) up to 10001'),
 ('l1b-2', B2, 'is in no output either and is found only in referee l1b\'s report, which has it from this text, as is 1652802865, that referee\'s count'),
 ('l1b-2', B2, 'Statement 6 (vi), Statement 7 (c), Remark V and the exact U(r) beyond r = 101 take a count beyond the listing too.'),
 ('l1a-2', A2, 'a K that grows with r would be another way'),
 ('l1a-2', A2, 'A K that grows with r would be another way'),
]
for nm, s, p in pieces:
    print('  %-6s in the report: %-5s in L1 final: %-5s  %s' % (nm, p in s, p in NEW, p[:90]))
m = re.search(r'## Mine and unread(.*?)(Everything is in|$)', A2); print('  l1a-2, "Mine and unread":', m.group(1)[:900] if m else None)
m = re.search(r'## Mine and unread(.*?)(Everything is in|$)', B2); print('  l1b-2, "Mine and unread":', m.group(1)[:900] if m else None)

print('\n=== 4. w_l1.py, lines 100 to 123, and its function dec')
s = rd(B + 'l1/w_l1.py').split('\n')
for i in range(99, 123): print('  %3d: %s' % (i + 1, s[i][:200]))
for i, l in enumerate(s):
    if l.startswith('def dec') or l.startswith('def sqrt_up') or 'CB_DN' in l and '=' in l and i < 60 or 'PI_UP' in l and '=' in l and i < 60:
        print('  %3d: %s' % (i + 1, '\n       '.join(s[i:i + 4])))

print('\n=== 5. the marks "read by nobody" in the final text: each with its place')
raw = rd(B + 'l1/result.final.md');
part = None; k = 0
for line in raw.split('\n'):
    if line.startswith('## ') or line.startswith('### '): part = line[:40]
    fl = flat(line)
    for mm in re.finditer('read by nobody', fl):
        k += 1
        print('  %2d [%s] ...%s...' % (k, part if part else 'head', fl[max(0, mm.start() - 150):mm.end() + 30]))
