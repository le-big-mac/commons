# Referee h24b: three more questions to my table (mytab.py is imported: it prints its own output first).
import mytab as T
from collections import Counter

# (1) Does any clause of Statement 6 rest on N24's Proposition T24 (32, 128 for fourteen, sixteen in Lemma E24 (c))?
#     With the refereed 34 and 136 (as N24 returned): the rule-E numbers again.
T.NP[14] = 34
T.NP[16] = 136
vals = []
for r in T.rows:
    S, P, heavy, lem, ng, single = r
    if "E24" in lem:
        s = S[0][0]
        R = sum(S[1])
        b, t, t2 = T.e24_bound(s, R, T.tool1(S[0], (R,)))
        vals.append((b, T.name(S)))
vals.sort(reverse=True)
print("rule E with 34, 136 for 32, 128: top:", vals[:6])
print("   above 16252:", [v for v in vals if v[0] > 16252])
print("   changed against 32, 128:", sorted(set(v for v in vals) - set((r[3]["E24"][0], T.name(r[0])) for r in T.rows if "E24" in r[3]), reverse=True)[:6])
T.NP[14] = 32
T.NP[16] = 128

# (2) Case C: is T''(B, i) empty by the paragraph "When T'' is empty" (no full group with largest + least >= 14, no class of >= 14 outside)?
cs = [r for r in T.rows if T.case(r) in ("C", "C5")]
print("cases C and C5: the largest (largest + least) of a full group:", max(f[0] + f[4] for r in cs for f in r[0][0]),
      "; the largest class outside:", max(u for r in cs for u in r[0][1]),
      "; the largest class at all:", max(max(f[0] for f in r[0][0]) for r in cs))
print("case C by the number of groups:", sorted(Counter(r[4] for r in cs if T.case(r) == "C").items()))
print("case C: largest Tool 1 number + 2056 =", max(r[1] for r in cs if T.case(r) == "C") + 2056)

# (3) all structures with a class of one element: P(S) + 14572 against the lemma used; how many structures need more than the crude sum
need = [r for r in T.rows if r[5] and r[1] + T.OTHERS > 17440]
print("structures with a class of one element and Tool 1 number above 2868 (the crude sum alone does not give 17440):", len(need),
      "by case:", dict(Counter(T.case(r) for r in need)))
# and the structures WITHOUT a class of one element that are not heavy: by case
print("not heavy without a class of one element:", dict(Counter(T.case(r) for r in T.rows if not r[5] and not r[2])))
# E24: p + t + t'' by structure, values >= 14196 (17440 - 2056 - 1188)
print("values of the heavy lists (Tool 1):", sorted((r[1] for r in T.rows if r[2]), reverse=True))

# (4) the numbers of Statements 5 and 6, ASSERTED (mytab.py only prints them)
assert len(T.structs) == 661 and T.odd_outside == 145
assert dict(T.cc) == {'heavy': 13, 'E24': 61, 'E+': 157, 'O24': 1, 'M': 331, 'V': 7, 'C5': 2, 'C': 89}, dict(T.cc)
assert len(T.forms) == 22
assert not T.nolemma
top = lambda c, k: sorted((T.best(r) for r in T.rows if T.case(r) == c), reverse=True)[:k]
topP = lambda c, k: sorted({r[1] for r in T.rows if T.case(r) == c}, reverse=True)[:k]
assert sorted({T.best(r) for r in T.rows if T.case(r) == 'E24'}, reverse=True)[:8] == [17440, 16456, 16392, 16072, 15556, 15512, 15496, 15296]
assert sum(1 for r in T.rows if T.case(r) == 'E24' and T.best(r) == 17440) == 1
assert top('E+', 6) == [11016, 10696, 10456, 10256, 10216, 10076]
assert top('O24', 1) == [14942] and top('M', 3) == [12364, 12364, 11296]
assert topP('V', 3) == [1632, 1630, 1568] and top('V', 1) == [3688]
assert sorted(T.best(r) for r in T.rows if T.case(r) == 'C5') == [4492, 5274] and topP('C5', 2) == [2016]
assert topP('C', 2) == [1680, 1600] and sum(1 for r in T.rows if T.case(r) == 'C' and r[1] == 1680) == 5
assert all(r[4] == 5 for r in T.rows if T.case(r) == 'C' and r[1] == 1680)
assert top('C', 1) == [16252]
assert sorted((T.best(r), T.name(r[0])) for r in T.rows if not r[2] and T.best(r) > 16252) == sorted(
    [(17440, '(6,4,4,4,4) ; outside (2,) in 1 groups'), (16456, '(6,6,4,4,2) ; outside (2,) in 1 groups'), (16392, '(8,4,4,4,2) ; outside (2,) in 1 groups')])
assert max(T.best(r) for r in T.rows if not r[2]) == 17440
assert max(r[3]["E24"][0] - T.A_MAX for r in T.rows if T.case(r) == "E24") == 15384
assert T.OTHERS == 14572 and 26696 - 17440 == 9256 and 15384 + 2048 == 17432 and 15384 + 8 == 15392
print("all the numbers of Statements 5 and 6 that my table has: asserted, hold")
