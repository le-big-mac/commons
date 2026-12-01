# Referee, second look: (a) the multiset on Z_105 of Remark I22' (|S| = 2178, not heavy); (b) the multiset on Z_15015 of
# Remark U20' (1) (|S| = 60, |N'(A)| = 58, |Exc(A)| = 2); (c) Tool 1's numbers of the structures of one level of
# twenty-two elements (Remark NH': above 3552 only the ten heavy lists and four structures with two elements outside);
# (d) the numbers of the statements 1 to 14 as returned against the text at the second look.
import re, sys
from math import comb
from collections import Counter
from itertools import combinations_with_replacement
import numpy as np
import cnt22 as L

# (a)
B = [81, 81, 51, 90, 90, 18, 18, 75, 75, 84, 84, 57, 24, 24, 27, 27, 33, 33, 22, 16, 86, 92]
res = L.pieces(B, 105)
c5 = sorted((sum(1 for b in B if b % 5 == r) for r in range(5)), reverse=True)
print('(a) Z_105: total', res['total'], 'out0', res['out0'], 'T', res['T'], 'S', res['S'], 'W', res['W'], 'Np', res['Np'], 'NA', res['NA'], 'NA2', res['NA2'],
      'classes modulo 5', c5, 'case', L.case_of(B, 105)[0], 'cover', res['cover'], flush=True)

# (b)
B = [6579, 5889, 5148, 3639, 4164, 1980, 14244, 4899, 8154, 8259, 4374, 4914, 12669, 5577, 2589, 489, 4134, 3429, 10639, 6721, 2444, 9911]
n = 15015
res = L.pieces(B, n)
A = B[:20]
F0 = L.bad_at(A, 1, 10)
bads = {}
for e in L.divisors(n):
    if e > 1 and e % 3:
        bads[e] = L.bad_at(A, e, 10)
N = np.zeros_like(F0)
for b in bads.values():
    N |= b
N &= ~F0
exc = 0
for l, r in zip(*np.nonzero(N)):
    D = [e for e, b in bads.items() if b[l, r]]
    M = [e for e in D if not any(g != e and e % g == 0 for g in D)]
    if len(M) >= 2:
        exc += 1
print('(b) Z_15015: S', res['S'], 'NA', res['NA'], 'NA2', res['NA2'], 'Exc(A)', exc, 'N\'(A) by this count', int(N.sum()), 'out0', res['out0'], 'cover', res['cover'], flush=True)

# (c)
def parts5(total):
    out = []
    def rec(left, k, mx, cur):
        if k == 0:
            if left == 0:
                out.append(tuple(cur))
            return
        for x in range(min(mx, left - (k - 1)), 0, -1):
            rec(left - x, k - 1, x, cur + [x])
    rec(total, 5, total, [])
    return out

def per_sum(s):
    """dict: common sum -> number of sign patterns of one full group with sizes s"""
    if len(set(x % 2 for x in s)) > 1:
        return {}
    d = {}
    for c in range(-min(s), min(s) + 1):
        if (c - s[0]) % 2:
            continue
        v = 1
        for x in s:
            v *= comb(x, (x + c) // 2)
        d[c] = v
    return d

groups = [(s, per_sum(s)) for t in range(5, 23) for s in parts5(t)]
vals = []
count = 0
def structs(start, left, chosen):
    global count
    if chosen:
        R = left
        count += 1
        # the signings outside F_0: sum of the common sums not 0
        dist = {0: 1}
        ok = True
        for s, d in chosen:
            if not d:
                ok = False
                break
            nd = {}
            for a, va in dist.items():
                for c, vc in d.items():
                    nd[a + c] = nd.get(a + c, 0) + va * vc
            dist = nd
        num = 0
        if ok:
            num = sum(v for a, v in dist.items() if a != 0) * (comb(R, R // 2) if R % 2 == 0 else 0)
        vals.append((num, tuple(s for s, d in chosen), R))
    for i in range(start, len(groups)):
        if sum(groups[i][0]) <= left:
            structs(i, left - sum(groups[i][0]), chosen + [groups[i]])
structs(0, 22, [])
vals.sort(reverse=True)
top = [v for v in vals if v[0] > 3400]
print('(c) structures of one level with at least one full group:', count, '; with a number above 0:', sum(1 for v in vals if v[0] > 0))
for v in top:
    print('     ', v)
above = [v for v in vals if v[0] > 3552]
heavy = [v for v in above if v[2] == 0 and len(v[1]) == 1]
others = sorted((v[0], v[1], v[2]) for v in above if not (v[2] == 0 and len(v[1]) == 1))
print('    above 3552: heavy', len(heavy), '; others', others, '; the next number below:', max(v[0] for v in vals if v[0] <= 3552))
assert len(heavy) == 10 and others == sorted([(4100, ((4, 4, 4, 4, 4),), 2), (3840, ((6, 4, 4, 4, 2),), 2), (3600, ((6, 6, 4, 2, 2),), 2), (3584, ((8, 4, 4, 2, 2),), 2)])

# (d)
old = open('/home/agent3/lean/lift-check/even/round22/r18a/result.as-returned.md', encoding='utf-8').read().split('\n')
new = open('/home/agent3/lean/lift-check/even/round22/r18a/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
def stmts(lines):
    d = {}
    cur = None
    for ln in lines:
        m = re.match(r'\*\*(\d+)\. ', ln)
        if ln.startswith('## 2.') or ln.startswith('### '):
            cur = None
        if m:
            cur = int(m.group(1))
            d[cur] = ''
        if cur is not None:
            d[cur] += ln + '\n'
    return d
so, sn = stmts(old), stmts(new)
print('(d) numbers (two digits or more) of each statement as returned that stand fewer times in the statement at the second look:')
for k in sorted(so):
    a = Counter(re.findall(r'\d{2,}', so[k]))
    b = Counter(re.findall(r'\d{2,}', sn.get(k, '')))
    gone = {x: a[x] - b[x] for x in a if a[x] > b[x]}
    print('     statement', k, ':', gone if gone else 'none')
