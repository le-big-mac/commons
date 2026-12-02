# Referee j20a, second look: stems of change 6; where NU(15) and NP(18) are looked up by the Rules (change 3, 4);
# the sums of Remark J2 and the referees' own sums as the revised text has them.
import re, io, contextlib
from math import comb
from fractions import Fraction
EV = '/home/agent3/lean/lift-check/even/'
def norm(s): return re.sub(r'\s+', ' ', s).strip()
# ---- change 6: the stems
for r in ['r866', 'r884', 'r1244', 'r1064']:
    t = norm(open(EV + 'round20/%s/result.final.md' % r, encoding='utf-8').read())
    c = {s: t.count(s) for s in ['wording', 'wordings', 'two wordings', '> 1024', 'more than 1024']}
    print(r, c)
    assert c['wording'] > 0 and c['two wordings'] == 0 and c['> 1024'] == 0 and c['wordings'] == 0
print('ASSERTED: in each of R866, R884, R1244, R1064 the stem "wording" stands, and "wordings", "two wordings", "> 1024" do not')
t = norm(open(EV + 'round20/r866/result.final.md', encoding='utf-8').read())
q = 'Lemma N20: its number for a heavy list, which then has more than 1024 signings at that level; 2076 otherwise'
k = t.find(q); assert t.count(q) == 1
print('R866, the clause of the proof, in place: ...%s[[%s]]%s...' % (t[max(0, k - 600):k], q, t[k + len(q):k + len(q) + 300]))
tr = norm(open(EV + 'round20/r866/result.as-returned.md', encoding='utf-8').read())
print('the same clause in R866\'s copy as returned: %d time(s)' % tr.count(q))

# ---- my Rules, with a record of which numbers each row looks up
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    import splits_ja as S
class Rec(dict):
    def __init__(self, d, name, log): super().__init__(d); self.name = name; self.log = log
    def __getitem__(self, k): self.log.add((self.name, k)); return super().__getitem__(k)
    def get(self, k, default=None):
        self.log.add((self.name, k)); return super().get(k, default)
looked = {}
for k in S.order:
    log = set()
    S.rules_row(k, Rec(S.O0, 'O', log), Rec(S.NP0, 'NP', log), Rec(S.NU0, 'NU', log), Rec(S.OS0, 'os', log))
    looked[k] = log
nu15 = [k for k in S.order if ('NU', 15) in looked[k]]
moves15 = [k for k in S.order if S.rules_row(k, S.O0, S.NP0, {**S.NU0, 15: 1203}, S.OS0)[4] != S.base[k]]
print('NU(15) is looked up by the Rules in:', nu15, '; it moves:', moves15)
assert set(moves15) == {(14, 5, 1), (13, 5, 2), (12, 5, 3), (10, 5, 5)}
assert set(nu15) - set(moves15) == {(11, 5, 4), (9, 6, 5), (8, 7, 5)}
assert all(k in S.closed_ret for k in nu15)
print('ASSERTED: NU(15) moves four closed rows and is looked up without moving the number in exactly three more closed rows, (11,5,4), (9,6,5), (8,7,5)')
np18 = [k for k in S.order if ('NP', 18) in looked[k]]
print('NP(18) is looked up (by my program\'s way of forming NU(18) and the minima) in:', np18)
inf = {k: S.rules_row(k, S.O0, {**S.NP0, 18: 10 ** 12}, S.NU0, S.OS0)[4] for k in S.order}
assert [k for k in S.order if inf[k] != S.base[k]] == [(16, 2, 2)]
assert set(np18) - {(16, 2, 2)} == {(17, 2, 1), (15, 3, 2), (14, 4, 2), (13, 5, 2), (12, 6, 2), (11, 7, 2), (10, 8, 2), (9, 9, 2)}
print('ASSERTED: NP(18) is looked up in eight closed rows and in (16,2,2); with 10^12 in its place only (16,2,2) changes')
# (15,3,2) without Lemma 15s
v = S.rules_row((15, 3, 2), S.O0, S.NP0, S.NU0, {k2: v2 for k2, v2 in S.OS0.items() if k2 != 15})
assert v[4] == 25242 and v[1] == 4448 and v[2] == 18616
print('ASSERTED: (15,3,2) with no lemma for os(15): 4448 + 18616 + 2178 = 25242')

# ---- Remark J2 and the other sums
Z = 184756; TOP = 34434
row = {'(4,4,4,4,4)': 34434, '(6,4,4,4,2)': 32328 + 2048, '(6,6,4,2,2)': 32328 + 1928, '(8,4,4,2,2)': 32328 + 1920, '(8,6,2,2,2)': 32328 + 1808,
       '(10,4,2,2,2)': 32328 + 1904, '(12,2,2,2,2)': 32328 + 1842, 'other': 32328 + 2076}
assert [row[k] for k in ['(6,4,4,4,2)', '(6,6,4,2,2)', '(8,4,4,2,2)', '(8,6,2,2,2)', '(10,4,2,2,2)', '(12,2,2,2,2)', 'other']] == [34376, 34256, 34248, 34136, 34232, 34170, 34404]
out_ret = max(v for k, v in row.items() if k != '(4,4,4,4,4)')
rowR = dict(row); rowR['(12,2,2,2,2)'] = 32328 + 1840; rowR['other'] = 32328 + 1906
assert rowR['(12,2,2,2,2)'] == 34168 and rowR['other'] == 34234
out_R = max(v for k, v in rowR.items() if k != '(4,4,4,4,4)')
assert out_ret == 34404 and out_R == 34376
others = {'39 rows': 34386, '(12,4,4) R (i)': 34368, '(8,8,4)': 34044}
def thr(r866, r1064, inrow):
    m = max(list(others.values()) + [r866, r1064, inrow]); return m, m + Z
print('J2 (a): outside (4,4,4,4,4) in the row, as returned %d, with Remarks R1 and R2 %d' % (out_ret, out_R))
print('point 3: R866+ (ii) 34402, road U 34398, in-row 34404 :', thr(34402, 34398, out_ret))
assert thr(34402, 34398, out_ret) == (34404, 219160)
print('J2 (b) WITH R1, R2: (iii) 34300, road U 34398, in-row 34376 :', thr(34300, 34398, out_R))
assert thr(34300, 34398, out_R) == (34398, 219154)
print('J2 (b) WITHOUT R1, R2 (the line read alone): in-row 34404 :', thr(34300, 34398, out_ret))
assert thr(34300, 34398, out_ret) == (34404, 219160)
print('J2 (c) WITH R1, R2 and (iii): road U + N 34332 :', thr(34300, 34332, out_R))
assert thr(34300, 34332, out_R) == (34386, 219142)
print('J2 (c) WITHOUT R1, R2: ', thr(34300, 34332, out_ret), '; J2 (c) with R1, R2 but (ii) for (iii):', thr(34402, 34332, out_R))
assert TOP - 26640 - 4968 - 518 == 2308 and 2308 - 2178 == 130
assert 22880 + 8832 + 544 + 2178 + 26 == 34460 and 26656 + 4896 + 976 + 2076 == 34604 and 26640 + 4944 + 672 + 2178 == 34434
print('ASSERTED: 130; 34460; 34604; and the sums of Remark J2 as printed above')
