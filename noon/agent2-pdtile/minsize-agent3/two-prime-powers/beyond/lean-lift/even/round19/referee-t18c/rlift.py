# The text's multiset with the first split (14,2,2) and 57594, with the class of fourteen moved one level deeper in
# its 3-tree (all fourteen congruent modulo 9; its tree at the levels 3, 4, 5), on Z_8505 = 243*35.  Question: is the
# piece "III outside F_0" then 4*(572 + 34) = 2424 > 4*580 = 2320 (the text's reading of the largest value of III)?
from rcount import Counter, parts
from rcheck import check

import sys, json
B = json.loads(sys.argv[1]) if len(sys.argv) > 1 else [244, 244, 252, 252, 651, 651, 1215, 1215, 1647, 1647, 1755, 1755, 1784, 1784, 2598, 2598, 2691, 2691]
n = 8505


def crt(r3, r5, r7):
    for x in range(r3, n, 243):
        if x % 5 == r5 and x % 7 == r7:
            return x


L = []
for b in B:
    r3 = b % 81
    if r3 % 3 == 0:
        r3 = 3 * r3
    L.append(crt(r3, b % 5, b % 7))
L.sort()
c1 = Counter(2835)
p1 = parts(c1, B)
print('as in the text, Z_2835:', B)
print('  ', p1, check(p1))
c = Counter(n)
p = parts(c, L)
print('lifted, Z_8505:', L)
print('  ', p, check(p))
print('III outside F_0: %d -> %d ; S prime: %d -> %d ; bad: %d -> %d' % (p1['IIIout'], p['IIIout'], p1['Sprime'], p['Sprime'], p1['bad'], p['bad']))
