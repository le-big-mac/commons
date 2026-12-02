import json, re
F='/home/agent3/lean/lift-check/even/footing/'
P=json.load(open('p1.json')); order=P['order']; paths=P['paths']
g1={(x['from'],x['to']) for x in json.load(open(F+'given.json'))['edges']}
eight=[('R16a','R16b'),('R16b','R16a'),('R20h','R20a'),('Z20','R18a'),('U20','T21'),('R1284','T18'),('O21','T12'),('J22','R1444')]
print('the eight takings in given.json (first version):',[(e,e in g1) for e in eight])
for v in ['given2.json','given3.json','given4.json']:
    g={(x['from'],x['to']) for x in json.load(open(F+v))['edges']}; print(v,'has of the eight:',sum(e in g for e in eight))
ar=re.sub(r'\s+',' ',open(F+'trace/result.as-returned.md',encoding='utf-8').read())
for pat in [r'[^.]*\b(sixteen|16) (edges|of them|looked)[^.]*\.',r'Takings: [^.]*\.',r'Mentions[^.]*\.',r'Errors of my pattern: [^.]*\.']:
    for m in re.finditer(pat,ar): print('as returned:',m.group(0)[:500])
rep=re.sub(r'\s+',' ',open(F+'report-trace.md',encoding='utf-8').read())
for pat in [r'[^.]*\b(sixteen|16|ten) edges[^.]*\.',r'Takings: [^.]*\.',r'Mentions[^.:]*:[^.]*\.',r'Errors of my pattern: [^.]*\.']:
    for m in re.finditer(pat,rep): print('report:',m.group(0)[:600])
# stretch kinds by given4's two patterns
it=gv=0
for r in order:
    t=open(paths[r],encoding='utf-8').read()
    for p in re.split(r'\n\s*\n',t):
        q=re.sub(r'\s+',' ',p).replace('**','\x01')
        it+=len(re.findall(r'\*Given[^*:]{0,80}:(.*?)\*',q)); gv+=len(re.findall(r'(?<![A-Za-z])GIVEN ([^.;:]{10,400})[.;:]',q))
print('by given4.py\'s two patterns: italic',it,'GIVEN clauses',gv,'sum',it+gv)
er=json.load(open(F+'trace/edges-read.json'))
from collections import Counter
print(Counter((x['looked_up_by'],x['verdict']) for x in er))
g3=json.load(open(F+'trace/graph3.json')); G3={tuple(e) for e in g3['edges']}
print('of the 52: in the look-up\'s graph',sum((x['from'],x['to']) in G3 for x in er),'; non-takings in it',sum((x['from'],x['to']) in G3 and x['verdict']!='a taking' for x in er),'; takings not in it',sum((x['from'],x['to']) not in G3 and x['verdict']=='a taking' for x in er))
S={tuple(x) for x in P['S']}
print('picture vs look-up graph: both',len(S&G3),'picture only',len(S-G3),'look-up only',len(G3-S))
gr=json.load(open(F+'referee-trace/gr.json')); GR={tuple(e) for e in gr['edges_all']}
print('picture vs referee\'s widest: both',len(S&GR),'picture only',len(S-GR),'referee only',len(GR-S))
print('squares in the picture that neither the look-up\'s graph nor the referee\'s widest has:',len(S-G3-GR),sorted(S-G3-GR)[:60])
