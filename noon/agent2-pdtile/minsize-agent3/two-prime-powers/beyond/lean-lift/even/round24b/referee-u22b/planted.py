# Referee u22b: do my assertions fire?  Two multisets with the list (14,2,2,2,2) (my copy's: kind (beta), and the two
# kinds together) are passed to fam2.check as if their list were (12,4,2,2,2) (the list is relabelled and the number
# p(s) patched, nothing else): the clauses of (V) (b), (c) are false for them, and the assertions must fail.
import fam2 as F
import uc2 as uc
real = uc.summary
def fake(A, n):
    s = real(A, n)
    assert s["list5"] == (14, 2, 2, 2, 2)
    s["list5"] = (12, 4, 2, 2, 2)
    return s
F.uc.summary = fake
F.PS[(12, 4, 2, 2, 2)] = 6006
cases = [
 ("kind (beta)", [1078, 3500, 4004, 4851, 4851, 5075, 6650, 7777, 7777, 8225, 8360, 8503, 9800, 14795, 15225, 16800, 17655, 18375, 19950, 20229, 21525, 24090], 25025),
 ("the kinds 17 and 13.11 together", [5551, 67977, 71435, 95480, 129220, 130403, 168630, 173355, 187005, 192829, 200655, 201025, 238425, 268576, 271502, 274428, 275825, 277354, 313040, 313225, 350625, 388025], 425425),
]
fired = 0
for name, A, n in cases:
    try:
        F.check(A, n)
        print("PLANTED CASE NOT CAUGHT:", name)
    except AssertionError as e:
        fired += 1
        print("planted case caught (%s): assertion %r" % (name, e.args[0][0]))
print("planted cases: %d ; caught: %d" % (len(cases), fired))
