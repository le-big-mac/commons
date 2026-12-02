# cmp0.py -- checks copy of the second look.  Is part (0) of the revised text the same as "The new part (0), whole" in the author's account?
import re, sys
T = open('../../z20/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
A = open('../../report-z20-after-referees.md', encoding='utf-8').read().split('\n')
i0 = next(i for i, l in enumerate(T) if l.startswith('## (0)')); i1 = next(i for i, l in enumerate(T) if l.startswith('## (1)'))
a0 = next(i for i, l in enumerate(A) if l.startswith('## The new part (0), whole'))
t = [l.strip() for l in T[i0 + 1:i1] if l.strip()]
a = [l.strip() for l in A[a0 + 1:] if l.strip()]
print("paragraphs of part (0) in the text:", len(t), "; in the account:", len(a))
same = 0
for k in range(max(len(t), len(a))):
    x = t[k] if k < len(t) else None; y = a[k] if k < len(a) else None
    if x == y: same += 1
    else:
        print("DIFFER at paragraph", k)
        print("  text   :", (x or '')[:300]); print("  account:", (y or '')[:300])
print("equal paragraphs:", same)
