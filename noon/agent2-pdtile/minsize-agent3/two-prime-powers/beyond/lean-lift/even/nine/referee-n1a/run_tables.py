# Referee: the numbers of the text recomputed from the third text's definitions; the three examples recounted.
import sys, random
from fractions import Fraction as Fr
from ref_eng import *

print('E3(1..12):', [str(E3(r)) for r in range(1, 13)])
text_E3 = [Fr(0), Fr(0), Fr(1, 4), Fr(0), Fr(3, 16), Fr(1, 32), Fr(5, 32), Fr(1, 32), Fr(35, 256), Fr(5, 128)]
print('E3(1..10) equal to the text\'s list:', [E3(r) for r in range(1, 11)] == text_E3)

text9 = {(7, 1, 1): 35, (3, 3, 3): 32, (5, 3, 1): 30, (6, 3): 22, (7, 2): 20, (5, 4): 18, (5, 2, 2): 12, (4, 3, 2): 12,
         (8, 1): 0, (6, 2, 1): 0, (4, 4, 1): 0, (9,): 0}
text11 = {(9, 1, 1): 126, (5, 3, 3): 107, (7, 3, 1): 105, (5, 5, 1): 100, (8, 3): 78, (9, 2): 70, (6, 5): 66, (7, 4): 60,
          (6, 3, 2): 44, (7, 2, 2): 40, (5, 4, 2): 36, (4, 4, 3): 36, (10, 1): 0, (8, 2, 1): 0, (6, 4, 1): 0, (11,): 0}
for m, unit, text in ((9, 256, text9), (11, 1024, text11)):
    allp = [p for k in (1, 2, 3) for p in partitions(m, k)]
    mine = {p: term3(p) * unit for p in allp}
    print('m =', m, 'partitions into at most three parts:', len(allp), '; in the text\'s list:', len(text))
    diff = [(p, str(mine[p]), text.get(p)) for p in allp if p not in text or mine[p] != text[p]]
    print('  terms (units of 1/%d):' % unit, sorted(((str(v), p) for p, v in mine.items()), key=lambda t: -Fr(t[0])))
    print('  differing from the text:', diff)
    print('  exact share for (m-2,1,1): P(S_(m-2)=1)/2 =', psum(m - 2, 1) / 2 * unit)

for m, unit in ((9, 256), (11, 1024)):
    for q in (5, 7, 11):
        if q > m:
            continue
        st = structures(m, q)
        vals = sorted(((lam_text(s, R, q) * unit, s, R) for s, R in st), key=lambda t: -t[0])
        nosingle = [(s, R) for s, R in st if 1 not in s]
        print('m = %d, q = %d: %d structures; without a single element: %s' % (m, q, len(st), nosingle))
        print('   largest values of Lemma 3 (units of 1/%d):' % unit, [(str(v), s, R) for v, s, R in vals[:6]])
        d = [(s, R, str(lam_prop5(s, R, q) * unit), str(lam_text(s, R, q) * unit)) for s, R in st
             if lam_prop5(s, R, q) != lam_text(s, R, q)]
        print('   where Lemma 3 differs from Proposition 5 as printed (structure, Prop. 5, Lemma 3):', d)
        if m == 11 and q == 5:
            print('   ((6,2,1,1,1);0):', lam_text((6, 2, 1, 1, 1), 0, 5) * unit)
print('shares of Lemma 4: m=9:', psum(5, 1) / 8 * 256, '/256; m=11:', psum(7, 1) / 8 * 1024, '/1024')
print('M_7 (m=11):', 2 * Fr(1, 64) * psum(5, 1) * 1024, '/1024;  bad at 7 (m=9):', 2 * Fr(1, 64) * psum(3, 1) * 512, 'signings')
print('Theorem 1: not (7,1,1):', 32 + 11 + 3, ' (7,1,1):', 35 + 10 + 3)
print('Theorem 3: not (9,1,1):', 107 + 39 + 11 + 1, ' (9,1,1):', 126 + 35 + 10 + 1, ' exceptional:', 126 + 14 + 11 + 1)

# the examples
ex = [([0, 0, 0, 1, 2, 3, 39, 75, 90], 105), ([2, 9, 15, 18, 20, 21, 22, 31, 33, 39], 45),
      ([0, 1, 2, 3, 315, 390, 525, 735, 774, 930, 945], 1155)]
for B, n in ex:
    c = Ctx(n, len(B))
    print('example on Z_%d:' % n, B, 'bad signings (filter + exact):', c.count_exact(B), 'of', 2 ** len(B),
          '| upper count by filter', c.count_upper(B), '| false positives of the filter', c.falsepos)
print('slow all-signings count of the first example:', count_slow(ex[0][0], 105))
# engine against the slow count
rng = random.Random(5)
agree = 0
tot = 0
for n, m in ((15, 9), (45, 7), (105, 8), (63, 9), (75, 6), (315, 7), (21, 9), (165, 7)):
    c = Ctx(n, m)
    for _ in range(6):
        if rng.random() < 0.5:
            B = [rng.randrange(n) for _ in range(m)]
        else:
            u = crt_units(n)
            B = combine(n, {p: rand_tree(list(range(m)), p, a, rng) for p, a in factor(n).items()}, u)
        tot += 1
        agree += (c.count_exact(B) == count_slow(B, n))
print('engine against the slow count: equal in', agree, 'of', tot)
