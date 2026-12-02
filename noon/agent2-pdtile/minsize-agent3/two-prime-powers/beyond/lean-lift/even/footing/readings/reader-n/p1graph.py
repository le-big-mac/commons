import json, os, re, time, sys
F='/home/agent3/lean/lift-check/even/footing/'
brief=open(F+'brief-trace.md',encoding='utf-8').read()
paths=dict(re.findall(r'^- (\w+): `([^`]+)` \(\d+ words\)',brief,flags=re.M))
bwords={m[0]:int(m[1]) for m in re.findall(r'^- (\w+): `[^`]+` \((\d+) words\)',brief,flags=re.M)}
print('texts in brief list:',len(paths))
md=json.load(open(F+'map-data.json'))
g4=json.load(open(F+'given4.json'))
order=md['order']; pos={r:i for i,r in enumerate(order)}
print('order len',len(order),'distinct',len(set(order)),'same set as brief:',set(order)==set(paths))
# paths in given4 vs brief
E='/home/agent3/lean/lift-check/even/'
bad=[t['role'] for t in g4['texts'] if E+t['path']!=paths.get(t['role'])]
print('given4 paths differing from brief:',bad)
print('given4 words differing from brief words:',[(t['role'],t['words'],bwords[t['role']]) for t in g4['texts'] if t['words']!=bwords[t['role']]])
print('map words differing from given4:',[(t['role']) for t in g4['texts'] if md['texts'][t['role']]['words']!=t['words']])
# order by mtime of result.as-returned.md
mt={}
for r,p in paths.items():
    q=os.path.dirname(p)+'/result.as-returned.md'
    mt[r]=os.path.getmtime(q)
myorder=sorted(paths,key=lambda r:mt[r])
print('order equals mine:',myorder==order)
ties=[(a,b) for a,b in zip(myorder,myorder[1:]) if mt[a]==mt[b]]
print('ties in time:',ties)
def when(r):
    s=time.gmtime(mt[r]); return '%d %s, %02d:%02d'%(s.tm_mday,{11:'Nov',12:'Dec'}[s.tm_mon],s.tm_hour,s.tm_min)
print('when differing:',[(r,when(r),md['texts'][r]['when']) for r in order if when(r)!=md['texts'][r]['when']])
print('first',order[0],when(order[0]),'last',order[-1],when(order[-1]))
for i,r in enumerate(order): print(i,r,when(r),time.strftime('%Y-%m-%d %H:%M:%S',time.gmtime(mt[r])), paths[r].split('/')[-3])
# edges
ed=[(e['a'],e['b']) for e in md['edges']]
print('squares:',len(ed),'distinct:',len(set(ed)),'self loops:',[e for e in ed if e[0]==e[1]])
S=set(ed)
above=sorted(e for e in S if pos[e[1]]>pos[e[0]])
print('above diagonal:',len(above),above)
for a,b in above:
    print('   ',a,when(a),'names',b,when(b),'later by min: %.1f'%((mt[b]-mt[a])/60), 'same round folder:',paths[a].split('/')[-3]==paths[b].split('/')[-3], paths[a].split('/')[-3],paths[b].split('/')[-3])
mutual=sorted({tuple(sorted(e)) for e in S if (e[1],e[0]) in S})
print('mutual pairs:',mutual)
adj={}
for a,b in S: adj.setdefault(a,set()).add(b)
# SCC by Tarjan (iterative-free: recursion fine for 58)
sys.setrecursionlimit(10000)
idx={};low={};stack=[];on=set();sccs=[];c=[0]
def sc(v):
    idx[v]=low[v]=c[0];c[0]+=1;stack.append(v);on.add(v)
    for w in adj.get(v,()):
        if w not in idx: sc(w);low[v]=min(low[v],low[w])
        elif w in on: low[v]=min(low[v],idx[w])
    if low[v]==idx[v]:
        comp=[]
        while True:
            w=stack.pop();on.discard(w);comp.append(w)
            if w==v:break
        sccs.append(comp)
for v in order:
    if v not in idx: sc(v)
print('SCCs with more than one text:',[sorted(c) for c in sccs if len(c)>1])
def clo(r,adj=adj):
    seen=set();st=[r]
    while st:
        v=st.pop()
        for w in adj.get(v,()):
            if w not in seen: seen.add(w);st.append(w)
    return seen
cj=clo('J24')
print('behind J24 (excl. itself):',len(cj-{'J24'}),'J24 in own closure:','J24' in cj)
print('not behind J24:',sorted(set(order)-cj-{'J24'},key=lambda r:pos[r]))
print('J24 names directly:',len(adj['J24']),sorted(adj['J24'],key=lambda r:pos[r]))
adj2={k:set(v) for k,v in adj.items()}
for x in ('J18','J20','J22'): adj2['J24'].add(x)
cj2=clo('J24',adj2)
print('with J18,J20,J22 under J24: behind:',len(cj2-{'J24'}),'not behind:',sorted(set(order)-cj2-{'J24'},key=lambda r:pos[r]))
notb=sorted(set(order)-cj-{'J24'},key=lambda r:pos[r])
for x in notb:
    print('  ',x,'named by:',sorted(a for a,b in S if b==x),'| names',len(adj.get(x,())),'| behind it',len(clo(x)-{x}))
for x in ('J18','J20','J22'):
    print('  closure of',x,'adds beyond J24 closure:',sorted(clo(x)-cj))
# who names K21, K23, R20b -- any text behind J24?
for x in ('K21','K23','R20b'):
    print('  namers of',x,'behind J24:',sorted(a for a,b in S if b==x and (a in cj or a=='J24')), 'all namers:',sorted(a for a,b in S if b==x))
# against given4 with verdicts
g4e={(e['from'],e['to']) for e in g4['edges']}
print('given4 edges:',len(g4['edges']),'distinct',len(g4e),'to outside the 58:',sorted({e['to'] for e in g4['edges']}-set(order)),'from outside:',sorted({e['from'] for e in g4['edges']}-set(order)))
g58={e for e in g4e if e[0] in pos and e[1] in pos}
print('given4 among the 58:',len(g58), 'self loops in given4:',[e for e in g58 if e[0]==e[1]])
er=json.load(open(F+'trace/edges-read.json'))
from collections import Counter
print('edges-read:',len(er),'distinct',len({(x['from'],x['to']) for x in er}),Counter(x['verdict'] for x in er))
print('looked_up_by:',Counter(x['looked_up_by'] for x in er))
tak={(x['from'],x['to']) for x in er if x['verdict']=='a taking'}
non={(x['from'],x['to']) for x in er if x['verdict']!='a taking'}
added=sorted(tak-g58); dropped=sorted(non&g58)
print('takings not in given4 (put in):',len(added),added)
print('non-takings in given4 (left out):',len(dropped),dropped)
exp=(g58|tak)-non
print('expected squares:',len(exp),'equal to picture:',exp==S,'pic-only:',sorted(S-exp),'exp-only:',sorted(exp-S))
print('takings in picture: all?',tak<=S,'non-takings in picture:',sorted(non&S))
print('squares of picture read in place:',len(S&tak),' not read:',len(S-tak))
# counts n per edge vs given4
g4c={(e['from'],e['to']):e['count'] for e in g4['edges']}
print('n differing from given4 count:',[(e['a'],e['b'],e['n'],g4c.get((e['a'],e['b']))) for e in md['edges'] if g4c.get((e['a'],e['b']),1)!=e['n']])
# marks
pl=json.load(open(F+'trace/places.json'))
print('places:',[(p['text'],p['values'],p.get('not_a_taking')) for p in pl['places']])
J=[p['text'] for p in pl['places'] if p['values']]
print('marks in map-data:',sorted([r for r in order if md['texts'][r]['joined']],key=lambda r:pos[r]))
print('marks by places.json (values non-empty):',sorted(J,key=lambda r:pos[r]), 'equal:',set(J)=={r for r in order if md['texts'][r]['joined']})
print('stretches: given_stretches',sum(t['given_stretches'] for t in g4['texts']),'given_lists',sum(t['given_lists'] for t in g4['texts']),'sum',sum(t['given_stretches']+t['given_lists'] for t in g4['texts']))
print('keys of a text in given4:',g4['texts'][0])
json.dump({'S':sorted(S),'order':order,'paths':paths,'tak':sorted(tak),'non':sorted(non)},open('p1.json','w'))
