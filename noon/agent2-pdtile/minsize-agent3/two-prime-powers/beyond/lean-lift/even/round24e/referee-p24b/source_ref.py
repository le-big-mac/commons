# Referee: the three tables typed by the referee into reflib.py, read a second time by program from the SOURCES.
import re
from reflib import O12, O10_512, M10
base = '/home/agent3/lean/lift-check/even/'
# T12, Theorem A: the table rows "| (8,2,2) | 114 | 32 | **154** |"
t12 = open(base + 'twelve/t12/result.final.md', encoding='utf-8').read().split('\n')
rows = {}
cols = {}
for l in t12:
    m = re.match(r'^\| \((\d+(?:,\d+)*)\) \| (\d+) \| (\d+) \| \*{0,2}(\d+)\*{0,2} \|$', l)
    if m:
        s = tuple(int(x) for x in m.group(1).split(','))
        if sum(s) == 12 and s not in rows:
            rows[s] = int(m.group(4)); cols[s] = (int(m.group(2)), int(m.group(3)))
assert rows == O12, rows
assert all(cols[s][0] + cols[s][1] + 8 == rows[s] for s in rows)
print("T12's Theorem A, last column, nineteen rows: equal to the referee's typed copy (asserted); II + III + 8 = the last column in every row (asserted)")
# N1, Theorem 5: "(10): 1; (9,1): 1; ..." in 512ths
n1 = open(base + 'nine/n1/result.final.md', encoding='utf-8').read()
a = n1.index('**Theorem 5.**'); b = n1.index('So every multiset of ten', a)
pat = re.compile(r'\((\d+(?:,\d+)*)\): (\d+)')
got = {tuple(int(x) for x in m.group(1).split(',')): int(m.group(2)) for m in pat.finditer(n1[a:b].replace('\n', ' '))}
assert got == O10_512, got
print("N1's Theorem 5, fourteen numbers of 512ths: equal to the referee's typed copy (asserted)")
# T22, Lemma M10 (b)
t22 = open(base + 'round22/t22/result.final.md', encoding='utf-8').read().split('\n')
l = [x for x in t22 if x.startswith('**8. Lemma M10')][0]
c = l.index('(b) |Z_≥(K)| is at most')
got = {tuple(int(x) for x in m.group(1).split(',')): int(m.group(2)) for m in pat.finditer(l[c:l.index('((a) holds')])}
assert got == M10, got
print("T22's Lemma M10 (b), fourteen numbers: equal to the referee's typed copy (asserted)")
print("all assertions of source_ref.py passed")
