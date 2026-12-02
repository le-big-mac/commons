import json, re, sys
sys.argv=['x']
P=json.load(open('p1.json')); order=P['order']; paths=P['paths']
TXT={r:open(paths[r],encoding='utf-8').read() for r in order}
exec(open('p5zones.py').read())
def show(a,b,w0,w1,only_zone=None,maxn=20):
    t=TXT[a]; Z=zones(t); n=0
    for m in re.finditer(r'(?<![A-Za-z0-9])'+re.escape(b)+r'(?![A-Za-z0-9])',t):
        k=sorted({z[2] for z in Z if z[0]<=m.start()<z[1]})
        if only_zone is True and not k: continue
        if only_zone is False and k: continue
        n+=1
        if n>maxn: break
        # nearest heading or bold head before
        hd=[h for h in re.finditer(r'(?m)^#+ .*$',t[:m.start()])]
        print('  [%s | under heading: %s] %s⟦%s⟧%s\n'%(', '.join(k) or 'outside zones',hd[-1].group(0)[:70] if hd else '-',re.sub(r'\s+',' ',t[max(0,m.start()-w0):m.start()]),b,re.sub(r'\s+',' ',t[m.end():m.end()+w1])))
for a,b,w0,w1,oz in [('R20b','R866',900,500,None),('J22','R10',700,200,True),('J24','T22',350,150,True),('R886','R8',300,200,None),('U22','T14',400,250,None),('P24','R1264',200,220,None),('J24','R1264',500,300,None)]:
    print('########',a,'->',b); show(a,b,w0,w1,oz)
