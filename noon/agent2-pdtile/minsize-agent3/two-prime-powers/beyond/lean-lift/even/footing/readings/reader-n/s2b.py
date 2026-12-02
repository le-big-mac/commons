import json, re
F='/home/agent3/lean/lift-check/even/footing/'; D='/home/agent3/pq2/rule-drafts/round-sec49/'
P=json.load(open('p1.json')); order=P['order']; paths=P['paths']; S58=set(order); S={tuple(x) for x in P['S']}
G3={tuple(e) for e in json.load(open(F+'trace/graph3.json'))['edges']}
GR={tuple(e) for e in json.load(open(F+'referee-trace/gr.json'))['edges_all']}
G4={(e['from'],e['to']) for e in json.load(open(F+'given4.json'))['edges'] if e['to'] in S58}
G2={(e['from'],e['to']) for e in json.load(open(F+'given2.json'))['edges']}
ER=json.load(open(F+'trace/edges-read.json')); V={(x['from'],x['to']):x for x in ER}
both=G3&GR
print('graph3',len(G3),'gr all',len(GR),'both',len(both),'given4 among 58',len(G4))
lack=both-G4
rd_non=sorted(e for e in lack if e in V and V[e]['verdict']!='a taking'); rd_tak=sorted(e for e in lack if e in V and V[e]['verdict']=='a taking'); un=sorted(e for e in lack if e not in V)
print('in both graphs, not in given4:',len(lack),'| read as no takings',len(rd_non),'| read as takings',len(rd_tak),rd_tak,'| unread',len(un))
print('unread list:',', '.join('%s → %s'%e for e in un))
lackS=both-S
print('in both graphs, not squares of the picture:',len(lackS),'| read as no takings',len([e for e in lackS if e in V and V[e]['verdict']!='a taking']),'| unread',len([e for e in lackS if e not in V]))
sec=open(D+'section-49.draft.md',encoding='utf-8').read()
m=re.search(r'counted again by me from the two graphs: ([^)]*)\)',sec); lst=[tuple(x.strip().split(' → ')) for x in m.group(1).split(',')]
print('the section\'s list:',len(lst),'equal to mine:',sorted(lst)==un)
# given2 lacks, among namings the referee looked up
ref=[x for x in ER if x['looked_up_by'] in ('both','the referee')]
t2=sorted((x['from'],x['to']) for x in ref if x['verdict']=='a taking' and (x['from'],x['to']) not in G2)
print('looked up by the referee:',len(ref),'| takings among them',sum(x['verdict']=='a taking' for x in ref),'| takings that given2 lacks:',len(t2),t2)
print('looked up by the author only:',len([x for x in ER if x['looked_up_by']=='the author']))
msg=re.sub(r'\s+',' ',open(F+'message-second-look-referee-trace.txt',encoding='utf-8').read())
for m in re.finditer(r'[^.]*at least eight[^.]*\.',msg): print('message:',m.group(0)[:500])
for f in ['report-referee-trace.md','report-referee-trace-2.md']:
    t=re.sub(r'\s+',' ',open(F+f,encoding='utf-8').read())
    for m in re.finditer(r'[^.|]*\b(17|seventeen)\b[^.|]*[.|]',t): print(f,':',m.group(0)[:500])
last=re.sub(r'\s+',' ',open(F+'report-trace-last.md',encoding='utf-8').read())
for m in re.finditer(r'[^.]*(otherwise|three sentences)[^.]*\.',last): print('last account:',m.group(0)[:500])
j=re.sub(r'\s+',' ',open(paths['J24'],encoding='utf-8').read())
i=j.find('And the values behind the other statements that T24 is given are not traced'); print('J24 limit:',j[max(0,i-700):i+1500])
print('given4.py head:',[l for l in open(F+'given4.py',encoding='utf-8').read().split('\n')[:14] if 'lines' in l])
