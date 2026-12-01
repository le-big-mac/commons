"""agent3, 1 December 2026.  The pairs with 3205812 on Z_8505, carried to Z_25515 = 3 * 8505: each pair keeps its residues
modulo 243, 5 and 7; the pairs that agree modulo 243 are parted at the next digit of 3 (one of them gets the digit 1 or 2
at 243).  Each multiset is counted exactly (exactn.count, the counter of section 37's reader of the numbers).
usage: lift729.py"""
import sys, collections, itertools
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
P = [195, 234, 660, 2163, 2745, 3057, 3301, 4527, 6294, 6311, 7338, 7377]; n0, n = 8505, 25515
def crt(r729, r5, r7):
    for x in range(r729, n, 729):
        if x % 5 == r5 and x % 7 == r7: return x
base = [(p % 243, p % 5, p % 7) for p in P]
groups = collections.defaultdict(list)
for i, b in enumerate(base): groups[b[0]].append(i)
same = [g for g in groups.values() if len(g) > 1]
print('pairs that agree modulo 243:', [[P[i] for i in g] for g in same])
def count(digits):
    B = []
    for i, (r, r5, r7) in enumerate(base):
        x = crt(r + 243 * digits.get(i, 0), r5, r7); B += [x, x]
    tot, first, bad = exactn.count(sorted(B), n)
    return tot, sorted(B), first
t0, B0, f0 = count({})
print('all digits 0 at 243: %d' % t0, flush=True)
best = (t0, B0, f0)
for g in same:
    for i in g:
        for dg in (1, 2):
            t, B, f = count({i: dg})
            print('pair %d gets the digit %d at 243: %d' % (P[i], dg, t), flush=True)
            if t > best[0]: best = (t, B, f)
print('best: %d  %s' % (best[0], best[1])); print('first bad at the divisor:', ', '.join('%d: %d' % kv for kv in sorted(best[2].items())))
