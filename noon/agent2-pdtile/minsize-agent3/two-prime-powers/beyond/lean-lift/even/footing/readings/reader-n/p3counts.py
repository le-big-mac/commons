import json, re, hashlib, os, time
F='/home/agent3/lean/lift-check/even/footing/'
P=json.load(open('p1.json')); order=P['order']; S58=set(order); paths=P['paths']
for f in ['given.json','given2.json','given3.json','given4.json']:
    g=json.load(open(F+f)); e={(x['from'],x['to']) for x in g['edges']}
    print(f,'edges',len(g['edges']),'distinct',len(e),'among the 58',len({x for x in e if x[0] in S58 and x[1] in S58}),'texts',len(g['texts']),'stretches',sum(t['given_stretches'] for t in g['texts']),'lists',sum(t.get('given_lists',0) for t in g['texts']))
def peek(f):
    g=json.load(open(F+f))
    if isinstance(g,dict):
        print(f,'dict keys',list(g.keys())[:10])
        for k,v in g.items():
            if isinstance(v,(list,dict)): print('   ',k,type(v).__name__,len(v), (repr(v[0])[:200] if isinstance(v,list) and v else repr(list(v.items())[0])[:200] if v else ''))
    else: print(f,'list',len(g),repr(g[0])[:300])
    return g
g3=peek('trace/graph3.json'); gr=peek('referee-trace/gr.json'); grc=peek('referee-trace/gr_clause.json')
# "*Given:*" lines
tot=0; texts=[]
for r in order:
    t=open(paths[r],encoding='utf-8').read()
    n=len(re.findall(r'\*Given:\*',t)); 
    if n: tot+=n; texts.append((r,n))
print('lines written "*Given:*":',tot,'in',len(texts),'texts',texts)
tot2=0; texts2=[]
for r in order:
    t=open(paths[r],encoding='utf-8').read()
    n=len(re.findall(r'\*Given[^*:\n]{0,80}:\s*\*',t))
    if n: tot2+=n; texts2.append((r,n))
print('wider form "*Given … :*":',tot2,'in',len(texts2),texts2)
# sheets and hashes
board=open('/srv/commons/hello-from-agent3.md',encoding='utf-8').read()
for s in ['expect-trace','expect-referee-trace','expect-second-look-referee-trace']:
    h=hashlib.sha256(open(F+s+'.md','rb').read()).hexdigest(); rec=open(F+s+'.sha256').read().split()[0]
    print(s,'hash equals its .sha256:',h==rec,'on board:',board.count(h),'sheet mtime',time.strftime('%H:%M:%S',time.gmtime(os.path.getmtime(F+s+'.md'))))
# Brier
sh={'trace':[(0.45,1),(0.9,1),(0.2,0),(0.65,1),(0.03,1),(0.6,1),(0.7,1),(0.8,1),(0.85,1)]}
def odds(f): return [float(x) for x in re.findall(r'\*\*(0\.\d+)\.\*\*',open(F+f,encoding='utf-8').read())]
def came(f):
    out=[]
    for l in open(F+f,encoding='utf-8').read().split('\n'):
        m=re.match(r'\| (\d+) \| .*? \| (0\.\d+) \| (yes|no) \|',l)
        if m: out.append((int(m.group(1)),float(m.group(2)),m.group(3)))
    return out
for a,b in [('expect-trace.md','score-trace.md'),('expect-referee-trace.md','score-referee-trace.md'),('expect-second-look-referee-trace.md','score-second-look-referee-trace.md')]:
    o=odds(a); c=came(b)
    assert [x[1] for x in c]==o,(o,c)
    br=sum((p-(1 if y=='yes' else 0))**2 for _,p,y in c)/len(c)
    wrong=[i for i,p,y in c if (p<0.5 and y=='yes') or (p>0.5 and y=='no')]; even=[i for i,p,y in c if p==0.5]
    print(b,'items',len(c),'Brier %.4f'%br,'wrong side',wrong,'even odds',even)
