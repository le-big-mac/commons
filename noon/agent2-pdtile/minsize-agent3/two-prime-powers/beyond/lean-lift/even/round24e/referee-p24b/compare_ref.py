# Referee: the lists that the TEXT prints, read by program from the text and from the author's output, against the
# lists formed by lists_ref.py from the tables typed by the referee from the sources.
import re
from reflib import B, O12, O10, M10, M12

text = open('/home/agent3/lean/lift-check/even/round24e/p24/result.as-returned.md', encoding='utf-8').read().split('\n')
setting = [l for l in text if l.startswith('**Setting and words.**')][0]
a = setting.index('**o_10(s)**'); b = setting.index('**M_10(s)**')
pat = re.compile(r'\((\d+(?:,\d+)*)\): (\d+)')
t_o10 = {tuple(int(x) for x in m.group(1).split(',')): int(m.group(2)) for m in pat.finditer(setting[a:b])}
t_m10 = {tuple(int(x) for x in m.group(1).split(',')): int(m.group(2)) for m in pat.finditer(setting[b:])}
assert t_o10 == O10, (t_o10, O10)
assert t_m10 == M10, (t_m10, M10)
print("the text's o_10 (14 numbers) equals N1's Theorem 5 doubled, as typed by the referee from N1: asserted")
print("the text's M_10 (14 numbers) equals T22's Lemma M10 (b), as typed by the referee from T22: asserted")
# the text's b(2..16)
bl = setting[setting.index('b(2), …, b(16) = ') + len('b(2), …, b(16) = '):].split('.')[0]
tb = [int(x) for x in bl.split(',')]
assert tb[:11] == [B[r] for r in range(2, 13)], tb
print("the text's b(2), ..., b(12) equal T22's list: asserted")
# Lemma M12 (b) in Statement 3 against the dictionary typed by the referee (a check of the typing)
st3 = [l for l in text if l.startswith('**3. Lemma M12')][0]
c = st3.index('(b) |Z_≥(K)| is at most')
t_m12 = {tuple(int(x) for x in m.group(1).split(',')): int(m.group(2)) for m in pat.finditer(st3[c:st3.index('((a) holds')])}
assert t_m12 == M12, t_m12
print("Statement 3's nineteen numbers equal the referee's typed copy: asserted")

def m_of(s):
    if len(s) == 1:
        return 0
    m = 1
    for cc in s:
        m *= B[cc]
    return m

out = open('/home/agent3/lean/lift-check/even/round24e/p24/lists24p.out', encoding='utf-8').read().split('\n')
pat2 = re.compile(r'\((\d+(?:, \d+)*),?\): (\d+)')
def read(prefix):
    l = [x for x in out if x.startswith(prefix)][0]
    return {tuple(int(x) for x in m.group(1).split(', ')): int(m.group(2)) for m in pat2.finditer(l[len(prefix):])}
a_i = read('P1210: j_C < j_K, by the 3-split of C:')
a_ii = read('P1210: j_K <= j_C, by the 3-split of K:')
case_i = {s: 38 * m_of(s) + 2 * 1078 + 252 * O12[s] for s in O12}
case_ii = {s: 1078 * O10[s] + 146 * M10[s] + 2016 for s in O10}
assert a_i == case_i and len(a_i) == 19, (a_i, case_i)
assert a_ii == case_ii and len(a_ii) == 14
print("the author's printed list of (i) (19 numbers) and of (ii) (14 numbers) equal the referee's: asserted")
l3 = [x for x in out if x.startswith('P1210: equal finite levels')][0]
pat3 = re.compile(r'\(\((\d+(?:, \d+)*)\), \((\d+(?:, \d+)*)\)\): (\d+)')
got = {(tuple(int(x) for x in m.group(1).split(', ')), tuple(int(x) for x in m.group(2).split(', '))): int(m.group(3)) for m in pat3.finditer(l3)}
def case_iii(sc, sk):
    return O12[sc] * O10[sk] + (O12[sc] - 8) * M10[sk] + 252 * 8 + (O10[sk] - 2) * M12[sc] + 924 * 2
allv = sorted(((case_iii(sc, sk), (sc, sk)) for sc in O12 if len(sc) > 1 for sk in O10 if len(sk) > 1), reverse=True)
assert len(got) == 6 and all(case_iii(*k) == v for k, v in got.items()) and sorted(got.values(), reverse=True) == [v for v, _ in allv[:6]], got
print("the author's six largest numbers of (iii) equal the referee's six largest of 234: asserted:", sorted(got.values(), reverse=True))
print("all assertions of compare_ref.py passed")
