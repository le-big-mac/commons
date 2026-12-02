# Referee: is W+(A) = 8864 met?  A = X u Z one full group (6,4,4,2,2) at 5 with Z inside the class of six,
# and (4,4,2,2,2,2,2) at 7 with Z one class of four; Y in the class of Z at 5 and at 7 (first), or elsewhere.
import cnt24
from cnt24 import row, crt, FAIL

def build(r5, r7, mods=(3, 5, 7)):
    r3 = [0] * 7 + [1] * 3 + [2] * 2
    B = []
    for i in range(12):
        B += [crt([r3[i], r5[i], r7[i]], list(mods))] * 2
    return B

# pairs in the order X (7), Y (3), Z (2)
row(build([0, 1, 1, 2, 2, 3, 4, 0, 0, 0, 0, 0], [1, 1, 2, 3, 4, 5, 6, 0, 0, 0, 0, 0]), 105, "[(6,4,4,2,2) at 5 with Z in the six, (4,4,2,2,2,2,2) at 7 with Z a class, Y with Z at 5 and 7]")
row(build([0, 1, 1, 2, 2, 3, 4, 3, 3, 4, 0, 0], [1, 1, 2, 3, 4, 5, 6, 2, 3, 4, 0, 0]), 105, "[the same A, Y elsewhere]")
# (4,4,4,4,2) at 5 with Z a class, (4,4,2,2,2,2,2) at 7 with Z two and two in the classes of four: weights of the 32
row(build([0, 0, 1, 1, 2, 2, 3, 4, 4, 4, 4, 4], [0, 1, 2, 3, 4, 5, 6, 0, 0, 0, 0, 1]), 105, "[(4,4,4,4,2) at 5 with Z a class, at 7 Z two and two in the classes of four]")
print("FAILURES:", len(FAIL), FAIL)
