# Referee n24a, copy T: asserts, on the printed output of reftab.py, the numbers that the report calls "agreeing"
# and that cmptab.py does not already hold against the author's tab24.out.
import json, re
out = open("reftab.out").read()
J = json.load(open("reftab.json"))
def has(s):
    assert s in out, s
has("R16 numbers: 8 2 0 0")
has("R18 numbers: 32 6 2 0")
has("Tool 1 for 7, 18 elements, from the top: ((4^2,2^5); 0): 32")
has("level of 11: ((6,3,1^9); 0): 6; ((8,1^10); 0): 6")
has("level of 13: ((6,1^12); 0): 2")
has("powers of 7, u = 1..16: [0, 2, 0, 6, 0, 20, 2, 70, 6, 252, 20, 924, 70, 3434, 252, 12880]")
has("Tool 1 for 7, 15 elements, from the top: ((9,1^6); 0): 252")
has("Tool 1 for 11, 13 elements, from the top: ((3,1^10); 0): 6")
has("thirteen elements, level of 11, cofactor a power of 7, from the top: ((3,1^10); 0): 6")
has("TABLE A23 : none")
has("TABLE C23 : none")
has("no table at divisors prime to 15 uses a number beyond the lists: asserted")
has("no table of the levels 11 to 23 uses a number beyond the lists: asserted")
has("C7 single with the number for eighteen elements replaced by 10^12: the same table: True")
has("(3^3,2^4): 32")           # the text has 64 here
has("TABLE C7 mixed : ((1^7) and (5,2^6); 0): 1536")
has("w(R), R = 0..10: [1, 0, 2, 0, 6, 2, 20, 6, 70, 20, 254]")
has("sum of max(M7), M11..M23: 14572")
has("at most 1680 + 336 = 2016")
# pure powers of 7: the twelve numbers of the text from the top, and "more than 1680" only for four full groups
vals = sorted(J["T7"].values(), reverse=True)
assert vals[:12] == [2048, 1920, 1800, 1792, 1680, 1680, 1584, 1024, 960, 924, 900, 896], vals[:12]
big = sorted(k for k, v in J["T7"].items() if v > 1680)
assert big == sorted(["((4^5,2^2); 0)", "((6,4^3,2^3); 0)", "((6^2,4,2^4); 0)", "((8,4^2,2^4); 0)"]), big
assert J["NS"]["((2^7); 10)"] == 764
# kind 13, cofactor a power of 11: four structures, each with at least eleven single elements
nz = {k: v for k, v in J["A13b"].items() if v}
assert len(nz) == 4 and all(J["S13b"][k] >= 11 for k in nz) and max(nz.values()) == 6
# kind 11, one full group only: 33 structures; by number of single elements
nz = {k: v for k, v in J["A11one"].items() if v}
assert len(nz) == 33 and min(J["S11one"][k] for k in nz) == 6
assert [k for k in nz if J["S11one"][k] == 6] == ["((6,3^4,1^6); 0)"]
# fifteen elements at {7^b 11^a}: the text's "the same" (252) against 252 + Tool B at the level of 11
print("all assertions of refassert.py hold")
