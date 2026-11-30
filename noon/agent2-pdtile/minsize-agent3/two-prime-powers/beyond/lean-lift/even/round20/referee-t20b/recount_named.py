# Referee: the author's three named pairs / triples (its part 3 (4)) and T18's two named pairs of eights, counted again
# by the referee's own program.
import exactlib as X
CASES = [
    ('author p108 (its count 2816)', 189, [[50, 50, 50, 102, 102, 103, 183, 183, 184, 185], [31, 31, 40, 40, 49, 49, 148, 148]]),
    ('author p126 (its count 3072)', 405, [[10, 10, 63, 63, 72, 135, 135, 135, 216, 234, 296, 296], [115, 115, 142, 169, 169, 385]]),
    ('author p866 (its count 4080)', 243, [[19, 19, 19, 19, 100, 100, 181, 181], [12, 12, 12, 12, 12, 12], [82, 82, 86, 86, 198, 198]]),
    ('T18 named pair of eights on Z_81 (752)', 81, [[0, 0, 0, 0, 1, 1, 2, 2], [0, 0, 27, 27, 9, 9, 18, 18]]),
    ('T18 named pair of eights on Z_243 (752)', 243, [[0, 0, 0, 0, 3, 3, 6, 6], [0, 0, 0, 0, 27, 27, 54, 54]]),
]
for name, n, cl in CASES:
    print(name, '-> my count', X.tuples_common(cl, n))
