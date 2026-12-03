import re, json
EV='/home/agent3/lean/lift-check/even/'
def flat(p): return re.sub(r'\s+',' ',open(p,encoding='utf-8').read())
for f in ['append_g.md','text_g.src.md','edits_g.txt','mk_g.py','build_g.py']:
    t=flat(EV+'below/e/'+f)
    for m in re.finditer('cut by program',t): print(f,'…'+t[max(0,m.start()-200):m.start()+60]+'…')
t=flat(EV+'below/e/build_g.py')
for m in re.finditer(r'nquot|n_q|len\(Q|count\(',t): print('build_g',m.start(),'…'+t[max(0,m.start()-200):m.start()+200]+'…')
q=json.load(open(EV+'below/e/quotes_g.json',encoding='utf-8'))
E=flat(EV+'below/e/result.final.md')
vals=[v for v in q.values() if isinstance(v,str)]
print('entries',len(q),'string entries',len(vals))
for k in q:
    if any(s in k.lower() for s in ['nq','count','num','n_']): print('key',k,'=',str(q[k])[:80])
src=flat(EV+'below/e/text_g.src.md')
ph=re.findall(r'@@[^@ ]+@@|\{\{[^} ]+\}\}|«[^» ]+»',src); print('placeholders in the source text:',len(ph),len(set(ph)),ph[:5])
EB1=flat(EV+'below/report-referee-eb.md')
for m in re.finditer(r'\(U1\)',EB1): print('EB1 …'+EB1[max(0,m.start()-300):m.start()+300]+'…')
