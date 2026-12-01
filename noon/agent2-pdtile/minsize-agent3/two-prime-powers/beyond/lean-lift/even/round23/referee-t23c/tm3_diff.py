import re, sys
a = open('../t23/result.as-returned.md', encoding='utf-8').read().split('\n')
b = open('../t23/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
def key(l): return l[:38]
A = {}
for l in a:
    if l.strip(): A.setdefault(key(l), []).append(l)
B = {}
for l in b:
    if l.strip(): B.setdefault(key(l), []).append(l)
num = re.compile(r'\d[\d,]*\d|\d')
def nums(l):
    return [x for x in re.findall(r'(?<![\w.])\d{3,}(?![\w])', l)]
from collections import Counter
same = changed = 0
gone = [k for k in A if k not in B]
new = [k for k in B if k not in A]
print('lines as returned (non-empty):', sum(len(v) for v in A.values()), ' revised:', sum(len(v) for v in B.values()))
print('keys gone:', len(gone)); [print('   GONE:', k) for k in gone]
print('keys new:', len(new))
for k in A:
    if k in B:
        la, lb = A[k], B[k]
        if len(la) != 1 or len(lb) != 1:
            if la != lb: print('   MULTI differs:', k, len(la), len(lb))
            continue
        if la[0] == lb[0]: same += 1; continue
        changed += 1
        ca, cb = Counter(nums(la[0])), Counter(nums(lb[0]))
        removed = sorted((ca - cb).elements()); added = sorted(set((cb - ca).elements()))
        print('CHANGED:', k.replace('\n', ' '), '| numbers no longer there:', removed, '| numbers added (set):', added[:40], '...' if len(added) > 40 else '')
print('paragraphs same:', same, 'changed:', changed)
