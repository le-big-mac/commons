# every quoted string in the paragraphs of the text that give referee A1's report: is it, word for word, in the report?
import re, sys
rep = open('report-referee-a1.md').read()
norm = lambda s: re.sub(r'\s+', ' ', s.replace('\\*', '*').replace('**', '')).strip()
repn = norm(rep)
txt = open('a/result.md').read().split('\n')
def quotes(s):
    return re.findall(r'"([^"]{12,})"', s)
head = txt[4]
a1_head = head[head.index('Referee A1 had'):head.index('Referee A2 had')] + head[head.index('A1: "Not checked'):head.index('A2, not tested')]
s3 = txt[94]
a1_s3 = s3[s3.index('*Referee A1*'):s3.index('*Referee A2*')]
lem3 = txt[50]
a1_l3 = lem3[lem3.index("*Referee A1's remark"):]
for name, part in (('head', a1_head), ('§3', a1_s3), ('Lemma 3 remark', a1_l3)):
    for q in quotes(part):
        print('%-15s %-5s %s' % (name, norm(q) in repn, q[:110]))
