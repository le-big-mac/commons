# multisets of the row with split level 2 (a multiset of part 3 times 3, plus a constant), so that the clause
# "a signing bad at a level below j_0 is bad at e" (Lemma T) is exercised by rrow.analyse; the pieces must be those of the multiset itself
from rrow import *
C = {
 'c3 times 3 plus 1': (8505, [54, 54, 731, 731, 1468, 1468, 1540, 1540, 3322, 3322, 3404, 3404, 3429, 3429, 4620, 4620, 4636, 4636, 4861, 4861, 6318, 6318, 6567, 6567], 3182924),
 'c7 times 3 plus 2': (3645, [0, 0, 1, 1, 3, 10, 10, 23, 23, 23, 23, 735, 748, 748, 1215, 2190, 2193, 2242, 2242, 2430, 2430, 2673, 2944, 2944], 3151372),
 'c1 times 3': (1215, [0, 0, 1, 1, 23, 23, 23, 23, 298, 298, 495, 495, 735, 735, 892, 892, 975, 975, 990, 990, 1000, 1000, 1054, 1054], 3174724),
 'the new multiset of Z_8505 times 3 plus 1': (8505, [1464, 1464, 1540, 1540, 2935, 2935, 3160, 3160, 3456, 3456, 4870, 4870, 5105, 5105, 6318, 6318, 6831, 6831, 7535, 7535, 8022, 8022, 8425, 8425], 3183700),
}
for k, (n, B, tot) in C.items():
    c = 1 if 'plus 1' in k else 2 if 'plus 2' in k else 0
    B3 = [3 * b + c for b in B]
    o = analyse(B3, 3 * n)
    assert o['j0'] == 2 and o['bad'] == tot, (o['j0'], o['bad'])
    print(k, 'on Z_%d, j0 = %d:' % (3 * n, o['j0']), line(o), flush=True)
