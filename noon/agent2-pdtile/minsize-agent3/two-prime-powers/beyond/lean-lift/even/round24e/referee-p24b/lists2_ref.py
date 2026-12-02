# Referee, second look: the lists of Lemmas P166 (3) and P148 (3) from the tables read from the SOURCES, the numbers
# of Remarks 10 and 11, of the sentence beside Theorem 6, and of clause (ii') again.
from math import comb
from reflib2 import read_table, B
from reflib import O12, O10, M10

o16 = read_table('seventeen/t16/result.final.md', 16)
o14 = read_table('fifteen/t14/result.final.md', 14)
print("T16's table:", len(o16), "rows; largest", max(o16.values()), "at", max(o16, key=o16.get), "; (12,2,2):", o16[(12, 2, 2)], "; (10,4,2):", o16[(10, 4, 2)])
print("T14's table:", len(o14), "rows; largest", max(o14.values()), "at", max(o14, key=o14.get), "; (10,2,2):", o14[(10, 2, 2)], "; (6,6,2):", o14[(6, 6, 2)])
assert len(o16) == 30 and len(o14) == 24

def m_of(s):
    if len(s) == 1:
        return 0
    m = 1
    for c in s:
        m *= B[c]
    return m

p166_3 = {s: 2 * m_of(s) + 20 * o16[s] for s in o16}
p148_3 = {s: 8 * m_of(s) + 70 * o14[s] for s in o14}
top16 = sorted(p166_3.items(), key=lambda t: -t[1]); top14 = sorted(p148_3.items(), key=lambda t: -t[1])
print("P166 (3), the five largest:", top16[:5]); print("P148 (3), the five largest:", top14[:5])
assert top16[0] == ((12, 2, 2), 55384) and top16[1] == ((10, 4, 2), 53888)
assert top14[0] == ((10, 2, 2), 52324) and top14[1] == ((6, 6, 2), 50024)
p166_1 = 20 * max(o16.values()); p166_2 = 2 * 15218 + 8 * 2348 + 12 * 136
assert (p166_1, p166_2) == (46960, 50852)
S8 = {(6, 2): (4, 40), (5, 3): (8, 6), (4, 3, 1): (6, 0), (4, 2, 2): (8, 24), (3, 3, 2): (6, 4)}
p148_2 = {s: o * 4046 + 614 * M + 34 * (70 - M) for s, (o, M) in S8.items()}; p148_2[(6, 1, 1)] = 8 * 4046 + 34 * 70
assert max(p148_2.values()) == 48668 and 70 * max(o14.values()) == 42980
# Remark 11 (a)
mX12 = max(m_of(s) for s in O12); mX10 = max(m_of(s) for s in O10)
assert (mX12, mX10) == (584, 156)
a1 = 2 * 4 * mX12 + 20 * o16[(12, 2, 2)]
t_a = 136 + (2 * comb(12, 7) + 2 * 34) + 4 * 8
a2 = 2 * m_of((12, 2, 2)) + 8 * o16[(12, 2, 2)] + 12 * t_a
print("Remark 11 (a):", a1, a2, "; the signings with a partner of sum 0 outside Z_>=(K):", t_a, "; m(C):", m_of((12, 2, 2)))
assert (a1, a2, t_a) == (51432, 49168, 1820)
# Remark 11 (b)
b1 = 8 * 4 * mX10 + 70 * o14[(10, 2, 2)]
t_b = 34 + (2 * comb(10, 6) + 2 * 8) + 4 * 2
def b2(o, M):
    return o * m_of((10, 2, 2)) + 614 * M + (70 - M) * t_b
b2l = {s: b2(o, M) for s, (o, M) in S8.items()}; b2l[(6, 1, 1)] = max(b2(o, 8 - o) for o in range(0, 9))
print("Remark 11 (b):", b1, sorted(b2l.items(), key=lambda t: -t[1]), "; the signings:", t_b)
assert b1 == 47972 and t_b == 478 and b2l == {(4, 2, 2): 46068, (5, 3): 43620, (6, 2): 43572, (6, 1, 1): 42804, (3, 3, 2): 41012, (4, 3, 1): 40468}
assert all(b2(o, M) == o * 1168 + 136 * M + 33460 for o in range(9) for M in range(71))
new166 = max(p166_1, p166_2, max(v for s, v in p166_3.items() if s != (12, 2, 2)), a1, a2)
new148 = max(42980, 48668, max(v for s, v in p148_3.items() if s != (10, 2, 2)), b1, max(b2l.values()))
print("with Remark 11: P166", new166, "; P148", new148)
assert (new166, new148) == (53888, 50024)
rows = [343200 + 10880 + 2 * new166 + 30928, 336336 + 16520 + 2 * new148 + 30928, 332640 + 16096 + 2 * 52820 + 30928]
print("the rows with the added clauses:", rows, "; III:", 2 * new166, 2 * new148, 2 * 52820, "; 501954 less each:", [501954 - r for r in rows])
assert rows == [492784, 483832, 485304] and (2 * new166, 2 * new148) == (107776, 100048)
assert [343200 + 10880 + 2 * 55384 + 30928, 336336 + 16520 + 2 * 52324 + 30928, 332640 + 16096 + 2 * 56816 + 30928] == [495776, 488432, 493296]
# Remark 10
r10a = 2 * (comb(16, 8) + 136) + 8 * 2348 + 12 * 136
r10b = 8 * (comb(14, 7) + 34) + 614 * 24 + 34 * 46
print("Remark 10:", r10a, r10b)
assert (r10a, r10b) == (46428, 44028)
# clause (ii') again
mir = {s: 924 * O10[s] + 146 * m_of(s) + 8 * 292 for s in O10 if len(s) > 1}
srt = sorted(mir.items(), key=lambda t: -t[1])
print("(ii'):", srt[:7])
assert [v for _, v in srt[:7]] == [52144, 45624, 44264, 43096, 41744, 40952, 34728]
print("all assertions of lists2_ref.py passed")
