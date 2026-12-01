# referee (second look): single multisets of twenty-two elements on Z_35 for the structures of Statement 13.
# residues modulo 7 by the sizes of the full group; residues modulo 5 given class by class of 7.
from chk22 import analyse, FAIL
from chk20 import crt
def build(sizes7, r5_by_class):
    B = []
    for t, (s, r5) in enumerate(zip(sizes7, r5_by_class)):
        assert len(r5) == s
        for x in r5: B.append(crt([x, t], [5, 7]))
    assert len(B) == 22
    return B
cases = [
 ("(16,1^6) at 7, the seventeen (11,3,1,1,1) at 5, b_0 in the class of eleven: (16,3,1,1,1)", (16,1,1,1,1,1,1), [[0]*10 + [1]*3 + [2, 3, 4]] + [[0]]*6),
 ("(16,1^6) at 7, the seventeen (11,3,1,1,1) at 5, b_0 in the class of three: (11,8,1,1,1)", (16,1,1,1,1,1,1), [[0]*11 + [1]*2 + [2, 3, 4]] + [[1]]*6),
 ("(16,1^6) at 7, the seventeen (11,3,1,1,1) at 5, b_0 alone: (11,6,3,1,1)", (16,1,1,1,1,1,1), [[0]*11 + [1]*3 + [2, 3]] + [[4]]*6),
 ("(14,3,1^5) at 7, (18,1,1,1,1) at 5", (14,3,1,1,1,1,1), [[0]*10 + [1, 2, 3, 4], [0]*3] + [[0]]*5),
 ("(14,3,1^5) at 7, (11,8,1,1,1) at 5", (14,3,1,1,1,1,1), [[0]*11 + [2, 3, 4], [1]*3] + [[1]]*5),
 ("(11,6,1^5) at 7, (18,1,1,1,1) at 5", (11,6,1,1,1,1,1), [[0]*11, [0, 0, 1, 2, 3, 4]] + [[0]]*5),
 ("(11,6,1^5) at 7, (16,3,1,1,1) at 5", (11,6,1,1,1,1,1), [[0]*11, [1, 1, 1, 2, 3, 4][:6]] + [[0]]*5),
 ("(11,4,3,1^4) at 7, (18,1,1,1,1) at 5", (11,4,3,1,1,1,1), [[0]*11, [1, 2, 3, 4], [0]*3] + [[0]]*4),
 ("(9,8,1^5) at 7, (18,1,1,1,1) at 5", (9,8,1,1,1,1,1), [[0]*9, [0]*4 + [1, 2, 3, 4]] + [[0]]*5),
]
for nm, s7, r5 in cases:
    B = build(s7, r5)
    N, N7, P5, A, hv = analyse(B, 35, nm)
    print(nm, ": N' =", N, " N_7 =", N7, " at powers of 5 outside sum 0:", P5, " heavy:", hv)
print("failures:", FAIL[:5])
