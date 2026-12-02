import json, re, random, sys
P=json.load(open('p1.json')); order=P['order']; paths=P['paths']; pos={r:i for i,r in enumerate(order)}
S={tuple(x) for x in P['S']}; tak={tuple(x) for x in P['tak']}; non={tuple(x) for x in P['non']}
F='/home/agent3/lean/lift-check/even/footing/'
md=json.load(open(F+'map-data.json')); under={(e['a'],e['b']):(e['n'],e['under']) for e in md['edges']}
TXT={r:open(paths[r],encoding='utf-8').read() for r in order}
def zones(t):
    Z=[]
    # paragraphs
    for pm in re.finditer(r'(?s)(?:(?!\n\s*\n).)+',t):
        p0,p1=pm.start(),pm.end(); p=t[p0:p1]
        for m in re.finditer(r'(?<!\*)\*(?!\*)\s*(?:Given|GIVEN)\b',p):
            e=m.end()
            while True:
                k=p.find('*',e)
                if k<0: k=len(p); break
                if p[k:k+2]=='**': e=k+2; continue
                break
            inner=p[m.end():k]
            c=inner.split(':',1)[1] if ':' in inner else inner
            if len(c.strip())<3: Z.append((p0+m.start(),p1,'italic "Given:" alone, rest of paragraph'))
            else: Z.append((p0+m.start(),p0+k,'italic'))
        for m in re.finditer(r'(?<![A-Za-z])GIVEN ',p):
            k=re.search(r'[.;](?:\s|$)',p[m.end():]); e=m.end()+(k.start() if k else min(400,len(p)-m.end()))
            Z.append((p0+m.start(),p0+e,'GIVEN clause'))
    L=t.split('\n'); off=[0]
    for l in L: off.append(off[-1]+len(l)+1)
    for i,l in enumerate(L):
        if re.match(r'\s*\*\*Given\b',l):
            j=i+1
            while j<len(L) and (L[j].strip()=='' or L[j].lstrip().startswith(('- ','* ','  '))) and j-i<80: j+=1
            Z.append((off[i],off[j],'own list'))
        elif re.match(r'\s*- ',l) and re.search(r'(?<!\*)\bGiven: ',l):
            Z.append((off[i]+l.index('Given: '),off[i+1],'list line'))
    return Z
ZON={r:zones(TXT[r]) for r in order}
def occ(a,b):
    t=TXT[a]; out=[]
    for m in re.finditer(r'(?<![A-Za-z0-9])'+re.escape(b)+r'(?![A-Za-z0-9])',t):
        k=[z[2] for z in ZON[a] if z[0]<=m.start()<z[1]]
        out.append((m.start(),m.end(),sorted(set(k))))
    return out
def ctx(a,s,e,w0=230,w1=260): 
    t=TXT[a]; return re.sub(r'\s+',' ',t[max(0,s-w0):s])+'⟦'+t[s:e]+'⟧'+re.sub(r'\s+',' ',t[e:e+w1])
rng=random.Random(20261202)
pool=sorted(S-tak-non)
print('squares not in edges-read.json:',len(pool))
sampA=rng.sample(pool,20)
o=open('sampleA.txt','w',encoding='utf-8')
for n,(a,b) in enumerate(sampA,1):
    oc=occ(a,b); inz=[x for x in oc if x[2]]
    o.write('\n######## A%d: %s -> %s   (n=%s; under: %s)   occurrences of the name: %d, inside my zones: %d\n'%(n,a,b,under[(a,b)][0],under[(a,b)][1],len(oc),len(inz)))
    for s,e,k in inz[:5]: o.write('  [%s] %s\n\n'%(', '.join(k),ctx(a,s,e)))
    if a.startswith('J'):
        for m in re.finditer(r'(?m)^\*\*\((\d+)[′]*\) [^:\n]*: '+re.escape(b)+', [^\n]{0,200}',TXT[a]): o.write('  [joined head] %s\n\n'%m.group(0)[:300])
    if not inz:
        for s,e,k in oc[:4]: o.write('  [outside my zones] %s\n\n'%ctx(a,s,e))
o.close()
print('sample A:',sampA)
rng2=random.Random(20261203)
cand=[]
for a in order:
    for b in order:
        if pos[b]<pos[a] and (a,b) not in S and re.search(r'(?<![A-Za-z0-9])'+re.escape(b)+r'(?![A-Za-z0-9])',TXT[a]): cand.append((a,b))
print('pairs without a square, B earlier, name of B in A:',len(cand),'; all pairs with B earlier and no square:',sum(1 for a in order for b in order if pos[b]<pos[a] and (a,b) not in S))
sampB=rng2.sample(sorted(cand),10)
o=open('sampleB.txt','w',encoding='utf-8')
for n,(a,b) in enumerate(sampB,1):
    oc=occ(a,b); inz=[x for x in oc if x[2]]
    o.write('\n######## B%d: %s -> %s  (no square; in edges-read: %s)  occurrences of the name: %d, inside my zones: %d\n'%(n,a,b,('taking' if (a,b) in tak else 'non-taking' if (a,b) in non else 'no'),len(oc),len(inz)))
    for s,e,k in inz[:10]: o.write('  [%s] %s\n\n'%(', '.join(k),ctx(a,s,e)))
    for s,e,k in [x for x in oc if not x[2]][:3]: o.write('  [outside my zones] %s\n\n'%ctx(a,s,e,150,170))
o.close()
print('sample B:',sampB)
json.dump({'A':sampA,'B':sampB},open('samples.json','w'))
