import json
P=json.load(open('p1.json')); order=P['order']; pos={r:i for i,r in enumerate(order)}
S={tuple(x) for x in P['S']}; tak={tuple(x) for x in P['tak']}
F='/home/agent3/lean/lift-check/even/footing/'
md=json.load(open(F+'map-data.json'))
def clo(r,E):
    adj={}
    for a,b in E: adj.setdefault(a,set()).add(b)
    seen=set();st=[r]
    while st:
        v=st.pop()
        for w in adj.get(v,()):
            if w not in seen: seen.add(w);st.append(w)
    return seen
c=clo('J24',S); print('behind J24:',len(c))
marks=[r for r in order if md['texts'][r]['joined']]
print('marked texts:',marks,'| marked and behind J24:',[r for r in marks if r in c],'| T23 behind:', 'T23' in c)
# squares whose single removal takes a text out from behind J24
br=[]
for e in sorted(S):
    if e[0]=='J24' or e[0] in c:
        c2=clo('J24',S-{e})
        if len(c2)<len(c): br.append((e,sorted(c-c2,key=lambda r:pos[r]), e in tak))
print('single squares on which "behind J24" hangs:',len(br))
for e,lost,read in br: print('  ',e[0],'->',e[1],'| without it not behind:',lost,'| read in place:',read)
# without the three sampled non-takings
bad={('R1066','R1244'),('R886','R8'),('R20b','R866')}
print('behind J24 without the three sampled non-takings:',len(clo('J24',S-bad)))
# in-degree from behind-set for each text behind J24
indeg={r:sorted(a for a,b in S if b==r and (a in c or a=='J24')) for r in c}
low=sorted(((len(v),r,v) for r,v in indeg.items()),key=lambda x:(x[0],pos[x[1]]))
print('texts behind J24 named by at most two texts that are J24 or behind it:')
for n,r,v in low:
    if n<=2: print('  ',r,n,v,['read' if (a,r) in tak else 'unread' for a in v])
# with the three extra squares: circles?
E2=S|{('J24','J18'),('J24','J20'),('J24','J22')}
loops=[r for r in order if r in clo(r,E2)]; print('texts on a circle with the three squares of the box:',loops)
print('squares above the diagonal with the box ticked:',sorted(e for e in E2 if pos[e[1]]>pos[e[0]]))
# J24's direct names: the ten joined texts and the others
d=sorted([b for a,b in S if a=='J24'],key=lambda r:pos[r]); print('J24 names',len(d))
e24=[e for e in md['edges'] if e['a']=='J24']
joined=[e['b'] for e in e24 if any('that it joins' in u for u in e['under'])]
print('of them headed as joined (by "under", first three heads only):',joined)
# longest chain below J24 (number of squares), in the graph without the pair's back edge
import functools, sys
sys.setrecursionlimit(10000)
adj={}
for a,b in S:
    if (a,b)!=('R16b','R16a'): adj.setdefault(a,set()).add(b)
@functools.lru_cache(None)
def depth(v): return 1+max((depth(w) for w in adj.get(v,())),default=-1) if adj.get(v) else 0
print('longest chain of squares below J24 (R16b -> R16a left out):',depth('J24'))
# degree facts
out={r:sum(1 for a,b in S if a==r) for r in order}; inn={r:sum(1 for a,b in S if b==r) for r in order}
print('named by most:',sorted(inn.items(),key=lambda x:-x[1])[:6]); print('names most:',sorted(out.items(),key=lambda x:-x[1])[:6])
print('named by none:',[r for r in order if inn[r]==0]); print('names none:',[r for r in order if out[r]==0])
