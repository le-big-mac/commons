# Referee n24b: multisets built by the structures that my argument derives for a T''-signing outside A(B)
# (the cofactor a power of 7); the predicted numbers of such signings are ASSERTED.  Z_1925, (4,2^10) at 11.
import random, sys
import cntb, buildb
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 91)
def build(lst, r7_by_class, rng):
    # classes of 5 in the order D, c, c', c'', Q; r7_by_class: for each class of 5 the list of residues modulo 7
    first = []
    r7 = []
    for k, s in enumerate(lst):
        first += [k] * s
        assert len(r7_by_class[k]) == s
        r7 += r7_by_class[k]
    r25 = buildb.second_digits(first, {0: buildb.SPLIT[lst[0]]}, rng)
    r11 = buildb.classes(buildb.R11, 11, rng)
    return buildb.combine([r25, r7, r11], [25, 7, 11])
cases = [
 # (list, residues modulo 7 by class of 5, predicted T'' outside A, sizes at 7, text of the case)
 ((14,4,2,2,2), [[1,1,1,1,2,2,3,3,4,4,5,5,6,6], [0,0,0,0], [0,0], [0,0], [0,0]], 32, '(10,4,2^5): the class of ten = all elements outside D'),
 ((14,4,2,2,2), [[0,0,1,1,2,2,3,3,4,4,5,5,6,6], [0,0,1,1], [0,0], [0,0], [0,0]], 8, '(10,4,2^5): two elements of D in the class of ten'),
 ((14,4,2,2,2), [[1,1,1,1,2,2,3,3,4,4,5,5,6,6], [0,0,1,1], [0,0], [0,0], [0,0]], 16, '(8,6,2^5)'),
 ((14,4,2,2,2), [[0,0,1,1,2,2,3,3,4,4,5,5,6,6], [0,0,0,0], [0,0], [0,0], [0,0]], 16, '(12,2^6)'),
 ((16,2,2,2,2), [[1,1,1,1,1,1,2,2,3,3,4,4,5,5,6,6], [0,0], [0,0], [0,0], [0,0]], 30, '(8,6,2^5)'),
 ((16,2,2,2,2), [[0,0,1,1,1,1,2,2,3,3,4,4,5,5,6,6], [0,0], [0,0], [0,0], [0,0]], 16, '(10,4,2^5)'),
 ((16,2,2,2,2), [[0,0,0,0,1,1,2,2,3,3,4,4,5,5,6,6], [0,0], [0,0], [0,0], [0,0]], 14, '(12,2^6)'),
 ((12,4,4,2,2), [[1,1,2,2,3,3,4,4,5,5,6,6], [0,0,1,1], [0,0,2,2], [0,0], [0,0]], 8, '(8,4,4,2^4)'),
 ((12,6,2,2,2), [[1,1,2,2,3,3,4,4,5,5,6,6], [0,0,1,1,2,2], [0,0], [0,0], [0,0]], 8, '(8,4,4,2^4)'),
]
MET = {(12,4,4,2,2): 28552, (12,6,2,2,2): 27096, (14,4,2,2,2): 27616, (16,2,2,2,2): 26984}
for lst, r7c, pred, txt in cases:
    for rep in range(2):
        B, n = build(lst, r7c, rng)
        r = buildb.parts(B, n, 1)
        print('heavy', buildb.fmt(lst), 'with', txt, 'at 7: N′', r['Nprime'], '= p', r['p'], '+ higher', r['hi'], '+ a', r['a'], '+ T″ outside A', r['t2_not_a'], '(predicted', pred, '); T″ in all', r['t2'])
        assert r['t2_not_a'] == pred, (lst, txt, r)
        assert r['Nprime'] == r['p'] + r['hi'] + r['a'] + r['t2_not_a']
        assert r['Nprime'] <= MET[lst]
print('the predicted numbers of T″-signings outside A(B) are met exactly: asserted')
