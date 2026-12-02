# Referee: the author's printed case lists (p24/lists24p.out) against my own lists, entry by entry;
# and the numbers of Statements 1, 2, 5, 6, 8 as the text prints them (typed here from the text) against my values.
import re, importlib.util
from math import comb
spec = importlib.util.spec_from_file_location('reflists_mod', 'reflists_tables.py')
tb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tb)
o16, o14, b = tb.o16, tb.o14, tb.b


def m(s):
    if len(s) == 1:
        return 0
    p = 1
    for c in s:
        p *= b[c]
    return p


lines = open('/home/agent3/lean/lift-check/even/round24e/p24/lists24p.out', encoding='utf-8').read().split('\n')


def entries(txt):
    return {tuple(int(x) for x in re.findall(r'\d+', a)): int(v) for a, v in re.findall(r'(\([0-9, ]+\)): (\d+)', txt)}


l166 = [l for l in lines if l.startswith('P166: O_K empty')][0]
l148 = [l for l in lines if l.startswith('P148: O_K empty')][0]
a166 = entries(l166.split('by the 3-split of C:')[1])
mine166 = {s: 2 * m(s) + 20 * o16[s] for s in o16}
assert a166 == mine166, 'P166 (3) differs'
part2, part3 = l148.split('by the 3-split of K:')[1].split('j_K > j_C, by the 3-split of C:')
a148_2 = entries(part2)
a148_3 = entries(part3)
mine148_3 = {s: 8 * m(s) + 70 * o14[s] for s in o14}
assert a148_3 == mine148_3, 'P148 (3) differs'
S8 = {(6, 2): (4, 40), (5, 3): (8, 6), (4, 3, 1): (6, 0), (4, 2, 2): (8, 24), (3, 3, 2): (6, 4)}
mine148_2 = {s: O * 4046 + 614 * M + 34 * (70 - M) for s, (O, M) in S8.items()}
mine148_2[(6, 1, 1)] = max(O * 4046 + 614 * (8 - O) + 34 * (70 - (8 - O)) for O in range(1, 9))
assert a148_2 == mine148_2, 'P148 (2) differs'
print('the author\'s printed lists equal mine entry by entry: P166 (3): %d entries; P148 (2): %d; P148 (3): %d' % (len(a166), len(a148_2), len(a148_3)))
# numbers typed from Statements 1 and 2 of the text
st1 = {(12, 2, 2): 55384, (10, 4, 2): 53888, (8, 6, 2): 52944, (6, 6, 4): 52768, (8, 4, 4): 51696, (11, 5): 50064, (9, 7): 48656,
       (13, 3): 45480, (14, 2): 43464, (10, 6): 43248}
assert all(mine166[s] == v for s, v in st1.items())
assert max(v for s, v in mine166.items() if s not in st1) == 42864
st2 = {(10, 2, 2): 52324, (6, 6, 2): 50024, (8, 4, 2): 48788, (9, 5): 48424, (6, 4, 4): 48336}
assert all(mine148_3[s] == v for s, v in st2.items())
assert max(v for s, v in mine148_3.items() if s not in st2) == 42552
assert mine148_2 == {(4, 2, 2): 48668, (6, 2): 41764, (5, 3): 38228, (6, 1, 1): 34748, (3, 3, 2): 28976, (4, 3, 1): 26656}
assert 20 * 1338 == 26760 and max(20 * o16[s] for s in o16 if 1 in s) == 26760
print('every number of Statements 1 and 2 (typed from the text) equals mine; "every other 3-split at most 42864 / 42552" holds; "with a class of one element at most 26760" holds')
# my own remark (the like of T22's Remark P146'): the numbers
mX12 = max(m(s) for s in [(10, 2), (8, 4), (6, 6), (9, 3), (7, 5), (8, 2, 2), (6, 4, 2), (4, 4, 4), (6, 3, 3), (5, 5, 2), (5, 4, 3), (7, 3, 2)])
mX10 = max(m(s) for s in [(8, 2), (6, 4), (5, 5), (7, 3), (6, 2, 2), (4, 4, 2), (4, 3, 3), (5, 3, 2)])
a = 2 * 4 * mX12 + 20 * o16[(12, 2, 2)]
many = 136 + (2 * comb(12, 7) + 2 * 34) + 4 * 8
bb = 2 * m((12, 2, 2)) + 8 * o16[(12, 2, 2)] + 12 * many
print('my remark, sixteen (12,2,2): m(X) <= %d; j_K > j_X: %d; j_K <= j_X: %d signings with more than 8 partners, %d; so the case has at most %d, and P166 could read %d; the row %d'
      % (mX12, a, many, bb, max(a, bb), max(v for s, v in mine166.items() if s != (12, 2, 2)),
         343200 + 10880 + 2 * max(v for s, v in mine166.items() if s != (12, 2, 2)) + 30928))
a = 8 * 4 * mX10 + 70 * 614
many = 34 + (2 * comb(10, 6) + 2 * 8) + 4 * 2
c2 = {s: O * m((10, 2, 2)) + 614 * M + many * (70 - M) for s, (O, M) in S8.items()}
c2[(6, 1, 1)] = max(O * m((10, 2, 2)) + 614 * (8 - O) + many * (70 - (8 - O)) for O in range(1, 9))
nxt = max(max(v for s, v in mine148_3.items() if s != (10, 2, 2)), max(mine148_2.values()), 42980)
print('my remark, fourteen (10,2,2): m(X) <= %d; j_K > j_X: %d; j_K <= j_X: %d signings, by the 3-split of K %s; so the case has at most %d, and P148 could read %d; the row %d'
      % (mX10, a, many, sorted(c2.items(), key=lambda kv: -kv[1]), max(a, max(c2.values())), nxt, 336336 + 16520 + 2 * nxt + 30928))
# the sub-cases of case (2) that my counts meet exactly
print('case (2), K = (2,2,2) or (4,1,1), j_K < j_C: 2 (12870 + 136) + 8*2348 + 12*136 =', 2 * (12870 + 136) + 8 * 2348 + 12 * 136,
      '; K = (4,2,2), j_K < j_C: 8 (3432 + 34) + 614*24 + 34*46 =', 8 * (3432 + 34) + 614 * 24 + 34 * 46)
print('reflistcmp.py: no assertion failed')
