def zones(t):
    Z=[]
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
