# Built multisets, counted from the definition (rc.py) and put through check17.
import numpy as np
from rc import MS, divisor_facs, count_bad_all
from rtest import check17, crt


def lay(sizes, p):
    """residues modulo p: class d gets sizes[d] elements, in order"""
    out = []
    for d, s in enumerate(sizes):
        out += [d] * s
    return out


def place(m, groups):
    """groups: list of lists of positions, class d = groups[d]; returns residues by position"""
    res = [None] * m
    for d, g in enumerate(groups):
        for e in g:
            res[e] = d
    assert None not in res
    return res


def show(name, parts):
    B, n = crt(parts, 17)
    stats, fails = {}, []
    c, cN, hs = check17(B, n, stats, fails, name)
    tot = count_bad_all(B, n)
    print('%s: %s on Z_%d' % (name, B, n))
    print('   |N| = %d, N_q = %s, heavy at 5, 7 and the structures at 11, 13, 17: %s, all bad signings (the modulus is prime to 3): %d, failures of check17: %d' % (
        cN, c, tuple(bool(h) for h in hs), tot, len(fails)))
    return cN, c


# positions 0..16
# 1. not heavy at 5: (11,3,1,1,1) at 5, heavy at 7, (7,1^10) at 11, (5,1^12) at 13, seventeen classes at 17
r5 = place(17, [list(range(0, 11)), [11, 12, 13], [14], [15], [16]])
r7 = place(17, [list(range(0, 5)) + list(range(11, 17)), [5], [6], [7], [8], [9], [10]])
r11 = place(17, [list(range(10, 17))] + [[j] for j in range(10)])
r13 = place(17, [[0, 1, 2, 3, 4]] + [[j] for j in range(5, 17)])
r17 = list(range(17))
show('(11,3,1,1,1) at 5 with the four other structures', [(5, r5), (7, r7), (11, r11), (13, r13), (17, r17)])

# 2. the same with the single elements of 7 inside the class of three of 5 or among the single elements of 5
r7b = place(17, [list(range(0, 11)), [11], [12], [13], [14], [15], [16]])
show('(11,3,1,1,1) at 5, the single elements of 7 = the six elements outside the class of eleven', [(5, r5), (7, r7b), (11, r11), (13, r13), (17, r17)])

# 3. heavy at 7 with (4,2,2,2,2) at 5 on T_7 + b_0, S_7 in the class of four: |N_7| = 932
#    T_7 = positions 0..10, S_7 = 11..16, b_0 = 11; A = 0..11: classes of 5: {0,1,2,11}, {3,4}, {5,6}, {7,8}, {9,10}
r5c = place(17, [[0, 1, 2, 11, 12, 13, 14, 15, 16], [3, 4], [5, 6], [7, 8], [9, 10]])
r7c = place(17, [list(range(0, 11)), [11], [12], [13], [14], [15], [16]])
show('heavy at 7, T_7 + b_0 with (4,2,2,2,2) at 5', [(5, r5c), (7, r7c), (11, r11), (13, r13), (17, r17)])
show('the same on Z_35 alone', [(5, r5c), (7, r7c)])

# 4. a full group of 7 without a single element, (5,2^6): T_5 with five different residues modulo 5, the pairs at one residue
r7d = place(17, [[0, 1, 2, 3, 4], [5, 6], [7, 8], [9, 10], [11, 12], [13, 14], [15, 16]])
r5d = [0, 1, 2, 3, 4] + [0] * 12
show('(5,2^6) at 7, T_5 on five classes of 5, the pairs in the class of its first element', [(5, r5d), (7, r7d)])
# (4,3,2^5): three on d1,d2,d3, pairs on d4,d5, the four on d4,d5,c,c
r7e = place(17, [[0, 1, 2, 3], [4, 5, 6], [7, 8], [9, 10], [11, 12], [13, 14], [15, 16]])
for name, four in (('c = d1', [3, 4, 0, 0]), ('c = d4', [3, 4, 3, 3]), ('four at d4,d4,d5,d5', [3, 3, 4, 4])):
    r5e = four + [0, 1, 2] + [3, 4] * 5
    show('(4,3,2^5) at 7, ' + name, [(5, r5e), (7, r7e)])
# (3,3,3,2^4)
r7f = place(17, [[0, 1, 2], [3, 4, 5], [6, 7, 8], [9, 10], [11, 12], [13, 14], [15, 16]])
r5f = [0, 1, 2] * 3 + [3, 4] * 4
show('(3,3,3,2^4) at 7', [(5, r5f), (7, r7f)])
# (3,2^6) with two elements outside: level 2 of 7 (modulus 49)
r49 = [0 * 7 + 0] * 3 + [7 * 1, 7 * 1, 7 * 2, 7 * 2, 7 * 3, 7 * 3, 7 * 4, 7 * 4, 7 * 5, 7 * 5, 7 * 6, 7 * 6] + [1, 1]
r5g = [0, 1, 2] + [3, 4] * 6 + [0, 0]
show('((3,2^6); 2) at level 2 of 7', [(5, r5g), (49, r49)])
# two full groups at level 2 of 7: (1^7) and (4,1^6)
r49h = [7 * d for d in range(7)] + [1 + 7 * 0] * 4 + [1 + 7 * d for d in range(1, 7)]
r5h = [0] * 7 + [1, 2, 3, 4] + [0] * 6
show('two full groups at level 2 of 7, (1^7) and (4,1^6)', [(5, r5h), (49, r49h)])
