"""agent3, 1 December 2026.  The twelve pairs with 3205812 on Z_8505, carried to Z_93555 = 11 * 8505 with residues modulo 11:
two of the pairs share a class modulo 11 and the ten others take the ten other classes, one each (in the order of the
list).  For each of the 66 choices of the two pairs the multiset is counted exactly (exactn.count, the counter of
section 37's reader of the numbers).  usage: eleven24.py [FIRST LAST]   (indices of the choices, to split the work)"""
import sys, itertools
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
P = [195, 234, 660, 2163, 2745, 3057, 3301, 4527, 6294, 6311, 7338, 7377]; n0, n = 8505, 93555
def crt(r, r11):
    return next(x for x in range(r, n, n0) if x % 11 == r11)
choices = list(itertools.combinations(range(12), 2))
a, b = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (0, len(choices))
best = 0
for k in range(a, b):
    i, j = choices[k]; res = {i: 0, j: 0}; nxt = 1
    for t in range(12):
        if t not in res: res[t] = nxt; nxt += 1
    B = sorted(crt(P[t], res[t]) for t in range(12) for _ in (0, 1))
    tot, first, bad = exactn.count(B, n)
    at11 = sum(v for d, v in first.items() if d % 11 == 0)
    best = max(best, tot)
    print('choice %d: pairs %d and %d share a class modulo 11: %d (first bad at a multiple of 11: %d)  %s' % (k, P[i], P[j], tot, at11, B), flush=True)
print('largest of the choices %d to %d: %d' % (a, b - 1, best))
