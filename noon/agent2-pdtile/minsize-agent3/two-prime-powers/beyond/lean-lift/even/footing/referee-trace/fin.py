"""fin.py: last small counts for the report."""
import re, json
from rlib import *
P = paths()
NAMES = re.compile(r'β\s?\(\s?(?:18|20|22)\s?\)|(?<![A-Za-z])b\s?\(\s?(?:18|20|22)\s?\)|O\s?\(\s?(?:18|20|22)\s?\)|14401|109595|418465')
have = [r for r, p in P.items() if NAMES.search(norm(raw(p)))]
print('texts with one of the names anywhere:', len(have), sorted(have)); print('without:', len(P) - len(have))
assert 31850 // 2 == 15925 and 2 * 15925 == 31850
assert (215998 - 62838) // 2 == 76580 and 62838 + 2 * 76580 == 215998 and 62838 + 2 * 57898 < 215998 < 62838 + 2 * 89204
assert 2 * 145740 + 30928 == 322408 and 6 * 35538 + 30928 == 244156
print('sums asserted')
looked = """J20>R1064 J20>R1244 J20>R884 J22>R1066 J22>R1084 J22>R1264 J22>R886 R20b>T18 R16a>R16b R16b>R16a R20h>R20a U20>T21 R1284>T18 Z20>R18a O21>T12 O23>T14 R1086>H24 R1264>N22 T19>N2
H24>U20 N24>U20 R1064>R16b R1266>Z20 R1266>U20 Z20b>U22 Z20b>H24 R1644>T22 R1266>T24 R888>T24 R1644>T24 R1086>P24 R1644>P24 R888>P24 T24>R10 O23>T23 J24>R20b
J22>R884 T24>O23 Z20>R16b R1644>R1244 P24>R1064 J24>O21 R18a>W18 J20>R16b J22>R18b""".split()
d = json.load(open('gr.json', encoding='utf-8')); diff = {a + '>' + b: (m1, m2, au, c2) for a, b, m1, m2, au, c2 in d['diff']}
assert len(set(looked)) == len(looked) and all(e in diff for e in looked), [e for e in looked if e not in diff]
print('edges looked up in place on which two of the three differ:', len(looked))
cls = {'given2 has, author has not': 0, 'author has, given2 has not': 0, 'mine only': 0}
for e in looked:
    m1, m2, au, c2 = diff[e]
    if c2 and not au: cls['given2 has, author has not'] += 1
    elif au and not c2: cls['author has, given2 has not'] += 1
    elif m1 and not au and not c2: cls['mine only'] += 1
print(cls)
g3 = json.load(open('/home/agent3/lean/lift-check/even/footing/trace/graph3.json', encoding='utf-8')); auth = {tuple(e) for e in g3['edges']}
print("author's edges into P24 and T24:", sorted(a for a, b in auth if b == 'P24'), sorted(a for a, b in auth if b == 'T24'))
