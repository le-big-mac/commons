"""Reader of the words, round sec49, second look: the counts that now stand side by side, the one square, the sample,
the lines "*Given:*", and squares on the chains that the look-up followed.  Reads only; prints."""
import json, io, os, re
from collections import Counter
F = os.path.expanduser('~/lean/lift-check/even/footing/')
D = json.load(io.open(F + 'map-data.json', encoding='utf-8')); order = D['order']; pos = {r: i for i, r in enumerate(order)}
E = {(e['a'], e['b']) for e in D['edges']}
g4 = json.load(io.open(F + 'given4.json', encoding='utf-8')); T = {t['role'] for t in g4['texts']}
G4 = {(e['from'], e['to']) for e in g4['edges'] if e['to'] in T}
R = json.load(io.open(F + 'trace/edges-read.json', encoding='utf-8')); RT = {(x['from'], x['to']): x['verdict'] for x in R}
S = json.load(io.open(F + 'edges-read-sample.json', encoding='utf-8'))
print('squares', len(E), '; given4 among the 58', len(G4), '; read edges', len(RT), Counter(RT.values()))
print('sample file: entries', len(S), Counter((x.get('drawn', '?')[:40], x['verdict']) for x in S))
SQ = [(x['from'], x['to']) for x in S if 'twenty squares' in x.get('drawn', '')]; PR = [(x['from'], x['to']) for x in S if 'twenty squares' not in x.get('drawn', '')]
print('sample squares', len(SQ), 'all squares of the picture:', all(k in E for k in SQ), '; none in edges-read:', all(k not in RT for k in SQ))
print('sample pairs', len(PR), 'none a square:', all(k not in E for k in PR), [k for k in PR if k in G4], 'in given4')
inpic_read = [k for k in RT if k in E]
print('squares with a verdict of the two instances:', len(inpic_read), '; with one of the sample:', len(SQ), '; with none:', len(E) - len(inpic_read) - len(SQ))
def clo(Es, r):
    adj = {}
    for a, b in Es: adj.setdefault(a, set()).add(b)
    seen = set(); st = [r]
    while st:
        v = st.pop()
        for w in adj.get(v, ()):
            if w not in seen: seen.add(w); st.append(w)
    return seen
B = clo(E, 'J24'); print('behind J24', len(B - {'J24'}))
B2 = clo(E - {('T24', 'T23')}, 'J24'); print('without T24->T23: lost', sorted(B - B2))
B3 = clo(E - {('T23', 'O23')}, 'J24'); print('without T23->O23: lost', sorted(B - B3))
single = [(k, sorted(B - clo(E - {k}, 'J24'))) for k in sorted(E) if B - clo(E - {k}, 'J24')]
print('single squares that carry a text behind J24:', len(single)); print('   ', [(k, v) for k, v in single if 'T23' in v or 'O23' in v])
notk = [(x['from'], x['to']) for x in S if x['verdict'] != 'a taking' and (x['from'], x['to']) in E]
print('sample non-takings in the picture:', notk, '; behind J24 without them:', len(clo(E - set(notk), 'J24') - {'J24'}))
gr = json.load(io.open(F + 'referee-trace/gr.json', encoding='utf-8')); g3 = json.load(io.open(F + 'trace/graph3.json', encoding='utf-8'))
RA = {tuple(x) for x in gr['edges_all']}; AU = {tuple(x) for x in g3['edges']}
both = {k for k in RA & AU if k[0] in T and k[1] in T}
a = both - G4; b = both - E
print('both graphs have, given4 lacks:', len(a), Counter(RT.get(k, 'unread') for k in a))
print('both graphs have, the picture lacks:', len(b), Counter(RT.get(k, 'unread') for k in b))
print('   unread:', sorted(k for k in b if k not in RT))
print('   the 11 among the sample pairs:', [k for k in PR if k in b])
# the lines "*Given:*" with their content after the star, by the rule of given4.py written out again
paths = re.findall(r'^- ([A-Za-z0-9]+): `([^`]+result\.final\.md)`', io.open(F + 'brief-trace.md', encoding='utf-8').read(), re.M)
print('texts in the brief\'s list:', len(paths))
n = 0; per = Counter()
for role, p in paths:
    t = io.open(p, encoding='utf-8').read()
    for para in re.split(r'\n\s*\n', t):
        q = re.sub(r'\s+', ' ', para).replace('**', '\x01')
        for m in re.finditer(r'\*Given[^*:]{0,80}:(.*?)\*', q):
            if len(m.group(1).strip()) < 3: n += 1; per[role] += 1
print('lines "*Given:*" with the content after the star:', n, 'in', len(per), 'texts', sorted(per.items()))
print('texts with sentences of a "Given" that name a value (given4.json):', sorted(Counter(j['text'] for j in g4['joined']).items()))
# squares on the chains that the look-up followed and quoted, or that its referee walked (my list, from the two texts)
CH = '''T24>O21 T24>T21 T24>T23 T24>T19 T24>T22 T24>W18 T24>T20 T24>T18 T24>N24 Z20>T20 Z20>W18 T23>T18 T23>T20 T23>T21 T23>O23 T23>N22
T22>T18 T22>T20 T22>T21 T22>T19 O21>T18 O21>T20 O21>T19 T20>T18 R20h>Z20 R20a>Z20 Z20b>Z20 J24>Z20 J24>T24 O23>N22 O23>T21 N22>T21 N24>T21 R1444>T21
K23>O23 K23>T23 K21>O21 K21>T21 R884>T20 R866>T20 Z20>R884
P24>T16 P24>T14 P24>T12 P24>T22 P24>T18 P24>N24 P24>H24 N24>T18 N24>T20 N24>N22 N24>R14a H24>N24 H24>T15
R10104>R1066 R10104>R10 R10104>T22 R10104>T14 R10104>N24 R1644>R16a R1644>Z20 R1644>T20 R1644>U20 R1644>R16b R1644>N24 R1644>H24
R1464>W18 R1464>T14 R1464>T18 R1464>R1064 R1464>T20 R1464>T22'''.split()
CH = [tuple(x.split('>')) for x in CH]; assert len(set(CH)) == len(CH)
sq = [k for k in CH if k in E]; nov = [k for k in sq if k not in RT and k not in set(SQ)]
print('my list of namings told on the chains:', len(CH), '; squares:', len(sq), '; not squares:', [k for k in CH if k not in E])
print('   squares of it with a verdict in edges-read:', [k for k in sq if k in RT], '; in the sample:', [k for k in sq if k in set(SQ)])
print('   squares of it among the 527 without a verdict:', len(nov))
print('   sample squares that are on my list:', [k for k in SQ if k in set(CH)])
