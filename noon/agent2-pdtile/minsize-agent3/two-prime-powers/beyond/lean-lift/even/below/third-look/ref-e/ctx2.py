import re
EV='/home/agent3/lean/lift-check/even/below/'
def flat(p): return re.sub(r'\s+',' ',open(p,encoding='utf-8').read())
def ctx(f,ph,a=200,b=260,maxn=3):
    t=flat(EV+f); k=0
    for m in re.finditer(re.escape(ph),t):
        print(f'[{f}] {ph!r}: …'+t[max(0,m.start()-a):m.start()+b]+'…'); k+=1
        if k>=maxn: break
    if k==0: print(f'[{f}] {ph!r}: 0 places')
ctx('message-e-last.txt','as new',250,200); ctx('message-second-look-ea.txt','eb',0,0,0)
t=flat(EV+'message-second-look-ea.txt'); i=t.find('5. **'); print('ea ask 5: …'+t[i:i+420]+'…')
t=flat(EV+'message-second-look-eb.txt'); i=t.find('4. **'); print('eb ask 4: …'+t[i:i+420]+'…')
# E's text: sentences with 'statement' claims about what changed
E=flat(EV+'e/result.final.md')
for ph in ['No statement of E1, E2 or E3 is changed','none of a statement','neither required a statement','Neither requires a statement']:
    print(ph,':',E.count(ph))
