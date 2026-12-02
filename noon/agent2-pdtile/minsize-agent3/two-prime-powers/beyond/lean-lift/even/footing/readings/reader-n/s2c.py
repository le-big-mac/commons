import json, re
F='/home/agent3/lean/lift-check/even/footing/'
P=json.load(open('p1.json')); order=P['order']; paths=P['paths']
TXT={r:open(paths[r],encoding='utf-8').read() for r in order}
exec(open('p5zones.py').read())
rep=open(F+'report-referee-trace.md',encoding='utf-8').read()
for l in rep.split('\n'):
    if 'capital GIVEN' in l or 'R20b' in l and '→' in l or 'missed by given2' in l or 'in no graph' in l: print('REF1:',l[:900],'\n')
rep2=open(F+'report-referee-trace-2.md',encoding='utf-8').read()
for l in rep2.split('\n'):
    if 'R20b' in l and ('→' in l or 'T18' in l): print('REF2:',l[:600],'\n')
ER=json.load(open(F+'trace/edges-read.json'))
for x in ER:
    if (x['from'],x['to'])==('R20b','T18'): print('edges-read:',json.dumps(x,ensure_ascii=False))
print('given4.py head:'); print('\n'.join(open(F+'given4.py',encoding='utf-8').read().split('\n')[10:15]))
un=[('O21','N2'),('O23','T12'),('O23','T16'),('R1086','N1'),('R20a','R18a'),('R866','N1'),('T15','N2'),('T17','N2'),('T24','R14a'),('T24','R8'),('W18','T12')]
for a,b in un:
    t=TXT[a]; Z=zones(t); n=0; tot=0
    print('########',a,'->',b)
    for m in re.finditer(r'(?<![A-Za-z0-9])'+re.escape(b)+r'(?![A-Za-z0-9])',t):
        tot+=1
        k=sorted({z[2] for z in Z if z[0]<=m.start()<z[1]})
        if not k: continue
        n+=1
        if n<=2: print('  [%s] %s⟦%s⟧%s\n'%(', '.join(k),re.sub(r'\s+',' ',t[max(0,m.start()-170):m.start()]),b,re.sub(r'\s+',' ',t[m.end():m.end()+150])))
    print('   occurrences',tot,'in zones',n)
