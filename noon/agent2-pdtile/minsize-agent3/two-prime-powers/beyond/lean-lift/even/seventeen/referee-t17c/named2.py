"""Referee, second look: three more multisets counted from the definition with refcount.py (each through rowtest.check)."""
from rowtest import check, cols, BRIEF, FAIL
from target import build
def show(name, B, n):
    res = check(B, n, name, derived=True); s = res['split']
    print(name); print('  ', B, 'on Z_%d' % n)
    print('   3-split', s, ' bad signings', res['total'], ' N', res['N'], ' II', res['II'], ' II outside N', res['IIoutN'], ' III', res['III'], ' row', sum(cols(s)[:3]), ' columns', cols(s)[:3], ' rejected by the exact step', res['false_pos'])
show('(11,5,1), column II: twelve elements with (4,2,2,2,2) modulo 5, five more congruent to u modulo 5', [0, 0, 0, 0, 6, 6, 12, 12, 3, 3, 9, 4, 4, 4, 4, 4, 14], 15)
show('(9,7,1), column II: ten elements with (2,2,2,2,2) modulo 5, seven more congruent to u modulo 5', [0, 0, 6, 6, 12, 12, 3, 3, 9, 4, 4, 4, 4, 4, 4, 4, 14], 15)
S5 = [e for e in range(17) if sum(1 for x in BRIEF if x % 5 == BRIEF[e] % 5) == 1]
for extra, u in ((6, 9), (0, 3), (13, 16)):
    C5 = S5 + [extra]; big = [e for e in range(17) if e not in C5 and e != u]
    B, n = build([big, C5, [u]]); show("(11,5,1), the brief's multiset with S_5 in the class of five (S_5 at positions %s, fifth element %d, u %d)" % (S5, extra, u), B, n)
print('failures:', len(FAIL))
