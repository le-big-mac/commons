# The last column of the section's table ("largest count known of the row"): each multiset counted again, exact integers.
import time
from badlib import bad_set
t0 = time.time()

def split(B, n):
    j = 1
    while n % 3 ** j == 0:
        cl = {}
        for b in B:
            cl[b % 3 ** j] = cl.get(b % 3 ** j, 0) + 1
        if len(cl) > 1:
            return tuple(sorted(cl.values(), reverse=True)), j
        j += 1
    return (len(B),), None

CASES = [
    ("(14,4,4) the planner's multiset, Z_8505", 8505, [15, 15, 873, 873, 2967, 2967, 3873, 3873, 5701, 5701, 5701, 5701, 6279, 6279, 6549, 6549,
                                                        7512, 7512, 8291, 8291, 8291, 8291], 835916),
    ("(14,4,4) R1444's search, pairs, Z_8505", 8505, 2 * [540, 1271, 1271, 1917, 2592, 4224, 5523, 7425, 7479, 8131, 8131], 835916),
    ("(10,6,6) R1066's Remark B, Z_467775", 467775, 2 * [33129, 106602, 165678, 226776, 291305, 308225, 312910, 398770, 410515, 423425, 463704], 834696),
    ("(10,8,4) R1084's Remark L, Z_93555", 93555, 2 * [36234, 61975, 2675, 20661, 37910, 30618, 22116, 74620, 57835, 58617, 93070], 832474),
    ("(12,6,4) R1264's second referee's, Z_467775", 467775, 2 * [61779, 156425, 173229, 211045, 235503, 310730, 338215, 417852, 428076, 464526, 465385], 834302),
    ("(8,8,6) R886's Remark X, Z_155925", 155925, 2 * [13285, 15500, 20904, 54027, 55900, 58401, 99065, 119045, 124030, 127578, 140455], 833956),
    ("(16,4,2) T22's first referee's, Z_280665", 280665, 2 * [65097, 79519, 81479, 111996, 130549, 139806, 191430, 217512, 239463, 240543, 264465], 833798),
]
for name, n, B, want in CASES:
    B = sorted(B)
    assert len(B) == 22
    bad, per = bad_set(B, n)
    c = int(bad.sum())
    print("%-46s first split %-10s at level %s  bad signings %d  the section/text has %d  %s  (%.0f s)" % (
        name, split(B, n)[0], split(B, n)[1], c, want, "EQUAL" if c == want else "DIFFERENT", time.time() - t0), flush=True)
