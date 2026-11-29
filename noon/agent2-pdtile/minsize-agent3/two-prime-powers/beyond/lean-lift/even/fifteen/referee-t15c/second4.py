import re
new = open('/home/agent3/lean/lift-check/even/fifteen/t15/result.md', encoding='utf-8').read(); w = re.sub(r'\s+', ' ', new)
mine = re.sub(r'\s+', ' ', open('/home/agent3/lean/lift-check/even/fifteen/report-referee-t15c.md', encoding='utf-8').read())
t12 = re.sub(r'\s+', ' ', open('/home/agent3/lean/lift-check/even/twelve/t12/result.final.md', encoding='utf-8').read())
for s in ['the numbers ν, ν′, b of the proof of Lemma S for at most twelve elements; Lemma G.*',
          'they need ν, ν′ and b for at most twelve elements only.',
          '(its (b) and (c); by its report unrefereed)',
          'and, in T12\'s row (8,2,2), "three equal sums, or a signing of N′".',
          'and N = 1202, II = 660, III = 2520 together in the row (13,2),',
          'let ε ∈ II(B) be bad at 3^(j_0)·e, y of order e.',
          'among them (11,3,1) with 3992 (the third referee\'s).',
          '(all of B in one group, classes of 4, 2, 2, 2, 2)".*']:
    print(new.count(s), w.count(s), '|', s)
print('in my report:', mine.count('This short proof is mine and unrefereed.'), '| in T12:', t12.count('If that sum is 0, the three sums are equal'), t12.count('If not, η ∈ N′(C_8 ∪ P)'))
