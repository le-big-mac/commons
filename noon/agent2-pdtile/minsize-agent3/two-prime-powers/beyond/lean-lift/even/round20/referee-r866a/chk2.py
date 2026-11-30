# chk2.py -- second look: (1) Old stretches stand exactly once; (2) the quotation of my verdict; (3) small exact counts.
import sys
from itertools import product
import exact3 as ex, chk
D = '/home/agent3/lean/lift-check/even/round20/'
txt = open(D + 'r866/result.as-at-second-look.md', encoding='utf-8').read()
olds = open('olds.txt', encoding='utf-8').read().split('\n=====\n')
for o in olds:
    o = o.strip('\n')
    if o:
        print(txt.count(o), '|', o[:110].replace('\n', ' '))
rep = open(D + 'report-referee-r866a.md', encoding='utf-8').read()
q = ['I found no gap in my part and no wrong number. Every clause of Fact 3, L6, L8 and III866 held in every exact count of mine, including all 4272048 multisets of eight elements of Z_27 that contain 0. The value 4544 recomputes by three roads and is attained.',
     'The number 4544 and the row at 34804 were reached this morning also in the report on T20\'s row lemmas (E3, unrefereed), by another count. This text\'s own: the proof by levels (L6, L8, the 13 weak orders).']
for s in q:
    print('quotation: in the revised text %d time(s); in my report %d time(s): %s...' % (txt.count(s), rep.count(s), s[:50]))


def groups(K, n):
    a = chk.analyse(K, n)
    g = {}
    for mk, sm in zip(a['masks'].tolist(), a['sums'].tolist()):
        if mk:
            e = g.setdefault(mk, [0, 0])
            e[0 if sm else 1] += 1
    return g, a


def count(Ks, n):
    gs = [groups(K, n)[0] for K in Ks]
    tot = 0
    for combo in product(*[g.items() for g in gs]):
        m = -1
        allz = 1
        alln = 1
        for mk, c in combo:
            m &= mk
            alln *= c[0] + c[1]
            allz *= c[1]
        if m:
            tot += alln - allz
    return tot


C = [0, 0, 0, 0, 1, 1, 2, 2]
print("Remark L2, 3200 on one exponent: C = (4,2,2) of equal elements, two classes of six equal elements, Z_9:", count([C, [0] * 6, [0] * 6], 9))
print("Remark L2, 4160 on two exponents: C, [0,0,3,3,6,6], six equal elements, Z_9:", count([C, [0, 0, 3, 3, 6, 6], [0] * 6], 9))
print("Remark L3: C with eight equal elements, Z_9 (all levels equal, one class without O):", count([C, [0] * 8], 9),
      "; C with C, Z_9 (both with O, equal levels):", count([C, C], 9), "; C with 3C:", count([C, [3 * x for x in C]], 9))
