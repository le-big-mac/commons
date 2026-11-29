import re,sys
for f in ('note.candidate.md','signs.candidate.md','clock.candidate.md','front.candidate.md'):
    s=open(f,encoding='utf-8').read()
    a=s.find('\n## 29.'); b=s.find('\n## Files\n') if a>=0 else -1
    print('=====',f)
    for pat in ('1.191097','0.9504','0.95036','chains of pairs','chains of first layers','0.191097','U_1\\*\\)','1.014671'):
        for m in re.finditer(pat,s):
            i=m.start()
            if a>=0 and a<i<b: continue
            # paragraph bounds
            p0=s.rfind('\n',0,i)+1; p1=s.find('\n',i); 
            nxt=s.find('99:99',i,p1)
            sec=re.findall(r'\n## (\d+)\.',s[:i]); sec=sec[-1] if sec else '-'
            if pat in ('chains of pairs','chains of first layers','U_1\\*\\)','1.014671') and f!='note.candidate.md' : pass
            print(f"{pat!r:28} sec {sec:>3} off {i:7d}  next 99:99 in paragraph: {('+'+str(nxt-i)) if nxt>=0 else 'NONE'} :: …{s[max(p0,i-110):i+130]!r}")
