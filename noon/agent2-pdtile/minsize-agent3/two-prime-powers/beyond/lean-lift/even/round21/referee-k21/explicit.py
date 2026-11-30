# Two explicit systems for the referee's remark on Proposition 5 by the kind of overlap (modulus 4849845), each
# through chk.check_one (every statement asserted), with the multiset printed.
from math import prod
import cnt, chk

sg = cnt.Signs(21)
PR = (3, 5, 7, 11, 13, 17, 19)
N = prod(PR)


def crt(res):
    x = 0
    for r, m in zip(res, PR):
        M = N // m
        x += r * M * pow(M, -1, m)
    return x % N


def multiset(S3, S5, S7, T11, T13, T17, T19):
    A = {3: S3, 5: S5, 7: S7}
    for q, T in ((11, T11), (13, T13), (17, T17), (19, T19)):
        assert len(T) == 22 - q and len(set(T)) == len(T)
        A[q] = [b for b in range(21) if b not in T]
    cols = [[1 + A[p].index(b) if b in A[p] else 0 for b in range(21)] for p in PR]
    return [crt([c[b] for c in cols]) for b in range(21)]


def show(name, want, *sets):
    B = multiset(*sets)
    r = chk.check_one(sg, B, N)
    print(f"{name}: S_3, S_5, S_7, T_11, T_13, T_17, T_19 = {sets}; the multiset {B} on Z_{N}; count {r['count']}; "
          f"|Z_q| = {r['zsize']}; nonempty F_q(P): {r['fsize']}; by divisor (signings bad there, with repetition): "
          f"{sorted(r['per'].items())}")
    assert r["count"] == want, (name, r["count"], want)
    print(f"   = {want} (ASSERTED)")


# S_3 meets S_5; S_7 disjoint from both; S_3, S_5, S_7 in T_11; S_3, S_7 in T_13
show("S_3 meets S_5", 247478, [0, 1], [1, 2, 3, 4], [5, 6, 7, 8, 9, 10], list(range(11)),
     [0, 1, 5, 6, 7, 8, 9, 10, 11], [12, 13, 14, 15, 16], [17, 18, 19])
# S_3 disjoint from S_5 and meets S_7; S_3, S_5, S_7 in T_11; S_3, S_5 in T_13
show("S_3 meets S_7 and not S_5", 247542, [0, 1], [2, 3, 4, 5], [0, 6, 7, 8, 9, 10], list(range(11)),
     [0, 1, 2, 3, 4, 5, 11, 12, 13], [14, 15, 16, 17, 18], [14, 19, 20])

# the brief's multiset through chk.check_one: the conditions (iv) to (x) READ from the multiset
BRIEF = [2722720, 2858856, 2339337, 4117113, 2066064, 218505, 3403400, 3680250, 2802660, 166335, 4500435, 2545725,
         3174930, 1708245, 3061065, 2605845, 553770, 2321550, 2325750, 2589795, 3585945]
r = chk.check_one(sg, BRIEF, N)
st = r["st"]
T11, T13, T19 = (sorted(st.q[q]["T"][0]) for q in (11, 13, 19))
print(f"the brief's multiset: count {r['count']}; (d17, d19, c, c') = {r['tup']}; S_3 = {st.S[3]}, S_5 = {st.S[5]}, "
      f"S_7 = {st.S[7]}, T_11 = {T11}, T_13 = {T13}, T_17 = {sorted(st.q[17]['T'][0])}, T_19 = {T19}; "
      f"T_11 n T_13 = {sorted(set(T11) & set(T13))}, T_19 n T_11 = {sorted(set(T19) & set(T11))}")
assert r["count"] == 248462 and r["tup"] == (0, 0, 0, 0)
