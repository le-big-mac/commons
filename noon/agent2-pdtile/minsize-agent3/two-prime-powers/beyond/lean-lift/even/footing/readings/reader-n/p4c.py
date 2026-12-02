import re
D='/home/agent3/pq2/rule-drafts/round-sec49/'
def load(p): return open(p,encoding='utf-8').read()
for f in ['note.candidate.md','front.candidate.md','clock.candidate.md','signs.candidate.md']:
    t=load(D+f)
    print('=====',f,'13:57:',t.count('13:57'),'13:56:',t.count('13:56'),'@@NOW@@:',t.count('@@NOW@@'),'html pages named:',sorted(set(re.findall(r'`([\w.-]+\.html)`',t))))
    for m in list(re.finditer('13:57',t))[:3]: print('   13:57 ctx:',t[max(0,m.start()-200):m.end()+200].replace('\n',' '))
s=load(D+'signs.candidate.md')
for key in ['where the three values enter the chain behind the joined statement is looked up since','[added @@NOW@@ UTC, 2 December: and section 49]','sections 9 to 49 of the working note','*Changed @@NOW@@ UTC, 2 December: where the values']:
    i=s.index(key); assert s.count(key)==1
    hd=[h for h in re.finditer(r'(?m)^(#+ .*|\*\*\d+\..{0,80}|\d+\. \*\*.{0,80})$',s[:i])]
    hd2=[h for h in re.finditer(r'(?m)^.{0,3}\*\*(?:Statement )?(\d+)[.:].{0,100}',s[:i])]
    print('--- signs:',key[:50],'| last heading:',hd[-1].group(0)[:100] if hd else None,'| last bold numbered:',hd2[-1].group(0)[:120] if hd2 else None)
    print('    ctx:',s[max(0,i-350):i+60].replace('\n',' '))
c=load(D+'clock.candidate.md')
i=c.index('[Added @@NOW@@ UTC, 2 December: and in section 49'); print('--- clock-more ctx:',c[max(0,i-260):i+140].replace('\n',' '))
i=c.index('[Added @@NOW@@ UTC, 2 December: a second picture'); print('--- clock-pic ctx:',c[max(0,i-200):i+250].replace('\n',' '))
fr=load(D+'front.candidate.md')
i=fr.index('The row after that is a look-up of the same afternoon'); print('--- front-head ctx:',fr[max(0,i-900):i+330].replace('\n',' '))
i=fr.index('| In the afternoon of 2 December: where the values'); j=fr.rfind('\n',0,i-1); print('--- front row before:',fr[j:i][:400])
