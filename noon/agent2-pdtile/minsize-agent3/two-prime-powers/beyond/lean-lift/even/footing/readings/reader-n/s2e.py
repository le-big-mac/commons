import json, re
F='/home/agent3/lean/lift-check/even/footing/'; D='/home/agent3/pq2/rule-drafts/round-sec49/'
P=json.load(open('p1.json')); order=P['order']; pos={r:i for i,r in enumerate(order)}; S0={tuple(x) for x in P['S']}
md=json.load(open(F+'map-data.json')); S={(e['a'],e['b']) for e in md['edges']}
print('map-data.json now: squares',len(S),'same as at my first look:',S==S0,'order same:',md['order']==order,'marks:',[r for r in md['order'] if md['texts'][r]['joined']])
def clo(r,E):
    adj={}
    for a,b in E: adj.setdefault(a,set()).add(b)
    seen=set();st=[r]
    while st:
        v=st.pop()
        for w in adj.get(v,()):
            if w not in seen: seen.add(w);st.append(w)
    return seen
eight={('O21','N2'),('O23','T12'),('O23','T16'),('R1086','N1'),('R866','N1'),('T15','N2'),('T17','N2'),('W18','T12')}
c=clo('J24',S|eight); print('with the eight put in: squares',len(S|eight),'behind J24',len(c-{'J24'}),'above the diagonal',len([e for e in S|eight if pos[e[1]]>pos[e[0]]]),'on a circle',[r for r in order if r in clo(r,S|eight)])
G2={(e['from'],e['to']) for e in json.load(open(F+'given2.json'))['edges']}
ER=json.load(open(F+'trace/edges-read.json'))
from collections import Counter
print('takings that given2 lacks, by who looked up:',Counter(x['looked_up_by'] for x in ER if x['verdict']=='a taking' and (x['from'],x['to']) not in G2), [(x['from'],x['to']) for x in ER if x['verdict']=='a taking' and (x['from'],x['to']) not in G2 and x['looked_up_by']=='the author'])
sm=json.load(open(F+'edges-read-sample.json')); mine=json.load(open('samples.json'))
A={tuple(x) for x in mine['A']}; B={tuple(x) for x in mine['B']}
fa={(x['from'],x['to']) for x in sm if 'twenty squares' in x['drawn']}; fb={(x['from'],x['to']) for x in sm if 'ten pairs' in x['drawn']}
print('sample file: squares',len(fa),'equal to my draw:',fa==A,'| pairs',len(fb),'equal:',fb==B,'| verdicts:',Counter((x['verdict'],x.get('note','')) for x in sm))
mm=open(F+'make_map.py',encoding='utf-8').read()
i=mm.index('The picture can also lack squares'); print('make_map.py around:',mm[i-160:i+260])
s=open(F+'map.html',encoding='utf-8').read()
print('page 527 =',len(S)-24-20,'; page prints 527:',s.count('The other 527 squares'))
