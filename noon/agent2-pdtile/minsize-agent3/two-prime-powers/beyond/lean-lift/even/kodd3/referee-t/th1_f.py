# th1_d.py on Z_1365 = Z_3 x Z_5 x Z_7 x Z_13 (sets of up to 25 points).  The guard of th1_lib.rank_vecs (24) is replaced
# by 25: a 0,+-1 matrix of rank r <= 25 has a nonzero r x r minor of absolute value at most 25^(25/2) = 5^25 < 2^61 - 1,
# so the rank modulo 2^61 - 1 is still the exact rank.  Nothing else is changed.  Referee's own program.
import sys
import th1_lib as L
assert 5 ** 25 < L.P
def rank_vecs(vecs):
    if not vecs:
        return 0
    assert min(len(vecs), len(vecs[0])) <= 25, "Hadamard bound not available"
    basis = []
    for v in vecs:
        v = L.reduce_modp([x % L.P for x in v], basis)
        for i, x in enumerate(v):
            if x:
                inv = pow(x, L.P - 2, L.P)
                basis.append((i, [(y * inv) % L.P for y in v]))
                break
    return len(basis)
L.rank_vecs = rank_vecs
sys.argv = ["th1_d.py", "3", "5", "7", "13"]
exec(open(__file__.replace("th1_f.py", "th1_d.py")).read())
