import json, re
P=json.load(open('p1.json')); order=P['order']; paths=P['paths']
F='/home/agent3/lean/lift-check/even/footing/'
tot=0; per={}
for r in order:
    t=open(paths[r],encoding='utf-8').read()
    for p in re.split(r'\n\s*\n',t):
        q=re.sub(r'\s+',' ',p).replace('**','\x01')
        for m in re.finditer(r'\*Given[^*:]{0,80}:(.*?)\*',q):
            if len(m.group(1).strip())<3:
                tot+=1; per[r]=per.get(r,0)+1
                print(r,'|',q[max(0,m.start()-70):m.end()+90].replace('\x01','**'))
print('as given4.py counts them:',tot,'in',len(per),'texts',per)
s=json.load(open(F+'trace/short.json'))
print('short.json type',type(s).__name__,len(s))
if isinstance(s,list): 
    from collections import Counter
    print(s[0]); print(Counter(x.get('text') or x.get('role') for x in s))
else:
    print(list(s.keys())[:20]); 
    for k,v in list(s.items())[:3]: print(k,repr(v)[:300])
