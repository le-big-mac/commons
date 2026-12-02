# Referee: a multiset of the row whose list at 5 is (6,6,4,4,4), with b10's 3-trees, Y in five classes modulo 5 and
# X with the residues of ref_np.py's best structure under that list; and b10's lift with Z in two classes modulo 5 (list (12,4,4,2,2)).
from refbuilt_tools import crt
from ref24 import count24
X243 = [0,0,81,81,162,162,1,1,2,2]; Y243 = [0,0,9,9,18,18,3,3,6,6]; Y5 = [0,0,1,1,2,2,3,3,4,4]
def lift(x5, z5, name):
    n = 729 * 5
    B = [crt([(3 * a) % 729, r], [729, 5]) for a, r in zip(X243, x5)] + [crt([(3 * a + 1) % 729, r], [729, 5]) for a, r in zip(Y243, Y5)] \
        + [crt([2, r], [729, 5]) for r in z5]
    print("  ", name, "B =", sorted(B))
    count24(B, n, name)
lift([0,0,1,1,2,3,2,3,2,3], [2,3,4,4], "h1 (referee's; list (6,6,4,4,4))")
lift([0]*10, [1,1,2,2], "h2 (referee's; b10's lift with Z in two classes modulo 5)")
