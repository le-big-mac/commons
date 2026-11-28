# Exact K_same, K_other and per-divisor numbers for the decorations for which the text (or the brief) gives exact values.
import sys
from fractions import Fraction as Fr
from core import measure, slow_K, structure, divisors

cases = [
    ("fours on Z_3 (brief): d=3 adds 17/128, K_same 145/128", 3, [1] * 4 + [2] * 4),
    ("Z_15 (brief): 15 adds 1/16; text: K_same 17/16, K_other 5/8", 15, [3, 5, 6, 9, 10, 12]),
    ("Z_105 twelve (brief): 1/16+1/64+1/256; K_same 277/256, K_other 337/512", 105,
     [15, 30, 45, 60, 75, 90, 21, 42, 63, 84, 35, 70]),
    ("overlay Z_15 (brief): 17/128 at 3 and 1/128 at 5; K_same 73/64", 15, [1, 1, 2, 2, 4, 4, 8, 8]),
    ("head of text: Z_9 {0,0,1,2,4,5,7,8}: type OO, d=9 adds 1/32", 9, [0, 0, 1, 2, 4, 5, 7, 8]),
    ("the same without zeros: K_same 33/32, K_other 5/16", 9, [1, 2, 4, 5, 7, 8]),
    ("mixed type, 1/16 at 9: K_same 17/16", 9, [1, 4, 7, 3, 6]),
    ("17/512 at 9 attained (Lemma E9): K_same 593/512, 1/8 at 3", 9, [1, 1, 2, 2] + [3] * 4 + [6] * 4),
    ("1/64 at 21 (Lemma C attained): K_same 65/64, K_other 17/32", 21, [7, 14, 3, 6, 9, 12, 15, 18]),
    ("1/256 at 35 (Lemma C attained): K_same 257/256, K_other 5/32", 35, [7, 14, 21, 28, 5, 10, 15, 20, 25, 30]),
    ("Lemma P', p=7: share 1/8192", 21, [1, 2, 3, 3, 6, 6, 8, 9, 12, 12, 15, 16, 18, 18]),
    ("Lemma P', p=5: share 1/512", 15, [1, 2, 3, 3, 6, 7, 9, 9, 11, 12]),
    ("par. 9 example on Z_27: P(v_27 new)=1/64, credited 1/128, K_same 145/128", 27,
     [1, 1, 2, 2] + [3 * x for x in [1, 4, 7, 2, 5, 8]]),
    ("brief: {2,3,6,7,9} on Z_15: 1/16 at 15", 15, [2, 3, 6, 7, 9]),
    ("brief: {1,4,5,7,13} on Z_15: 1/16 at 15", 15, [1, 4, 5, 7, 13]),
    ("tests par. 8: shape (0) largest 129/128", 45, [9, 9, 18, 18, 27, 27, 36, 36]),
    ("tests par. 8: shape (1b) largest 149/128", 81, [3, 3, 6, 6, 9, 9, 18, 18, 27, 27, 54, 54]),
    ("tests par. 8: shape (1c) largest 273/256", 135, [15, 15, 30, 45, 48, 75, 80, 81, 93, 105, 105, 125]),
    ("counts.out: shape (1c) 273/256 second", 81, [30, 30, 62, 62, 66, 66, 69, 69, 69, 69]),
    ("first text par. 8: Z_9 pairs 1,2; fours 3,6: 593/512", 9, [1, 1, 2, 2] + [3] * 4 + [6] * 4),
    ("first text par. 8: Z_27 pairs: 149/128", 27, [1, 1, 2, 2, 3, 3, 6, 6, 9, 9, 18, 18]),
    ("first text par. 8: Z_27 fours at 9, 18: 2385/2048", 27, [1, 1, 2, 2, 3, 3, 6, 6] + [9] * 4 + [18] * 4),
    ("first text: Z_135 pairs: 307665/262144", 135,
     [5, 5, 10, 10, 15, 15, 30, 30] + [45] * 4 + [90] * 4 + [27, 27, 54, 54, 81, 81, 108, 108]),
    ("first text: Z_135 record: 78764625/67108864", 135,
     [5, 5, 10, 10, 15, 15, 30, 30] + [45] * 4 + [90] * 4 + [27] * 4 + [54] * 4 + [81] * 4 + [108] * 4),
]


def show(name, L, D, slow=False):
    r, tot, out, ks, ko = measure(L, D)
    live, info = structure(L, D)
    n1 = sum(1 for b in D if b % 3 == 1)
    n2 = sum(1 for b in D if b % 3 == 2)
    print(name)
    print("   Z_%d r=%d n1=%d n2=%d  K_same = %s = %.6f  K_other = %s" % (L, r, n1, n2, ks, float(ks), ko))
    for d in divisors(L):
        if d > 1 and out[d]['ex']:
            o = out[d]
            print("   d=%d: k=%d full=%s pat=%s  exists %s  new %s  new&same %s  credited same %s other %s" % (
                d, info[d]['k'], info[d]['full'], info[d]['pat'], Fr(o['ex'], tot), Fr(o['new'], tot),
                Fr(o['new_same'], tot), Fr(o['cred_same'], tot), Fr(o['cred_other'], tot)))
    if slow:
        s2 = slow_K(L, D)
        print("   slow check (every signing, plain remainders): K_same %s K_other %s  agree: %s" % (s2[0], s2[1], s2 == (ks, ko)))
    sys.stdout.flush()


if __name__ == "__main__":
    for name, L, D in cases:
        show(name, L, D, slow=(len(D) <= 12 and L <= 105))
    # the brief's record on Z_2835 (20 elements): chain of 3 to depth 4 (pairs, fours at the deepest level),
    # fours for 5 and pairs for 7 laid over the same elements -- read from the brief's data file by the caller
    if len(sys.argv) > 1:
        import re
        txt = open(sys.argv[1]).read()
        print("data file given:", sys.argv[1])
        print(txt[:600])
