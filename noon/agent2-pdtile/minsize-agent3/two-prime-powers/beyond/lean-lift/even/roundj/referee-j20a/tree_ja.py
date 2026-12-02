# Referee j20a, second look: the 3-tree of the box's multiset and of the brief's multiset of round20 (for Remark J3).
import re
EV = '/home/agent3/lean/lift-check/even/'
def norm(s): return re.sub(r'\s+', ' ', s)
box = norm(open(EV + 'roundj/brief-j-COMMON.md', encoding='utf-8').read())
m = re.search(r'\[(7, 7, 697[0-9, ]*)\] on Z_2835', box); B1 = [int(x) for x in m.group(1).split(',')]
r16a = norm(open(EV + 'round20/r16a/result.final.md', encoding='utf-8').read())
ms = set(re.findall(r'\[(36, 36, 59[0-9, ]*)\]', r16a)); assert len(ms) == 1
B2 = [int(x) for x in ms.pop().split(',')]
def split(B, n, p=3):
    # the split level of B in its own p-tree and its classes there
    j = 1
    while n % (p ** j) == 0:
        cl = {}
        for b in B: cl.setdefault(b % (p ** j), []).append(b)
        if len(cl) > 1: return j, sorted(cl.values(), key=lambda c: -len(c))
        j += 1
    return None, [B]
for name, B in (('the box', B1), ('the brief of round20', B2)):
    n = 2835; assert len(B) == 20
    j0, cls = split(B, n); C = cls[0]
    j1, cc = split(C, n)
    six = [c for c in cc if len(c) == 6]
    lv = [split(c, n) for c in six]
    levels = sorted({j0, j1} | {l[0] for l in lv})
    print('%s: first split %s at level %d; the class of sixteen parts as %s at level %d; the two classes of six part at levels %s as %s; levels of 3 with a split: %s; classes mod 5: %s; mod 7: %s' % (
        name, tuple(len(c) for c in cls), j0, tuple(len(c) for c in cc), j1, [l[0] for l in lv], [tuple(len(x) for x in l[1]) for l in lv], levels,
        sorted([sum(1 for b in B if b % 5 == r) for r in range(5)], reverse=True), sorted([sum(1 for b in B if b % 7 == r) for r in range(7)], reverse=True)))
    assert (j0, j1) == (1, 2) and sorted(l[0] for l in lv) == [3, 4] and levels == [1, 2, 3, 4]
print('ASSERTED for both: split levels 1 (twenty), 2 (sixteen), 3 and 4 (the two classes of six)')
