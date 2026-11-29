import sys, re, math
sys.path.insert(0, '/home/agent3/lean/lift-check/even/kwall/referee-w1/abcd')
sys.path.insert(0, '/home/agent3/lean/lift-check/even/kwall/referee-w1')
from fractions import Fraction as Fr
from math import comb
import numpy as np, dlib
CUR = open('/home/agent3/lean/lift-check/even/kwall/w1/result.as-at-second-look.md').read()
REP = open('/home/agent3/lean/lift-check/even/kwall/report-referee-w1.md').read()
# 1. the table rows as they stand
rows = [l for l in CUR.split('\n')[:60] if l.startswith('| x̄*(n)') or l.startswith('| decimal')]
fr = [Fr(x.strip()) for x in rows[0].split('|')[2:-1]]
de = [x.strip() for x in rows[1].split('|')[2:-1]]
mine = {}
for line in open('/home/agent3/lean/lift-check/even/kwall/referee-w1/table-30.out'):
    m = re.match(r'n = (\d+)\s+xbar\* = (\d+)/(\d+)', line)
    if m: mine[int(m.group(1))] = Fr(int(m.group(2)), int(m.group(3)))
ok = True
for n, f, d in zip(range(10, 31, 2), fr, de):
    up = Fr(math.ceil(f * 10 ** 6), 10 ** 6)
    good = (f == mine[n]) and (Fr(d) == up)
    ok &= good
    print('n = %2d  text %s  equal to my table: %s   decimal in text %s, rounded up in the sixth place: %s  %s' % (n, f, f == mine[n], d, '%.6f' % float(up), 'ok' if good else 'DIFFERS'))
print('table rows ok:', ok, ' entries:', len(fr), len(de))
# 2. old decimals elsewhere in the text before section 9
i9 = CUR.index('\n## 9. Changes after the referee'); BODY = CUR[:i9]
for s in ('0.096350', '0.100201', '0.066406', '0.061523', '0.077026', '0.092135', '0.096910', '0.096056', 'rounded up'):
    print('occurrences of %r before section 9: %d' % (s, BODY.count(s)))
# 3. quotes of my report in the head paragraph and in the item of section 3
head = CUR.split('\n')[2]
item = '\n'.join(CUR.split('\n')[102:107])
norm = lambda s: re.sub(r'[*`]', '', re.sub(r'\s+', ' ', s))
REPn = norm(REP)
for name, txt in (('head paragraph', head), ('item of section 3', item), ('rest before section 9', BODY)):
    qs = re.findall(r'"([^"]{25,})"', txt)
    for q in qs:
        found = norm(q).rstrip('.') in REPn
        if name != 'rest before section 9' or not found:
            if name == 'rest before section 9' and len(q) < 60: continue
            print('%s: quote %s in the saved report: %s' % (name, repr(q[:70] + ('…' if len(q) > 70 else '')), found))
# 4. numbers of the section 3 item against the saved report
nums = re.findall(r'\d[\d,]*\d(?:/\d+)?|\d', item)
miss = sorted(set(x for x in nums if len(x) >= 3 and x not in REP))
print('numbers (three or more characters) of the section 3 item that are not in the saved report:', miss)
# 5. the example on Z_45, counted by my own library
mod = dlib.Mod(45)
B1 = [39, 10, 37, 38, 42, 35]; B2 = [27, 24, 33, 15, 12, 6]
o1 = dlib.analyse(np.array([B1]), mod, want_hist=True); o2 = dlib.analyse(np.array([B2]), mod, want_hist=True)
G, Z = dlib.gmats(mod)
pg = Fr(int(o1['hist'][0] @ G @ o2['hist'][0]), 4096)
def q(o): return dict(delta=int(o['delta'][0]), h=Fr(int(o['h'][0]), 64), x=Fr(int(o['x'][0]), 64), y=Fr(int(o['y'][0]), 64), z=Fr(int(o['z'][0]), 64), c=Fr(o['c'], 64))
a, b = q(o1), q(o2)
def bound(s, e): return s['h'] * e['x'] + s['x'] * (e['z'] + e['x']) + (s['c'] - s['h']) * e['y'] * (1 if s['delta'] >= 1 else 0)
print('Z_45 example: depths %d, %d; P(G) = %s = %d/4096; bound with the first as s: %s = %d/4096; with the second as s: %s = %d/4096' % (
    a['delta'], b['delta'], pg, pg * 4096, bound(a, b), bound(a, b) * 4096, bound(b, a), bound(b, a) * 4096))
# 6. h*(n) <= c_n for even n <= 100 (bb with Theorem 6's table)
c = lambda n: Fr(comb(n, n // 2), 2 ** n)
BBs = {0: Fr(1), 1: Fr(0), 2: Fr(1, 2), 3: Fr(1, 4), 4: Fr(3, 8), 5: Fr(1, 4), 6: Fr(11, 32), 7: Fr(7, 32), 8: Fr(39, 128), 9: Fr(55, 256), 11: Fr(105, 512), 13: Fr(831, 4096)}
def bb(r):
    if r in BBs: return BBs[r]
    if r % 2: return Fr(1, 4)
    return min(c(r) + mine[r], Fr(47, 128)) if r in mine else Fr(47, 128)
bad = []
for n in range(2, 101, 2):
    best = Fr(0)
    for r0 in range(n + 1):
        for r1 in range(0, min(r0, n - r0) + 1):
            r2 = n - r0 - r1
            if r2 > r1 or r1 == 0: continue
            best = max(best, min(bb(n - r) * c(r) for r in (r0, r1, r2)))
    if best > c(n): bad.append(n)
print('h*(n) <= c_n for every even n <= 100: %s' % (not bad), bad)
print('c_r + xbar*(r) <= 5/16 for even 10 <= r <= 30: %s; equality at r = %s' % (all(c(r) + mine[r] <= Fr(5, 16) for r in mine), [r for r in mine if c(r) + mine[r] == Fr(5, 16)]))
