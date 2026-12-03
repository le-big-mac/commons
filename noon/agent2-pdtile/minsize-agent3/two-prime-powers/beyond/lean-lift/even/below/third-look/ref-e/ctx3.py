import re
EV='/home/agent3/lean/lift-check/even/below/'
def flat(p): return re.sub(r'\s+',' ',open(p,encoding='utf-8').read())
for r in ['t26','sa','t200','j','sb']:
    t=flat(EV+r+'/result.final.md')
    seen=set()
    for m in re.finditer(r'E[123]',t):
        w=t[max(0,m.start()-12):m.start()+12]
        key=re.sub(r'\d','#',w)
        if not re.search(r'\bE[123]\b',t[max(0,m.start()-1):m.start()+3]):
            print('SUBSTRING',r,repr(w))
EB1=flat(EV+'report-referee-eb.md'); EA1=flat(EV+'report-referee-ea.md')
for ph in ['θ','w\\*','w*','1.249170','0.249169']: print('EB1',repr(ph),EB1.count(ph),'| EA1',EA1.count(ph))
E=flat(EV+'e/result.final.md'); E2=flat(EV+'e/result.as-at-second-look.md')
# 'read by nobody' places of the final text whose 150 characters before stand unchanged in the second-look copy
k=0
for m in re.finditer('read by nobody',E):
    pre=E[max(0,m.start()-150):m.start()+14]
    if pre in E2:
        k+=1; print('UNCHANGED',k,'…'+E[max(0,m.start()-230):m.start()+40]+'…')
print('unchanged places:',k)
