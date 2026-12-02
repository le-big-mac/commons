# One-off (second look): a multiset of the row whose sum of Lemma S1086 (a) for S_X is above the 6904 that the text
# met: X u Z one full group (6,4,2,2,2) at 5 with Z its class of six, and one full group (4,2,2,2,2,2,2) at 7 whose
# class of four lies in Z (then the eight signings with seven equal class sums +-2 have the sum +-4 on Z: weight 28).
from rlib86 import crt
from s86r import union_data, count, L16, L14

M = 35
n = 3 * M
five = {'Z': [0] * 6, 'X': [1, 1, 1, 1, 2, 2, 3, 3, 4, 4]}
for name, seven_Z, seven_X, y5, y7 in (
        ('the class of four of 7 in Z, the two other elements of Z one class of 7', [0, 0, 0, 0, 1, 1], [2, 2, 3, 3, 4, 4, 5, 5, 6, 6], 0, 0),
        ('the class of four of 7 in Z, the two other elements of Z in two classes', [0, 0, 0, 0, 1, 2], [1, 2, 3, 3, 4, 4, 5, 5, 6, 6], 0, 0),
        ('three of the class of four of 7 in Z', [0, 0, 0, 1, 1, 2], [0, 2, 3, 3, 4, 4, 5, 5, 6, 6], 0, 0),
        ('no full group at 7 (all 0 modulo 7)', [0] * 6, [0] * 10, 0, 0)):
    X = [crt([(0, 3), (five['X'][i], 5), (seven_X[i], 7)]) for i in range(10)]
    Z = [crt([(2, 3), (five['Z'][i], 5), (seven_Z[i], 7)]) for i in range(6)]
    Y = [crt([(1, 3), (y5, 5), (y7, 7)]) for i in range(8)]
    u = union_data(X, Z, n, M, L16, 8)
    v = union_data(Y, Z, n, M, L14, 10)
    sx, sy, szd, sp = count(X + Y + Z, n)
    assert sx <= u['sum'] <= 7280 and sy <= v['sum'] <= 6390 and sp <= 15982
    print('%s: Z_%d X %s Y %s Z %s' % (name, n, X, Y, Z))
    print('   X u Z: %s %s, N-prime %d (pure %d, others %d), the sum for S_X %d; Y u Z: N-prime %d, the sum for S_Y %d; counted: S_X %d, S_Y %d, S_Z u D %d' % (
        u['kind'], u.get('list'), u['n'], u.get('npure', 0), u.get('others', 0), u['sum'], v['n'], v['sum'], sx, sy, szd))
